import os, re, sys

# Genera materials/5prim/fraccions.html (apunts interactius de la unitat 5, Les fraccions. Comparació, 5é de Primària).
# Ús (des de l'arrel del web):  python3 _eines/apunts/5prim-fraccions/build.py
#
# Fitxers d'aquesta carpeta:
#   page.html  contingut (HTML). Els textos en tres idiomes s'escriuen {{valencià|castellà|anglés}}
#              i es converteixen en <span data-l="va">…</span><span data-l="es">…</span><span data-l="en">…</span>.
#   style.css  estil propi (més visual que el dels apunts d'ESO; no enllaça el tema comú fm-materials).
#              Les fraccions s'escriuen [[3/4]].
#   app.js     ginys: fàbrica de fraccions, lectura, comparació amb la unitat, comparador, crear fraccions majors o
#              menors, cursa, fracció d'un nombre i problemes. Els jocs de triar es fan amb quiz().
# La pàgina resultant és autònoma (es pot pujar sola a Aules) i recorda l'idioma i el tema de la web.
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(SITE, "materials/5prim/fraccions.html")


def read(name):
    return open(os.path.join(HERE, name), encoding="utf-8").read()


def langs(s):
    def rep(m):
        parts = m.group(1).split("|")
        assert len(parts) == 3, m.group(0)[:80]
        return "".join('<span data-l="%s">%s</span>' % (l, p) for l, p in zip(("va", "es", "en"), parts))
    s = re.sub(r"\[\[(\d+)/(\d+)\]\]", r'<span class="fr" role="img" aria-label="\1/\2"><i>\1</i><i>\2</i></span>', s)
    out = re.sub(r"\{\{(.*?)\}\}", rep, s, flags=re.S)
    assert "{{" not in out and "}}" not in out
    return out


page = langs(read("page.html"))
html = page.replace("/*CSS*/", read("style.css")).replace("/*JS*/", read("app.js"))
assert "/*CSS*/" not in html and "/*JS*/" not in html
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write(html)
print("ok", OUT, len(html.split("\n")), "línies,", html.count('class="widget'), "ginys")
