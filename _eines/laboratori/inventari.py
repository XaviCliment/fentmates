#!/usr/bin/env python3
"""Inventari de les eines interactives (<div class="widget" id="…">) dels apunts.

Per a cada eina: pàgina, id, descripció (va/es/en, del .wt), curs, unitat, bloc i tipus:
  grafica   té una gràfica o un dibuix (svg/canvas) que es pot manipular
  calcula   calculadora o procediment pas a pas
  practica  genera exercicis i els corregeix
Escriu assets/js/laboratori.js (dades de la pàgina laboratori.html) i n'actualitza la versió
a laboratori.html. Les eines dels resums teòrics (bloc «all») no hi entren: repeteixen les de les unitats.
Torna a executar-lo quan afegisques o canvies apunts amb eines interactives:
  python3 _eines/laboratori/inventari.py
"""
import glob, html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
MAT = open("assets/js/materials.js", encoding="utf-8").read()


def unitat(f):
    i = MAT.find('"%s"' % f)
    if i < 0:
        return None
    u = MAT[:i][MAT[:i].rindex("\n      {\n"):]
    t = re.search(r'title: \{ va: "([^"]+)", es: "([^"]+)", en: "([^"]+)"', u)
    b = re.search(r'block: "([a-z]+)"', u)
    # número d'ordre de la unitat dins del curs
    curs = f.split("/")[1]
    seg = MAT[MAT.index('\n  "%s": {' % curs):i]
    n = re.search(r'num: "([^"]+)"', u)
    idx = seg.count("\n      {\n") - 1
    return {"t": list(t.groups()), "b": b.group(1) if b else "", "num": n.group(1) if n else str(idx + 1), "i": idx}


def text(wt, l):
    x = re.search(r'<span data-l="%s">(.*?)</span>(?=\s*<span data-l=|\s*$)' % l, wt, re.S)
    t = x.group(1) if x else wt
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()


def tipus(body):
    low = body.lower()
    btn = " ".join(re.findall(r"<button[^>]*>(.*?)</button>", low, re.S))
    if re.search(r"comprova|corregeix|correct", btn) and re.search(r"nou|nova|altre|següent|genera|🎲|↻", btn):
        return "practica"
    if "<svg" in low or "<canvas" in low:
        return "grafica"
    return "calcula"


def main():
    out = []
    for f in sorted(glob.glob("materials/*/*.html")):
        if f.endswith("-es.html"):
            continue
        s = open(f, encoding="utf-8").read()
        if 'class="widget"' not in s:
            continue
        u = unitat(f)
        if not u or u["b"] == "all":
            continue
        ws = list(re.finditer(r'<div class="widget" id="([^"]+)">', s))
        for k, m in enumerate(ws):
            body = s[m.start(): ws[k + 1].start() if k + 1 < len(ws) else m.start() + 8000][:8000]
            wt = re.search(r'<div class="wt">(.*?)</div>', body, re.S)
            if not wt:
                continue
            out.append({"c": f.split("/")[1], "f": f, "id": m.group(1),
                        "d": [text(wt.group(1), l) for l in ("va", "es", "en")],
                        "u": u["t"], "num": u["num"], "ui": u["i"], "b": u["b"], "k": tipus(body)})
    import hashlib
    js = ("/* Generat per _eines/laboratori/inventari.py: no l'edites a mà. */\n"
          "window.LAB = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
    open("assets/js/laboratori.js", "w", encoding="utf-8").write(js)
    ver = hashlib.sha1(js.encode()).hexdigest()[:8]
    if os.path.exists("laboratori.html"):
        h = open("laboratori.html", encoding="utf-8").read()
        h2 = re.sub(r"laboratori\.js\?v=[0-9a-z]+", "laboratori.js?v=" + ver, h)
        if h2 != h:
            open("laboratori.html", "w", encoding="utf-8").write(h2)
    from collections import Counter
    print(len(out), "eines ·", len(js) // 1024, "KB ·", dict(Counter(o["k"] for o in out)), dict(Counter(o["b"] for o in out)))


if __name__ == "__main__":
    main()
