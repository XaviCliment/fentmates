#!/usr/bin/env python3
"""Genera la icona del web i la imatge per a compartir enllaços a partir del logo [∫·Σ]ᵀ.

  assets/img/favicon.svg          icona de la pestanya (quadrat blau amb el logo)
  assets/img/icona-180.png        icona d'iPhone / iPad (apple-touch-icon)
  assets/img/icona-192.png, -512  icones del manifest (site.webmanifest)
  assets/img/compartir.png        1200×630, la imatge que es veu en compartir
                                  un enllaç per WhatsApp, Classroom, Telegram…

Necessita Google Chrome (el fa servir sense finestra per a fer els PNG).
Ús (des de l'arrel del web):  python3 _eines/web/icones.py
"""
import os
import re
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOGO = os.path.join(ROOT, "_eines", "logo", "svg")
IMG = os.path.join(ROOT, "assets", "img")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAVY = "#1b2748"


def interior(nom):
    """Contingut i viewBox d'un SVG del logo."""
    s = open(os.path.join(LOGO, nom), encoding="utf-8").read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    cos = s[s.index(">") + 1:s.rindex("</svg>")]
    return vb, cos


def icona(rx, mida=64):
    vb, cos = interior("marca-fosc.svg")
    # la marca fa 148×88: la centrem amb un marge d'1/12 a cada costat
    w = mida * 10 / 12
    h = w * 88 / 148
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {m} {m}">'
            '<rect width="{m}" height="{m}" rx="{rx}" fill="{navy}"/>'
            '<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{vb}">{cos}</svg></svg>'
            ).format(m=mida, rx=rx, navy=NAVY, x=(mida - w) / 2, y=(mida - h) / 2, w=w, h=h, vb=vb, cos=cos)


def compartir():
    vb_h, cos_h = interior("horitzontal-fosc.svg")
    vb_m, cos_m = interior("marca-blanc.svg")
    return """<!doctype html><html><head><meta charset="utf-8"><style>
html, body { margin: 0; width: 1200px; height: 630px; overflow: hidden; }
body { background: linear-gradient(120deg, #1b2748 0%, #24375f 65%, #2c4475 100%); position: relative;
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #fff; }
.marca { position: absolute; right: -40px; bottom: -70px; width: 760px; opacity: .07; }
.logo { position: absolute; left: 90px; top: 190px; width: 640px; }
p { position: absolute; left: 92px; top: 345px; margin: 0; font-size: 38px; line-height: 1.3; color: #c3cbe2; max-width: 820px; }
.web { position: absolute; left: 92px; bottom: 70px; font-size: 30px; font-weight: 700; color: #ffc94d; letter-spacing: .02em; }
.franja { position: absolute; left: 0; right: 0; bottom: 0; height: 14px;
  background: linear-gradient(90deg, #e6b84a, #3b82f6, #ff7a50, #a78bfa, #6d28d9, #9b1c1c, #ef6b6b, #1e6b47, #2bb3a3); }
</style></head><body>
<svg class="marca" viewBox="VB_M">COS_M</svg>
<svg class="logo" viewBox="VB_H">COS_H</svg>
<p>Apunts interactius, fitxes d'exercicis, PAU i calculadora per a ESO i Batxillerat</p>
<div class="web">fentmates.org</div>
<div class="franja"></div>
</body></html>""".replace("VB_M", vb_m).replace("COS_M", cos_m).replace("VB_H", vb_h).replace("COS_H", cos_h)


def png(html, sortida, w, h):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--default-background-color=00000000", "--window-size=%d,%d" % (w, h),
                    "--screenshot=" + sortida, "file://" + f.name], check=True, capture_output=True)
    os.unlink(f.name)
    print("  ", os.path.relpath(sortida, ROOT))


def main():
    open(os.path.join(IMG, "favicon.svg"), "w", encoding="utf-8").write(icona(rx=14))
    print("   assets/img/favicon.svg")
    for m in (180, 192, 512):
        # sense cantons arrodonits: iOS i Android ja els arrodoneixen
        svg = icona(rx=0, mida=m)
        png('<html><body style="margin:0">' + svg.replace("<svg ", '<svg width="%d" height="%d" ' % (m, m), 1) + "</body></html>",
            os.path.join(IMG, "icona-%d.png" % m), m, m)
    png(compartir(), os.path.join(IMG, "compartir.png"), 1200, 630)


if __name__ == "__main__":
    main()
