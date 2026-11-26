#!/usr/bin/env python3
"""
Monta o documentário completo DyeiXcel (17:30).
Capítulos:
  1. ABERTURA — O quadro apagado (1978)
  2. VISICALC — A calculadora visível (1979-83)
  3. LOTUS 1-2-3 — O padrão de mercado (1983-89)
  4. EXCEL 1.0/2.0 — A aposta no Mac (1985-87)
  5. WINDOWS 3.x & EXCEL 3.0/4.0 — A virada (1990-93)
  6. CLIPPY & O ASSISTENTE — A interface que falhou (1997)
  7. EXCEL 97-2003 — A maturidade (1997-2007)
  8. RIBBON & POWER QUERY — Infraestrutura moderna (2007-16)
  9. PYTHON NO EXCEL & COPILOT — A nova onda (2023+)
  10. PROVOCAÇÃO FINAL — Calculadora ou infraestrutura?

Entradas esperadas:
  assets/audio/narracao_final.mp3       (voz XTTS v2, ~17:30)
  assets/musica/bed.wav                 (trilha contínua, loop)
  assets/img/capXX_*.png                (imagens por capítulo)
  assets/fonts/Barlow-SemiBold.ttf

Saída:
  render/dyeixcel_documentario_final.mp4 (1080p, H.264, AAC 192k, faststart)
  render/capitulos.txt                  (marcadores YouTube)
"""

import subprocess, os, sys, re, json
from pathlib import Path

FF = os.path.expanduser("~/.hermes/tools/ffmpeg-9.0.1-linux-arm64/bin/ffmpeg")
FPS = 30
W, H = 1920, 1080
OUT_DIR = Path("render")
OUT_DIR.mkdir(exist_ok=True)

NARRACAO = Path("assets/audio/narracao_final.mp3")
MUSICA = Path("assets/musica/bed.wav")
FONTE = Path("assets/fontes/Barlow-SemiBold.ttf")

def run(cmd):
    print(">", " ".join(cmd[:3]) + " ...")
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print("ERRO:", " ".join(cmd)[:300])
        print(p.stderr[-3000:])
        sys.exit(1)
    return p

def hhmmss_to_sec(t):
    parts = t.split(":")
    if len(parts) == 3:
        return int(parts[0])*3600 + int(parts[1])*60 + float(parts[2])
    return float(t)

def sec_to_ass(t):
    h = int(t//3600); m = int((t%3600)//60); s = t%60
    return f"{h}:{m:02d}:{s:06.3f}".replace(".", ",")[:-1]

# ---------- 1. Legendas SRT -> ASS (estilo documental) ----------
def srt_to_ass(src, dst):
    txt = open(src, encoding="utf-8").read().strip()
    blocks = re.split(r"\n\s*\n", txt)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Base,Barlow SemiBold,46,&H00FFFFFF,&H000000FF,&H00101010,&H80000000,0,0,0,0,100,100,0.4,0,1,3.4,1.2,2,150,150,58,1
Style: Capitulo,Barlow SemiBold,64,&H00FFFFFF,&H000000FF,&H00101010,&H80000000,1,0,0,0,100,100,0.4,0,1,4,1.5,8,150,150,58,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for b in blocks:
        lines = [l for l in b.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        a, bb = lines[1].split("-->")
        start = sec_to_ass(hhmmss_to_sec(a.strip().split()[0]))
        end = sec_to_ass(hhmmss_to_sec(bb.strip().split()[0]))
        text = " ".join(lines[2:]).replace("\n", " ")
        # quebra em 2 linhas equilibradas
        words = text.split()
        if len(text) > 62:
            mid = len(words) // 2
            text = " ".join(words[:mid]) + r"\N" + " ".join(words[mid:])
        style = "Capitulo" if text.startswith("CAPÍTULO") else "Base"
        ev.append(f"Dialogue: 0,{start},{end},{style},,0,0,0,,{text}")
    open(dst, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")

# ---------- 2. Cenas por capítulo (ken burns + transições) ----------
CAPITULOS = [
    # (inicio_seg, fim_seg, pasta_imagens, label)
    (0.0,    105.0,  "cap01_abertura",       "CAPÍTULO 1 — 1978: O Quadro Apagado"),
    (105.0,  255.0,  "cap02_visicalc",       "CAPÍTULO 2 — 1979: VisiCalc"),
    (255.0,  375.0,  "cap03_lotus",          "CAPÍTULO 3 — 1983: Lotus 1-2-3"),
    (375.0,  495.0,  "cap04_excel_mac",      "CAPÍTULO 4 — 1985: Excel no Mac"),
    (495.0,  615.0,  "cap05_windows",        "CAPÍTULO 5 — 1990: Windows 3.x"),
    (615.0,  705.0,  "cap06_clippy",         "CAPÍTULO 6 — 1997: Clippy"),
    (705.0,  825.0,  "cap07_maturidade",     "CAPÍTULO 7 — 1997-2007: Maturidade"),
    (825.0,  915.0,  "cap08_ribbon",         "CAPÍTULO 8 — 2007: Ribbon & Power Query"),
    (915.0,  1005.0, "cap09_python",         "CAPÍTULO 9 — 2023: Python & Copilot"),
    (1005.0, 1050.0, "cap10_provocacao",     "CAPÍTULO 10 — Provocação Final"),
]

def listar_imgs(pasta):
    p = Path("assets/img") / pasta
    if not p.exists():
        return []
    exts = {".png", ".jpg", ".jpeg", ".webp"}
    return sorted([f for f in p.iterdir() if f.suffix.lower() in exts])

def gerar_segmento_cena(img_path, duracao, fade_in=1.0, fade_out=1.0, zoom="in"):
    """Gera clipe com ken burns (zoompan) + fades."""
    n_frames = max(2, int(round(duracao * FPS)))
    if zoom == "in":
        z_expr = f"min(1+{0.15/n_frames:.6f}*on,1.15)"
    elif zoom == "out":
        z_expr = f"max(1.15-{0.15/n_frames:.6f}*on,1.0)"
    else:
        z_expr = "1.05"
    vf = (
        f"scale=2560:-2,"
        f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        f":d={n_frames}:s={W}x{H}:fps={FPS},"
        f"fade=t=in:st=0:d={fade_in}:alpha=1,"
        f"fade=t=out:st={duracao-fade_out}:d={fade_out}:alpha=1,"
        f"format=yuv420p"
    )
    out = OUT_DIR / f"seg_{img_path.stem}.mp4"
    run([FF, "-y", "-loop", "1", "-i", str(img_path), "-vf", vf,
         "-frames:v", str(n_frames), "-c:v", "libx264", "-preset", "medium", "-crf", "18", str(out)])
    return out

def build_video_mudo():
    """Concatena todos os segmentos de imagem em video_mudo.mp4"""
    segs = []
    for i, (ini, fim, pasta, label) in enumerate(CAPITULOS):
        duracao = fim - ini
        imgs = listar_imgs(pasta)
        if not imgs:
            print(f"AVISO: sem imagens em {pasta}, pulando")
            continue
        # Distribuir duração entre as imagens do capítulo
        por_img = duracao / len(imgs)
        for j, img in enumerate(imgs):
            zoom = "in" if j % 2 == 0 else "out"
            seg = gerar_segmento_cena(img, por_img, zoom=zoom)
            segs.append(seg)
            print(f"  [{i+1}/{len(CAPITULOS)}] {img.name} {por_img:.1f}s zoom={zoom}")

    # Concatenar
    lista = OUT_DIR / "lista_video.txt"
    with open(lista, "w") as f:
        for s in segs:
            f.write(f"file '{s.name}'\n")
    video_mudo = OUT_DIR / "video_mudo.mp4"
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(video_mudo)])
    return video_mudo

# ---------- 3. Marcadores de capítulo (YouTube) ----------
def gerar_marcadores():
    linhas = []
    for ini, fim, pasta, label in CAPITULOS:
        h = int(ini//3600); m = int((ini%3600)//60); s = int(ini%60)
        linhas.append(f"{h:02d}:{m:02d}:{s:02d} {label}")
    (OUT_DIR / "capitulos.txt").write_text("\n".join(linhas), encoding="utf-8")
    print("Marcadores:", OUT_DIR / "capitulos.txt")

# ---------- 4. Mix final: vídeo + narração + música + legendas ----------
def mix_final(video_mudo, srt_path, ass_path, saida):
    # Duração total estimada
    dur_total = CAPITULOS[-1][1] + 5  # margem
    # Filtro complexo: narração (volume 1.0, delay 120ms) + música (volume 0.12, loop) + legendas
    fc = (
        f"[1:a]adelay=120|120,volume=1.0[nar];"
        f"[2:a]volume=0.12,aloop=loop=-1:size=4410000[mus];"
        f"[nar][mus]amix=inputs=2:duration=first:dropout_transition=2[audio];"
        f"[0:v]ass={ass_path}[vout]"
    )
    run([FF, "-y",
         "-i", str(video_mudo),
         "-i", str(NARRACAO),
         "-i", str(MUSICA),
         "-filter_complex", fc,
         "-map", "[vout]", "-map", "[audio]",
         "-t", str(dur_total),
         "-c:v", "libx264", "-preset", "slow", "-crf", "18",
         "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart",
         str(saida)])

# ---------- Main ----------
def main():
    print("=== DYEIXCEL DOCUMENTÁRIO 17:30 ===")

    # Verificar entradas
    if not NARRACAO.exists():
        print(f"ERRO: narração não encontrada em {NARRACAO}")
        print("  -> Rode XTTS no Dell 2014 e copie para cá")
        sys.exit(1)
    if not MUSICA.exists():
        print(f"ERRO: música não encontrada em {MUSICA}")
        sys.exit(1)

    # 1. SRT -> ASS (precisa do SRT sincronizado com a narração final)
    srt_path = Path("assets/audio/narracao_final.srt")
    ass_path = OUT_DIR / "legendas.ass"
    if srt_path.exists():
        srt_to_ass(srt_path, ass_path)
        print("Legendas ASS:", ass_path)
    else:
        print(f"AVISO: {srt_path} não existe — pulando legendas")
        ass_path = None

    # 2. Vídeo mudo (ken burns por capítulo)
    video_mudo = build_video_mudo()

    # 3. Marcadores
    gerar_marcadores()

    # 4. Mix final
    saida = OUT_DIR / "dyeixcel_documentario_final.mp4"
    if ass_path:
        mix_final(video_mudo, srt_path, ass_path, saida)
    else:
        # Sem legendas
        dur_total = CAPITULOS[-1][1] + 5
        fc = (
            f"[1:a]adelay=120|120,volume=1.0[nar];"
            f"[2:a]volume=0.12,aloop=loop=-1:size=4410000[mus];"
            f"[nar][mus]amix=inputs=2:duration=first:dropout_transition=2[audio]"
        )
        run([FF, "-y", "-i", str(video_mudo), "-i", str(NARRACAO), "-i", str(MUSICA),
             "-filter_complex", fc, "-map", "0:v", "-map", "[audio]",
             "-t", str(dur_total), "-c:v", "libx264", "-preset", "slow", "-crf", "18",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(saida)])

    print(f"\n✅ PRONTO: {saida}")
    print(f"   Marcadores: {OUT_DIR/'capitulos.txt'}")
    print("\nDeploy: suba a pasta 'render/' para GitHub Pages / Cloudflare Pages / Vercel")

if __name__ == "__main__":
    main()