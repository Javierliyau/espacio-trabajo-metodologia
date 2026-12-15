"""Construye el video «Cuprania».
Uso:  python construir.py textos   -> guion.md + tts.json (frases sin audio)
      python construir.py video    -> fotogramas, audio unido y MP4
"""
import hashlib, json, math, re, subprocess, sys, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from escenas import CAPS, ESCENAS

BASE = Path(__file__).resolve().parent
FR, AU = BASE / "frames", BASE / "audio"
FFMPEG = "C:/Users/javie/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/ffmpeg.exe"
W, H = 1920, 1080
FONTS = {"r": "C:/Windows/Fonts/segoeui.ttf", "b": "C:/Windows/Fonts/segoeuib.ttf", "i": "C:/Windows/Fonts/segoeuii.ttf",
         "s": "C:/Windows/Fonts/seguisym.ttf"}
BG1, BG2 = (12, 24, 40), (26, 52, 84)
COBRE, BLANCO, CELESTE, GRIS = (222, 135, 58), (245, 245, 245), (140, 190, 230), (150, 162, 180)
CAJA, CAJA2 = (36, 66, 102), (120, 66, 24)
PAUSA, PAUSA_ESC = 0.3, 0.6
_fc = {}


def F(size, k="r"):
    if (size, k) not in _fc:
        _fc[(size, k)] = ImageFont.truetype(FONTS[k], size)
    return _fc[(size, k)]


# ---------------- voz ----------------
SIGLAS = {"PIB": "pe i be", "PTF": "pe te efe", "IPoM": "ípom", "AAP": "a a pe", "ACE": "a ce e", "TLC": "te ele ce",
          "IFE": "ife", "CASEN": "casen", "UF": "u efe", "PEP": "pep", "Fed": "fed", "Imacec": "imacec",
          "trade-off": "treid of", "Phillips": "filips", "Solow": "sólou", "Reinhart": "ráinjart"}
LETRAS = {"D": "de", "M": "eme", "E": "e", "P": "pe", "C": "ce"}


def voz(t):
    t = t.replace("«", "").replace("»", "").replace("...", ", ")
    for k, v in SIGLAS.items():
        t = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", v, t)
    t = re.sub(r"(?<![\w])([DMEPC])(?![\w])", lambda m: LETRAS[m.group(1)], t)
    for _ in range(2):
        t = re.sub(r"(\d)\.(\d{3})(?!\d)", r"\1\2", t)
    t = re.sub(r"(\d),(\d)", r"\1 coma \2", t)
    t = re.sub(r"\s*%", " por ciento", t)
    return t


def frases_todas():
    out = []
    for e_i, esc in enumerate(ESCENAS):
        for f_i, (k, txt) in enumerate(esc["frases"]):
            v = voz(txt)
            h = hashlib.md5(v.encode()).hexdigest()[:8]
            out.append(dict(e=e_i, f=f_i, k=k, txt=txt, voz=v, wav=str(AU / f"{e_i:02d}_{f_i:02d}_{h}.wav"),
                            ultima=f_i == len(esc["frases"]) - 1))
    return out


def textos():
    AU.mkdir(exist_ok=True)
    fs = frases_todas()
    falta = [dict(path=f["wav"], text=f["voz"]) for f in fs if not Path(f["wav"]).exists()]
    (BASE / "tts.json").write_text(json.dumps(falta, ensure_ascii=False, indent=0), encoding="utf-8")
    # guion legible
    L = ["# Guion · «Cuprania»: repaso de la PEP única de Política Económica", "",
         "Video narrado (voz sintética Sabina). País ficticio para el relato; las cifras son las de Chile de las fichas "
         "(`2026-12-14-fichas-memoria-pep-unica-salas`).", ""]
    cap_prev = None
    for e_i, esc in enumerate(ESCENAS):
        if esc["cap"] != cap_prev:
            L += [f"## {CAPS[esc['cap']][0]}", ""]
            cap_prev = esc["cap"]
        vis = esc.get("titulo", "")
        L.append(f"**Escena {e_i + 1} · {esc['tipo']}** — {vis}")
        L.append("")
        for _, txt in esc["frases"]:
            L.append(f"> {txt}")
        L.append("")
    (BASE / "guion.md").write_text("\n".join(L), encoding="utf-8")
    palabras = sum(len(f["txt"].split()) for f in fs)
    print(f"{len(fs)} frases, {palabras} palabras, {len(falta)} sin audio")


# ---------------- dibujo ----------------
def wrap(txt, font, maxw):
    lines = []
    for par in txt.split("\n"):
        cur = ""
        for w in par.split():
            t = (cur + " " + w).strip()
            if font.getlength(t) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


_fondo = None


def fondo():
    global _fondo
    if _fondo is None:
        im = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(im)
        for y in range(H):
            a = y / H
            d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] * (1 - a) + BG2[i] * a) for i in range(3)))
        _fondo = im
    return _fondo.copy()


def texto_centrado(d, y, txt, font, fill, maxw=1600, sp=1.25):
    for ln in wrap(txt, font, maxw):
        w = font.getlength(ln)
        d.text(((W - w) / 2, y), ln, font=font, fill=fill)
        y += font.size * sp
    return y


def bloque(d, x, y, txt, font, fill, maxw, sp=1.22):
    for ln in wrap(txt, font, maxw):
        draw_txt(d, (x, y), ln, font, fill)
        y += font.size * sp
    return y


def draw_txt(d, xy, s, font, fill):
    # usa Segoe UI Symbol para flechas que Segoe UI no tenga
    x, y = xy
    sym = F(font.size, "s")
    for ch in s:
        f = font if font.getmask(ch).getbbox() or ch == " " else sym
        if ch in "↑↓↺≈≠":
            f = sym
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch)


def ancho(s, font):
    sym = F(font.size, "s")
    return sum((sym if ch in "↑↓↺≈≠" else font).getlength(ch) for ch in s)


def flecha(d, p1, p2, color=COBRE, w=6, punta=18):
    d.line([p1, p2], fill=color, width=w)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    d.polygon([p2, (p2[0] + punta * math.cos(a1), p2[1] + punta * math.sin(a1)),
               (p2[0] + punta * math.cos(a2), p2[1] + punta * math.sin(a2))], fill=color)


def cabecera(d, cap):
    izq, der = CAPS[cap]
    d.text((60, 34), izq.upper(), font=F(32, "b"), fill=COBRE)
    d.text((W - 60 - F(30).getlength(der), 36), der, font=F(30), fill=GRIS)
    d.line([(60, 88), (W - 60, 88)], fill=(60, 85, 115), width=2)


def titulo_escena(d, txt, y=115):
    draw_txt(d, (80, y), txt, F(50, "b"), BLANCO)


def subtitulo(im, txt):
    d = ImageDraw.Draw(im, "RGBA")
    f = F(42)
    lines = wrap(txt, f, 1680)
    lh = 56
    bh = lh * len(lines) + 28
    y0 = H - 36 - bh
    wmax = max(ancho(l, f) for l in lines)
    d.rounded_rectangle([(W - wmax) / 2 - 30, y0, (W + wmax) / 2 + 30, y0 + bh], 14, fill=(0, 0, 0, 175))
    y = y0 + 12
    for l in lines:
        draw_txt(d, ((W - ancho(l, f)) / 2, y), l, f, BLANCO)
        y += lh


# --- tipos de escena ---
def r_titulo(d, s, k):
    y = 210 if len(s["texto"]) < 140 else 190
    y = texto_centrado(d, y, s["sup"], F(52, "b"), COBRE)
    y = texto_centrado(d, y + 10, s["titulo"], F(104, "b"), BLANCO)
    y = texto_centrado(d, y + 20, s["sub"], F(44), CELESTE)
    texto_centrado(d, y + 40, s["texto"], F(36, "i"), GRIS, maxw=1400)


def r_mapa(d, s, k):
    # océano, país angosto, cordillera
    d.rounded_rectangle([90, 120, 560, 840], 30, fill=(24, 70, 110))
    pts_izq = [(560 + 18 * math.sin(y / 37), y) for y in range(120, 841, 20)]
    pts_der = [(650 + 14 * math.sin(y / 29 + 1), y) for y in range(840, 119, -20)]
    d.polygon(pts_izq + pts_der, fill=(196, 170, 120))
    for y in range(130, 830, 44):
        x = 650 + 14 * math.sin(y / 29 + 1)
        d.polygon([(x - 6, y + 44), (x + 34, y), (x + 74, y + 44)], fill=(120, 100, 85))
        d.polygon([(x + 22, y + 13), (x + 34, y), (x + 46, y + 13)], fill=(235, 235, 240))
    d.text((180, 140), "Océano", font=F(34, "i"), fill=CELESTE)
    d.text((740, 140), "Cordillera", font=F(34, "i"), fill=(200, 185, 170))
    x0 = 900
    if k >= 2:
        d.text((x0, 220), "CUPRANIA", font=F(110, "b"), fill=COBRE)
        d.ellipse([575, 360, 625, 410], fill=COBRE, outline=BLANCO, width=3)
        flecha(d, (640, 385), (880, 400))
        draw_txt(d, (x0, 375), "Cobre → se vende al mundo", F(46, "b"), BLANCO)
    if k >= 3:
        flecha(d, (180, 560), (550, 560), color=(240, 200, 90), w=8, punta=24)
        d.rounded_rectangle([130, 520, 230, 600], 12, fill=(30, 30, 30))
        d.text((143, 538), "OIL", font=F(30, "b"), fill=(240, 200, 90))
        draw_txt(d, (x0, 520), "Petróleo ← se compra afuera", F(46, "b"), BLANCO)
    if k >= 4:
        draw_txt(d, (x0, 665), "Peso: flota ↑↓", F(46, "b"), BLANCO)
        draw_txt(d, (x0, 730), "sube o baja con lo que pasa en el mundo", F(34), GRIS)
    if k >= 5:
        d.rounded_rectangle([x0 - 20, 800, 1840, 860], 12, fill=(40, 70, 100))
        draw_txt(d, (x0, 808), "Historia inventada · cifras de Chile de verdad", F(36, "b"), CELESTE)


def r_cadena(d, s, k):
    titulo_escena(d, s["titulo"])
    cajas = s["cajas"]
    n = len(cajas)
    pf = s.get("porfila", 4)
    filas = math.ceil(n / pf)
    gap = 80
    bw = (W - 160 - (pf - 1) * gap) / pf
    bh = 210 if filas <= 2 else 170
    area_y0, area_y1 = 210, 860
    paso = (area_y1 - area_y0) / filas
    pos = []
    for i in range(n):
        r, c = divmod(i, pf)
        x = 80 + c * (bw + gap)
        y = area_y0 + r * paso + (paso - bh) / 2
        pos.append((x, y))
    for i in range(min(k, n)):
        x, y = pos[i]
        remate = s.get("remate") and i == n - 1
        actual = i == k - 1
        fill = CAJA2 if remate else CAJA
        d.rounded_rectangle([x, y, x + bw, y + bh], 18, fill=fill, outline=COBRE if actual else (70, 100, 140), width=5 if actual else 2)
        fs = 36
        while True:
            f = F(fs, "b")
            lines = sum((wrap(p, f, bw - 30) for p in cajas[i].split("\n")), [])
            if len(lines) * fs * 1.2 <= bh - 20 or fs <= 24:
                break
            fs -= 2
        ty = y + (bh - len(lines) * fs * 1.2) / 2
        for ln in lines:
            draw_txt(d, (x + (bw - ancho(ln, f)) / 2, ty), ln, f, BLANCO)
            ty += fs * 1.2
        if i > 0:
            px, py = pos[i - 1]
            if py == y:
                flecha(d, (px + bw + 8, y + bh / 2), (x - 8, y + bh / 2))
            else:
                mx = px + bw / 2
                yb = py + bh + 8
                ym = (yb + y) / 2
                d.line([(mx, yb), (mx, ym)], fill=COBRE, width=6)
                d.line([(mx, ym), (x + bw / 2, ym)], fill=COBRE, width=6)
                flecha(d, (x + bw / 2, ym), (x + bw / 2, y - 8))


def r_columnas(d, s, k):
    titulo_escena(d, s["titulo"])
    cols = s["columnas"]
    m = len(cols)
    gap = 40
    cw = (W - 160 - (m - 1) * gap) / m
    for i in range(min(k, m)):
        head, items = cols[i]
        x, y = 80 + i * (cw + gap), 210
        d.rounded_rectangle([x, y, x + cw, 850], 20, fill=CAJA, outline=COBRE if i == k - 1 else (70, 100, 140), width=4 if i == k - 1 else 2)
        d.text((x + 30, y + 20), head, font=F(48, "b"), fill=COBRE)
        yy = y + 100
        for it in items:
            d.text((x + 30, yy), "•", font=F(38, "b"), fill=COBRE)
            yy = bloque(d, x + 65, yy, it, F(37), BLANCO, cw - 100) + 18


def r_lista(d, s, k):
    titulo_escena(d, s["titulo"])
    filas = s["filas"]
    y0, y1 = 210, 860
    for fs in range(40, 22, -2):
        f = F(fs)
        alt = [max(104, len(wrap(t, f, 1500)) * fs * 1.25 + 22) for _, t in filas]
        if sum(alt) + 14 * (len(filas) - 1) <= y1 - y0:
            break
    y = y0 + max(0, ((y1 - y0) - sum(alt) - 14 * (len(filas) - 1)) / 3)
    for i, (lab, txt) in enumerate(filas):
        if i < k:
            actual = i == k - 1
            d.rounded_rectangle([80, y, W - 80, y + alt[i]], 16, fill=CAJA if actual else (22, 42, 66),
                                outline=COBRE if actual else None, width=3)
            lf = F(40 if len(lab) <= 2 else 30, "b")
            cx, cy = 145, y + alt[i] / 2
            rad = 38 if len(lab) <= 2 else 48
            d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=COBRE)
            lw = ancho(lab, lf)
            draw_txt(d, (cx - lw / 2, cy - lf.size * 0.68), lab, lf, (20, 20, 20))
            lines = wrap(txt, f, 1500)
            ty = y + (alt[i] - len(lines) * fs * 1.25) / 2
            for ln in lines:
                draw_txt(d, (230, ty), ln, f, BLANCO if actual else (205, 212, 222))
                ty += fs * 1.25
        y += alt[i] + 14


def r_barras(d, s, k):
    titulo_escena(d, s["titulo"])
    if s.get("nota"):
        draw_txt(d, (80, 180), s["nota"], F(34), CELESTE)
    barras = s["barras"]
    n = len(barras)
    base = s.get("base", 0)
    vmax = max(v for _, v, _ in barras)
    bw = 260
    gap = 200
    tot = n * bw + (n - 1) * gap
    x0 = (W - tot) / 2
    ybase, ytop = 760, 330
    d.line([(x0 - 60, ybase), (x0 + tot + 60, ybase)], fill=GRIS, width=3)
    color = s.get("color", COBRE)
    for i, (lab, v, txt) in enumerate(barras):
        x = x0 + i * (bw + gap)
        for j, ln in enumerate(lab.split("\n")):
            f = F(36, "b")
            d.text((x + (bw - f.getlength(ln)) / 2, ybase + 15 + j * 44), ln, font=f, fill=BLANCO)
        if i < k:
            h = max(6, (v - base) / (vmax - base) * (ybase - ytop))
            d.rectangle([x, ybase - h, x + bw, ybase], fill=color)
            f = F(64, "b")
            d.text((x + (bw - f.getlength(txt)) / 2, ybase - h - 85), txt, font=f, fill=BLANCO)


RENDER = dict(titulo=r_titulo, mapa=r_mapa, cadena=r_cadena, columnas=r_columnas, lista=r_lista, barras=r_barras)


def fotograma(esc, k, txt, path):
    im = fondo()
    d = ImageDraw.Draw(im)
    cabecera(d, esc["cap"])
    RENDER[esc["tipo"]](d, esc, k)
    subtitulo(im, txt)
    im.save(path, compress_level=1)


def dur_wav(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def video(solo=None):
    FR.mkdir(exist_ok=True)
    fs = frases_todas()
    if solo is not None:
        fs = [f for f in fs if f["e"] in solo]
    faltan = [f["wav"] for f in fs if not Path(f["wav"]).exists()]
    if faltan:
        sys.exit(f"Faltan {len(faltan)} audios; corre tts.ps1")
    params, frames_data, lista = None, [], []
    for i, f in enumerate(fs):
        png = FR / f"{i:03d}.png"
        fotograma(ESCENAS[f["e"]], f["k"], f["txt"], png)
        with wave.open(f["wav"]) as w:
            if params is None:
                params = w.getparams()
            data = w.readframes(w.getnframes())
        pausa = PAUSA_ESC if f["ultima"] else PAUSA
        sil = b"\x00" * (int(params.framerate * pausa) * params.sampwidth * params.nchannels)
        frames_data.append(data + sil)
        dur = len(data + sil) / (params.framerate * params.sampwidth * params.nchannels)
        lista.append(f"file '{png.as_posix()}'\nduration {dur:.3f}")
    lista.append(f"file '{(FR / f'{len(fs) - 1:03d}.png').as_posix()}'")
    (BASE / "imagenes.txt").write_text("\n".join(lista), encoding="utf-8")
    with wave.open(str(BASE / "narracion.wav"), "wb") as w:
        w.setparams(params)
        for b in frames_data:
            w.writeframes(b)
    total = dur_wav(str(BASE / "narracion.wav"))
    print(f"{len(fs)} fotogramas, {total / 60:.1f} min")
    out = BASE / ("prueba.mp4" if solo is not None else "cuprania.mp4")
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(BASE / "imagenes.txt"),
                    "-i", str(BASE / "narracion.wav"), "-r", "30", "-c:v", "libx264", "-tune", "stillimage",
                    "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                    "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print("listo:", out)


if __name__ == "__main__":
    if sys.argv[1] == "textos":
        textos()
    elif sys.argv[1] == "video":
        video()
    elif sys.argv[1] == "muestras":
        FR.mkdir(exist_ok=True)
        for e_i, esc in enumerate(ESCENAS):
            k, txt = esc["frases"][-1]
            fotograma(esc, k, txt, FR / f"muestra_{e_i:02d}.png")
        print("muestras listas")
