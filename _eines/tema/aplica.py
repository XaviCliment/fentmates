#!/usr/bin/env python3
"""Enllaça el tema comú (assets/css/fm-materials.css + assets/js/fm-materials.js)
a totes les pàgines de materials/. També posa a totes les pàgines (materials/ i
les de l'arrel) les etiquetes per a compartir enllaços (Open Graph: títol,
descripció i imatge assets/img/compartir.png), la icona d'iPhone, el manifest i
l'adreça canònica. És idempotent: es pot executar sempre que es regenere
qualsevol material. Els generadors (apunts, calculadora, PAU, exàmens) ja la
criden en acabar.
Ús (des de l'arrel del web):  python3 _eines/tema/aplica.py
"""
import glob
import os
import re

VERSION = "20261214l"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TAG = ('<link rel="stylesheet" href="../../assets/css/fm-materials.css?v={v}">'
       '<script defer src="../../assets/js/fm-materials.js?v={v}"></script>')


# Safari d'iPhone converteix en enllaços de telèfon les xifres com «315-330-4» i
# trenca les fórmules abans que KaTeX les pinte.
META = '<meta name="format-detection" content="telephone=no">'


def afegeix_meta(s):
    if "format-detection" in s:
        return s
    return re.sub(r"(<meta charset=[^>]*>)", r"\1\n" + META, s, count=1)


WEB = "https://fentmates.org/"
OCULTES = ("index-metro.html",)   # proves que no s'han d'indexar


def atr(t):
    return t.replace("&", "&amp;").replace('"', "&quot;")


def afegeix_compartir(s, rel):
    """Etiquetes de <head> per a compartir l'enllaç i instal·lar el web.
    rel: camí de la pàgina des de l'arrel del web (p. ex. materials/3eso/t1-…html)."""
    if "</head>" not in s:
        return s
    # es tornen a escriure sempre: alguns generadors copien una pàgina d'un altre curs
    s = re.sub(r'<(?:link rel="(?:canonical|apple-touch-icon|manifest)"|meta property="og:[a-z:_]+"|meta name="twitter:card")[^>]*>\n?', "", s)
    up = "../" * rel.count("/")
    tit = re.search(r"<title>(.*?)</title>", s, re.S)
    tit = re.sub(r"\s+", " ", tit.group(1)).strip() if tit else "FentMates"
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = desc.group(1) if desc else "Recursos de matemàtiques per a ESO i Batxillerat."
    url = WEB + ("" if rel == "index.html" else rel)
    es = rel.endswith("-es.html")
    tags = [
        '<link rel="canonical" href="%s">' % url,
        '<link rel="apple-touch-icon" href="%sassets/img/icona-180.png">' % up,
        '<link rel="manifest" href="%ssite.webmanifest">' % up,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="FentMates">',
        '<meta property="og:locale" content="%s">' % ("es_ES" if es else "ca_ES"),
        '<meta property="og:title" content="%s">' % atr(tit),
        '<meta property="og:description" content="%s">' % desc,
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%sassets/img/compartir.png">' % WEB,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    if "theme-color" not in s:
        tags.insert(0, '<meta name="theme-color" content="#1b2748">')
    return s.replace("</head>", "\n".join(tags) + "\n</head>", 1)


def aplica_arrel(path):
    s = open(path, encoding="utf-8").read()
    s2 = afegeix_compartir(s, os.path.relpath(path, ROOT))
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
        return True
    return False


def clau_pau(s, path):
    """Pàgines d'exercicis PAU: el progrés («Fet») es guarda amb una clau pròpia de cada curs.
    Abans la clau era només el nom del fitxer, i CCSS i MII compartien les de pau-u1-matrius i
    pau-u2-sistemes. La primera vegada, la pàgina copia el progrés que hi havia amb la clau antiga."""
    m = re.search(r"materials/([^/]+)/(pau-u\d+[^/]*?)(-es)?\.html$", path.replace(os.sep, "/"))
    if not m:
        return s
    curs, slug = m.group(1), m.group(2)
    nova, antiga = "fentmates-pau-%s-%s" % (curs, slug), "fentmates-pau-%s" % slug
    linia = ('var KEY = "%s"; try { if (!localStorage.getItem(KEY) && localStorage.getItem("%s")) '
             'localStorage.setItem(KEY, localStorage.getItem("%s")); } catch (e) {}' % (nova, antiga, antiga))
    return re.sub(r'var KEY = "fentmates-pau-[^"]*";[^\n]*', lambda _: linia, s, count=1)


def aplica_fitxer(path):
    s = open(path, encoding="utf-8").read()
    if "fm-materials.css" in s:
        s2 = re.sub(r"(fm-materials\.(?:css|js))\?v=[0-9a-z]+", r"\1?v=" + VERSION, s)
    else:
        s2 = s.replace("</head>", TAG.format(v=VERSION) + "\n</head>", 1)
    s2 = afegeix_meta(s2)
    s2 = clau_pau(s2, path)
    s2 = afegeix_compartir(s2, os.path.relpath(path, ROOT))
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
        return True
    return False


def main():
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "materials", "*", "*.html"))):
        n += aplica_fitxer(f)
    print("tema aplicat a", n, "pàgines")
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        if os.path.basename(f) not in OCULTES:
            n += aplica_arrel(f)
    print("etiquetes per a compartir afegides a", n, "pàgines de l'arrel")


if __name__ == "__main__":
    main()
