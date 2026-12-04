"""PythonLab-Logo: eckige Kachel mit „PY“ (Python-Gelb außen, Python-Blau innen), wie die C#-Kachel von SharpLab.
Erzeugt: src/PythonLab/Ressourcen/app.ico (16–256 px), werkzeuge/logo/pythonlab-logo.png (1024, mit Hintergrund)
und werkzeuge/logo/pythonlab-kachel.png (512, transparent).  Aufruf: python3 werkzeuge/logo/logo.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WURZEL = Path(__file__).resolve().parents[2]
SCHRIFT = WURZEL / "src/PythonLab/Ressourcen/Schrift/JetBrainsMonoNL-Bold.ttf"
GELB, BLAU, FLAECHE, TEXT, SCHATTEN = (255, 212, 59), (75, 139, 190), (18, 23, 34), (246, 242, 228), (30, 64, 104)


def kachel(groesse, innenlinie=True, schatten=True):
    """Die Kachel allein (transparent), quadratisch, ohne runde Ecken."""
    s = 4  # supersampling
    g = groesse * s
    bild = Image.new("RGBA", (g, g), (0, 0, 0, 0))
    d = ImageDraw.Draw(bild)
    rand = max(1, round(g * 0.075))
    d.rectangle([0, 0, g - 1, g - 1], fill=GELB)
    d.rectangle([rand, rand, g - 1 - rand, g - 1 - rand], fill=FLAECHE)
    if innenlinie:
        abstand = rand + max(1, round(g * 0.035))
        linie = max(1, round(g * 0.022))
        d.rectangle([abstand, abstand, g - 1 - abstand, g - 1 - abstand], outline=BLAU + (230,), width=linie)
    schrift = ImageFont.truetype(str(SCHRIFT), round(g * 0.42))
    text = "PY"
    links, oben, rechts, unten = d.textbbox((0, 0), text, font=schrift)
    x = (g - (rechts - links)) / 2 - links
    y = (g - (unten - oben)) / 2 - oben
    if schatten:
        versatz = max(1, round(g * 0.018))
        d.text((x + versatz, y + versatz), text, font=schrift, fill=SCHATTEN + (255,))
    d.text((x, y), text, font=schrift, fill=TEXT + (255,))
    return bild.resize((groesse, groesse), Image.LANCZOS)


def mit_hintergrund(groesse=1024):
    """Großes Logo wie das SharpLab-Bild: dunkler Grund mit feinem Raster, leichtes Leuchten, Kachel in der Mitte."""
    bild = Image.new("RGBA", (groesse, groesse), (10, 12, 16, 255))
    d = ImageDraw.Draw(bild)
    schritt = groesse // 32
    for i in range(0, groesse, schritt):
        d.line([(i, 0), (i, groesse)], fill=(22, 30, 44, 255), width=1)
        d.line([(0, i), (groesse, i)], fill=(22, 30, 44, 255), width=1)
    k = round(groesse * 0.56)
    glow = Image.new("RGBA", (groesse, groesse), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    m = (groesse - k) // 2
    gd.rectangle([m - 30, m - 30, m + k + 30, m + k + 30], fill=GELB + (70,))
    glow = glow.filter(ImageFilter.GaussianBlur(groesse * 0.06))
    bild = Image.alpha_composite(bild, glow)
    bild.alpha_composite(kachel(k), (m, m))
    return bild


def main():
    logo = WURZEL / "werkzeuge/logo"
    mit_hintergrund().convert("RGB").save(logo / "pythonlab-logo.png")
    kachel(512).save(logo / "pythonlab-kachel.png")
    groessen = [16, 24, 32, 48, 64, 128, 256]
    bilder = [kachel(n, innenlinie=n >= 32, schatten=n >= 48) for n in groessen]
    bilder[-1].save(WURZEL / "src/PythonLab/Ressourcen/app.ico", format="ICO", sizes=[(n, n) for n in groessen],
                    append_images=bilder[:-1])
    print("ok")


if __name__ == "__main__":
    main()
