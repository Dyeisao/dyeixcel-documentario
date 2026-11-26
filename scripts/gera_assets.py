"""Gera os assets gráficos e a trilha do preview (DyeiXcel - Historia do Excel)."""
import numpy as np, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
F = "assets/fontes/"
VERDE = (33, 115, 70)
GRAFITE = (17, 19, 21)
GIZ = (222, 226, 220)

random.seed(7)
np.random.seed(7)


def font(name, size):
    return ImageFont.truetype(F + name, size)


def grain(img, amt=8):
    a = np.array(img).astype(np.int16)
    n = np.random.normal(0, amt, a.shape[:2])[..., None]
    a = np.clip(a + n, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def vignette(img, strength=0.85):
    w, h = img.size
    y, x = np.ogrid[:h, :w]
    cx, cy = w / 2, h / 2
    d = np.sqrt(((x - cx) / cx) ** 2 + ((y - cy) / cy) ** 2)
    m = np.clip(1 - strength * np.clip(d - 0.35, 0, 2) ** 1.6, 0.15, 1)[..., None]
    return Image.fromarray((np.array(img) * m).astype(np.uint8))


def blackboard(erased=False, label=""):
    img = Image.new("RGB", (W, H), (26, 40, 34))
    d = ImageDraw.Draw(img)
    # textura de giz apagado
    for _ in range(2600):
        x, y = random.randrange(W), random.randrange(H)
        r = random.randint(1, 3)
        v = random.randint(-9, 9)
        d.ellipse([x, y, x + r, y + r], fill=(26 + v, 40 + v, 34 + v))
    # moldura
    d.rectangle([60, 40, W - 60, H - 40], outline=(60, 74, 66), width=3)

    # tabela de giz
    x0, y0, cw, ch, cols, rows = 300, 250, 150, 62, 6, 7
    for c in range(cols + 1):
        x = x0 + c * cw
        d.line([(x, y0), (x, y0 + rows * ch)], fill=GIZ, width=3)
    for r in range(rows + 1):
        y = y0 + r * ch
        d.line([(x0, y), (x0 + cols * cw, y)], fill=GIZ, width=3)

    fnum = font("Barlow-Medium.ttf", 30)
    vals = [["R$", "Jan", "Fev", "Mar", "Abr", "Mai"],
            ["Receita", "12.400", "13.100", "12.900", "14.050", "13.700"],
            ["Custo", "8.100", "8.400", "8.250", "8.900", "8.600"],
            ["Margem", "=B2-B3", "=C2-C3", "=D2-D3", "=E2-E3", "=F2-F3"],
            ["%", "34,7%", "35,9%", "36,0%", "36,6%", "37,2%"],
            ["Imposto", "=B4*0,15", "=C4*0,15", "=D4*0,15", "=E4*0,15", "=F4*0,15"],
            ["Líquido", "=B4-B6", "=C4-C6", "=D4-D6", "=E4-E6", "=F4-F6"]]
    for r, row in enumerate(vals):
        for c, txt in enumerate(row):
            xx = x0 + c * cw + 16
            yy = y0 + r * ch + 14
            if r > 0 and c > 0 and not txt.startswith("="):
                fnt = fnum
            elif txt.startswith("="):
                fnt = font("Barlow-Regular.ttf", 26)
            else:
                fnt = font("Barlow-SemiBold.ttf", 28)
            d.text((xx, yy), txt, font=fnt, fill=GIZ)

    # título de giz
    ft = font("BebasNeue-Regular.ttf", 62)
    d.text((300, 120), "PROJEÇÃO 1979", font=ft, fill=GIZ)
    d.line([(300, 195), (760, 195)], fill=GIZ, width=3)

    if erased:
        # marcas de apagador: faixas diagonais borradas
        for _ in range(9):
            ov = Image.new("RGB", (W, H), (0, 0, 0))
            od = ImageDraw.Draw(ov)
            cx = random.randint(250, W - 350)
            cy = random.randint(180, H - 220)
            w = random.randint(280, 620)
            h = random.randint(90, 190)
            od.ellipse([cx, cy, cx + w, cy + h], fill=(52, 70, 62))
            ov = ov.filter(ImageFilter.GaussianBlur(random.randint(30, 55)))
            img = Image.blend(img, Image.composite(ov, img, ov.convert("L").point(lambda p: min(255, p * 3))), 0.75)
        d = ImageDraw.Draw(img)
        d.text((300, 120), "PROJEÇÃO 1979", font=ft, fill=(200, 205, 199))

    if label:
        fl = font("Barlow-Medium.ttf", 26)
        d.text((300, H - 120), label, font=fl, fill=(150, 160, 152))
    return img


def excel_tile():
    img = Image.new("RGB", (W, H), GRAFITE)
    d = ImageDraw.Draw(img)
    size, x, y = 420, (W - 420) // 2, 240
    d.rounded_rectangle([x, y, x + size, y + size], radius=48, fill=VERDE)
    d.rounded_rectangle([x + 42, y + 62, x + size - 42, y + size - 62], radius=6,
                        fill=(255, 255, 255))
    fx = font("BarlowCondensed-Bold.ttf", 300)
    tw = d.textlength("X", font=fx)
    d.text((x + (size - tw) / 2 - 6, y + 40), "X", font=fx, fill=VERDE)
    return img


def title_card():
    img = Image.new("RGB", (W, H), GRAFITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=VERDE)
    f1 = font("BebasNeue-Regular.ttf", 150)
    t1 = "O EXCEL NÃO NASCEU"
    t2 = "PRA GANHAR"
    w1 = d.textlength(t1, font=f1)
    d.text(((W - w1) / 2, 340), t1, font=f1, fill=(240, 242, 240))
    w2 = d.textlength(t2, font=f1)
    d.text(((W - w2) / 2, 470), t2, font=f1, fill=(240, 242, 240))
    d.rectangle([W / 2 - 90, 660, W / 2 + 90, 666], fill=VERDE)
    fs = font("Barlow-Medium.ttf", 34)
    s = "A HISTÓRIA DAS PESSOAS QUE FIZERAM A PLANILHA"
    ws = d.textlength(s, font=fs)
    d.text(((W - ws) / 2, 710), s, font=fs, fill=(150, 158, 152))
    d.text((W / 2 - 46, 900), "DyeiXcel", font=font("Barlow-SemiBold.ttf", 40), fill=(200, 206, 200))
    return img


def lower_third(base, titulo, sub):
    img = base.copy()
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 230], fill=(0, 0, 0, 130))
    d.rectangle([90, 70, 96, 190], fill=VERDE + (255,))
    d.text((130, 72), titulo, font=font("Barlow-SemiBold.ttf", 52), fill=(255, 255, 255))
    d.text((132, 140), sub, font=font("Barlow-Regular.ttf", 32), fill=(200, 206, 200))
    return img


# ---------------- imagens ----------------
bb = blackboard()
bb.save("assets/img/quadro.png")
bb2 = blackboard(erased=True, label="Harvard Business School · 1978")
bb2.save("assets/img/quadro_apagado.png")
vignette(bb2).save("assets/img/quadro_apagado_v.png")

# fotos com tratamento
for src, out, tit, sub in [
    ("bricklin.jpg", "cena_bricklin.png", "DAN BRICKLIN", "Criou o VisiCalc em 1979, com 27 anos"),
    ("visicalc.png", "cena_visicalc.png", "VISICALC · 1979", "A primeira planilha eletrônica"),
    ("apple2.jpg", "cena_apple2.png", "APPLE II", "US$ 100 de software para vender US$ 2.000 de hardware"),
]:
    im = Image.open("assets/img/" + src).convert("RGB")
    # cover 1920x1080
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    left = (im.width - W) // 2
    top = (im.height - H) // 2
    im = im.crop((left, top, left + W, top + H))
    im = lower_third(im, tit, sub)
    im = vignette(grain(im, 6), 0.7)
    im.save("assets/img/" + out)

excel_tile().save("assets/img/cena_excel.png")
title_card().save("assets/img/titulo.png")
print("imagens ok")
