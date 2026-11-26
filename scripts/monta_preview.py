"""Monta o preview do documental (abertura ~52s)."""
import subprocess, os, sys, re

FF = os.path.expanduser("~/.hermes/tools/ffmpeg-9.0.1-linux-arm64/bin/ffmpeg")
FPS = 30
W, H = 1920, 1080
OUT = "render"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print("ERRO:", " ".join(cmd)[:300])
        print(p.stderr[-2500:])
        sys.exit(1)
    return p


# ---------- 1. SRT -> ASS estilizado ----------
def ts_ass(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return f"{int(h)}:{m}:{sec}.{int(ms):02d}"[:11].ljust(11, "0")


def srt_to_ass(src, dst):
    txt = open(src, encoding="utf-8").read().strip()
    blocks = re.split(r"\n\s*\n", txt)
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Base,Barlow SemiBold,46,&H00FFFFFF,&H000000FF,&H00101010,&H80000000,0,0,0,0,100,100,0.4,0,1,3.4,1.2,2,150,150,58,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for b in blocks:
        lines = [l for l in b.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        a, bb = lines[1].split("-->")
        start = ts_ass(a.strip().split()[0])
        end = ts_ass(bb.strip().split()[0])
        text = " ".join(lines[2:])
        text = text.replace("\n", " ")
        # quebra em 2 linhas equilibradas
        words = text.split()
        if len(text) > 62:
            mid = len(words) // 2
            text = " ".join(words[:mid]) + r"\N" + " ".join(words[mid:])
        ev.append(f"Dialogue: 0,{start},{end},Base,,0,0,0,,{text}")
    open(dst, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


srt_to_ass("assets/audio/abertura.srt", f"{OUT}/legendas.ass")

# ---------- 2. cenas ----------
cenas = [
    ("assets/img/quadro.png", 6.35, "in", 1.10),
    ("assets/img/quadro_apagado.png", 11.75, "out", 1.14),
    ("assets/img/cena_bricklin.png", 9.60, "in", 1.09),
    ("assets/img/cena_visicalc.png", 5.95, "in", 1.13),
    ("assets/img/cena_excel.png", 8.24, "out", 1.10),
    ("assets/img/titulo.png", 10.40, "in", 1.05),
]

segs = []
for i, (img, dur, direc, zmax) in enumerate(cenas):
    n = max(2, int(round(dur * FPS)))
    step = (zmax - 1.0) / n
    if direc == "in":
        z = f"min(1+{step:.6f}*on,{zmax})"
    else:
        z = f"max({zmax}-{step:.6f}*on,1.0)"
    vf = (
        f"scale=2560:-2,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        f":d={n}:s={W}x{H}:fps={FPS},format=yuv420p"
    )
    out = f"{OUT}/s{i}.mp4"
    run([FF, "-y", "-i", img, "-vf", vf, "-frames:v", str(n),
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", out])
    segs.append(out)
    print("cena", i, img, dur)

with open(f"{OUT}/lista.txt", "w") as f:
    for s in segs:
        f.write(f"file '{os.path.basename(s)}'\n")

run([FF, "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/lista.txt",
     "-c", "copy", f"{OUT}/video_mudo.mp4"])

# ---------- 3. áudio + legendas ----------
DUR = "52.10"
run([FF, "-y", "-i", f"{OUT}/video_mudo.mp4", "-i", "assets/audio/abertura.mp3",
     "-i", "assets/musica/bed.wav",
     "-filter_complex",
     "[2:a]volume=0.16,atrim=0:52.1,afade=t=out:st=47:d=5[m];"
     "[1:a]adelay=120|120,volume=1.6[v];"
     "[v][m]amix=inputs=2:duration=first:dropout_transition=0[a];"
     f"[0:v]ass={OUT}/legendas.ass[vout]",
     "-map", "[vout]", "-map", "[a]",
     "-t", DUR, "-c:v", "libx264", "-preset", "slow", "-crf", "18",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
     f"{OUT}/preview_abertura.mp4"])

print("PRONTO")
