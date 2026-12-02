#!/usr/bin/env python3
"""
Gera a narração do documentário Excel History com XTTS v2 (voz clonada do dono).

Uso:
    python voz/gera_narracao.py                 # gera todos os blocos + concat + pós + mp3 + srt
    python voz/gera_narracao.py --apenas-blocos # só gera os wav por bloco
    python voz/gera_narracao.py --duracao 1050  # alvo em segundos (padrão 1050 = 17:30)

Entradas (dentro da pasta única):
    narracao_blocos.txt        NNN|texto...   (blocos ≤190 chars)
    voz/ref_dono_rnn.wav       referência da voz (30 s)
    voz/rnnoise_model.rnn      modelo rnnoise do ffmpeg (opcional)

Saídas:
    voz/saida/bloco_NNN.wav
    assets/audio/narracao_final.wav
    assets/audio/narracao_final.mp3
    assets/audio/narracao_final.srt   (legendas sincronizadas com o áudio real)

Pós-processo de voz (obrigatório, PADRAO 6): highpass 90 -> arnndn (RNN) -> loudnorm I=-16 TP=-1.5 LRA=11
"""
import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCOS = ROOT / "narracao_blocos.txt"
REF = ROOT / "voz" / "ref_dono_rnn.wav"
RNN = ROOT / "voz" / "rnnoise_model.rnn"
SAIDA = ROOT / "voz" / "saida"
AUDIO = ROOT / "assets" / "audio"
CAPS = ROOT / "voz" / "capitulos.json"

ALVO_PADRAO = 1050.0        # 17:30
PAUSA_PADRAO = 0.6          # entre blocos
PAUSA_CAP = 1.2             # no início de cada capítulo
PAUSA_MAX = 2.5


def ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        sys.exit("ffmpeg não encontrado no PATH")
    return exe


def ffprobe() -> str:
    exe = shutil.which("ffprobe")
    if not exe:
        sys.exit("ffprobe não encontrado no PATH")
    return exe


def duracao_wav(p: Path) -> float:
    with wave.open(str(p), "rb") as w:
        return w.getnframes() / w.getframerate()


def ler_blocos():
    blocos = []
    for linha in BLOCOS.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or "|" not in linha:
            continue
        num, texto = linha.split("|", 1)
        texto = texto.strip().rstrip("...")
        if not texto:
            continue
        blocos.append((int(num), texto))
    return blocos


def ler_capitulos():
    """Mapa bloco -> capítulo. Se o arquivo não existir, nenhum bloco é 'início de capítulo'."""
    if not CAPS.exists():
        return {}
    dados = json.loads(CAPS.read_text(encoding="utf-8"))
    return {int(d["bloco"]): d for d in dados}


# ---------------------------------------------------------------- 1. blocos
def gerar_blocos(blocos, so_blocos=False):
    try:
        import torch
        from TTS.api import TTS
    except ImportError:
        sys.exit(
            "Coqui TTS não instalado nesta máquina.\n"
            "  python -m venv voz/venv\n"
            "  voz\\venv\\Scripts\\pip install coqui-tts torch\n"
            "  depois rode o script com voz\\venv\\Scripts\\python"
        )
    if not REF.exists():
        sys.exit(f"Referência de voz não encontrada: {REF}\n"
                 f"Copie ref_dono_rnn.wav do Dell 2014 para {REF.parent}")
    if torch.cuda.is_available():
        gpu = True
        print("GPU:", torch.cuda.get_device_name(0))
    else:
        gpu = False
        print("CPU (vai ser lento, mas roda)")

    SAIDA.mkdir(parents=True, exist_ok=True)
    print("Carregando XTTS v2 ...")
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=gpu)

    faltando = []
    for num, texto in blocos:
        out = SAIDA / f"bloco_{num:03d}.wav"
        if out.exists() and out.stat().st_size > 1000:
            continue
        faltando.append((num, texto, out))

    print(f"{len(faltando)} de {len(blocos)} blocos para gerar")
    for i, (num, texto, out) in enumerate(faltando, 1):
        tts.tts_to_file(text=texto, file_path=str(out),
                        speaker_wav=str(REF), language="pt")
        print(f"  [{i}/{len(faltando)}] bloco {num:03d} ({len(texto)} chars)")

    if so_blocos:
        return


# ------------------------------------------------------------ 2. tempo real
def medir_blocos(blocos):
    tempos = {}
    for num, _ in blocos:
        p = SAIDA / f"bloco_{num:03d}.wav"
        if not p.exists():
            sys.exit(f"bloco ausente: {p} — rode de novo sem --apenas-blocos")
        tempos[num] = duracao_wav(p)
    return tempos


def construir_timeline(blocos, tempos, alvo, caps):
    """Distribui as pausas para o vídeo fechar em `alvo` segundos."""

    n = len(blocos)
    bases = [PAUSA_PADRAO] * max(0, n - 1)
    for i, (num, _) in enumerate(blocos[:-1]):
        if (num + 1) in caps:
            bases[i] = PAUSA_CAP

    fala = sum(tempos.values())
    gap_total = sum(bases)
    sobra = alvo - fala - gap_total
    if sobra > 0 and bases:
        extra = sobra / len(bases)
        bases = [min(PAUSA_MAX, b + extra) for b in bases]
        # se ainda faltar (teto estourado), empurra para o fim como silêncio final
        sobra = alvo - fala - sum(bases)
    else:
        sobra = sobra if sobra < 0 else 0

    tempos_abs = []
    t = 0.0
    for i, (num, _) in enumerate(blocos):
        ini = t
        fim = ini + tempos[num]
        tempos_abs.append((num, ini, fim))
        t = fim
        if i < len(bases):
            t += bases[i]
    fim_total = t + max(0.0, sobra)
    return tempos_abs, fim_total


# ------------------------------------------------------------ 3. concat+efeito
def montar_audio(blocos, fim_total):
    lista = SAIDA / "lista.txt"
    with lista.open("w", encoding="utf-8") as f:
        for num, _ in blocos:
            f.write(f"file '{SAIDA / f'bloco_{num:03d}.wav'}'\n".replace("\\", "/"))

    bruto = SAIDA / "narracao_bruta.wav"
    subprocess.run([ffmpeg(), "-y", "-f", "concat", "-safe", "0",
                    "-i", str(lista), "-c", "copy", str(bruto)],
                   check=True, capture_output=True)

    af = "highpass=f=90"
    if RNN.exists():
        af += f",arnndn=m='{RNN.as_posix()}'"
    else:
        print("AVISO: rnnoise ausente — saindo sem o arnndn (a voz fica mais chiada)")
    af += ",loudnorm=I=-16:TP=-1.5:LRA=11"

    AUDIO.mkdir(parents=True, exist_ok=True)
    final_wav = AUDIO / "narracao_final.wav"
    subprocess.run([ffmpeg(), "-y", "-i", str(bruto), "-af", af,
                    "-ar", "44100", str(final_wav)], check=True, capture_output=True)

    final_mp3 = AUDIO / "narracao_final.mp3"
    subprocess.run([ffmpeg(), "-y", "-i", str(final_wav),
                    "-c:a", "libmp3lame", "-b:a", "192k", str(final_mp3)],
                   check=True, capture_output=True)

    # silêncio final para o vídeo fechar no alvo
    real = duracao_wav(final_wav)
    if fim_total > real:
        subprocess.run([ffmpeg(), "-y", "-i", str(final_wav),
                        "-af", f"apad=pad_dur={fim_total - real:.3f}",
                        str(SAIDA / "narracao_alvo.wav")], check=True, capture_output=True)
        shutil.move(str(SAIDA / "narracao_alvo.wav"), str(final_wav))
        subprocess.run([ffmpeg(), "-y", "-i", str(final_wav),
                        "-c:a", "libmp3lame", "-b:a", "192k", str(final_mp3)],
                       check=True, capture_output=True)
        real = fim_total

    print(f"narração: {real/60:.0f}:{real%60:04.1f}  ->  {final_mp3.relative_to(ROOT)}")
    return final_mp3


# ---------------------------------------------------------------- 4. SRT
def frase_cues(texto, ini, fim, max_chars=64):
    """Divide o bloco em 1..3 legendas proporcionais ao tamanho."""
    texto = " ".join(texto.split())
    partes = re.split(r"(?<=[.!?;:])\s+", texto)
    grupos, atual = [], ""
    for p in partes:
        if atual and len(atual) + len(p) + 1 > max_chars:
            grupos.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
    if atual:
        grupos.append(atual)

    while len(grupos) > 1 and max(len(g) for g in grupos) > max_chars * 1.6:
        maior = max(range(len(grupos)), key=lambda i: len(grupos[i]))
        g = grupos[maior]
        meio = len(g) // 2
        corte = g.rfind(" ", 0, meio + len(g) // 4)
        if corte <= 0:
            break
        grupos[maior:maior + 1] = [g[:corte].strip(), g[corte:].strip()]

    pesos = [max(1, len(g)) for g in grupos]
    total = sum(pesos)
    dur = fim - ini
    cues, t = [], ini
    for g, p in zip(grupos, pesos):
        d = dur * p / total
        cues.append((t, t + d, g))
        t += d
    return cues


def ts(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h:02d}:{m:02d}:{sec:06.3f}".replace(".", ",")


def gerar_srt(tempos_abs, blocos, alvo):
    texto = {num: t for num, t in blocos}
    linhas = []
    i = 1
    for num, ini, fim in tempos_abs:
        for a, b, c in frase_cues(texto[num], ini, fim):
            linhas.append(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n")
            i += 1
    srt = AUDIO / "narracao_final.srt"
    srt.write_text("\n".join(linhas), encoding="utf-8")
    print(f"legendas: {srt.relative_to(ROOT)} ({i-1} cues)")
    return srt


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apenas-blocos", action="store_true")
    ap.add_argument("--duracao", type=float, default=ALVO_PADRAO)
    a = ap.parse_args()

    blocos = ler_blocos()
    if not blocos:
        sys.exit(f"nenhum bloco em {BLOCOS}")
    nums = [n for n, _ in blocos]
    assert len(set(nums)) == len(nums), "número de bloco repetido"
    longos = [(n, len(t)) for n, t in blocos if len(t) > 190]
    if longos:
        print("AVISO: blocos acima de 190 chars:", longos)

    gerar_blocos(blocos, so_blocos=a.apenas_blocos)
    if a.apenas_blocos:
        return

    caps = ler_capitulos()
    tempos = medir_blocos(blocos)
    tempos_abs, fim = construir_timeline(blocos, tempos, a.duracao, caps)
    print(f"fala: {sum(tempos.values())/60:.1f} min | alvo: {a.duracao/60:.1f} min")
    montar_audio(blocos, fim)
    gerar_srt(tempos_abs, blocos, a.duracao)


if __name__ == "__main__":
    main()
