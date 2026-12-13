#!/usr/bin/env python3
"""Dades del Centre PAU (pau.html), a partir de les pàgines materials/2batx-*/pau-u*.html.

Escriu:
  assets/js/pau-centre.js           índex lleuger: unitats, blocs, enllaços i l'any de cada exercici
                                    (per al progrés i els filtres; es carrega sempre a pau.html)
  assets/data/pau-enunciats-va.json enunciats en valencià (sense solucions), per al simulacre
  assets/data/pau-enunciats-es.json enunciats en castellà
Els enunciats només es descarreguen quan l'alumne genera un model d'examen.

Torna a executar-lo cada vegada que canvien les pàgines PAU (exercicis nous, unitats noves):
  python3 _eines/pau/dades-centre.py
"""
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
MAT = open("assets/js/materials.js", encoding="utf-8").read()


def exercicis(path):
    # les rutes relatives (imatges) passen de materials/<curs>/ a l'arrel, on és pau.html
    s = open(path, encoding="utf-8").read().replace('src=\\"../../', 'src=\\"').replace('src="../../', 'src="')
    return json.loads(re.search(r"var EXERCICIS = (\[.*?\]);\n", s, re.S).group(1))


def unitat_de(path):
    """Títol (va/es/en) i bloc de la unitat que enllaça la pàgina a materials.js."""
    i = MAT.index('"%s"' % path)
    u = MAT[:i][MAT[:i].rindex("\n      {\n"):]
    t = re.search(r'title: \{ va: "([^"]+)", es: "([^"]+)", en: "([^"]+)"', u)
    return {"va": t.group(1), "es": t.group(2), "en": t.group(3)}, re.search(r'block: "([a-z]+)"', u).group(1)


def main():
    index, txt = {}, {"va": {}, "es": {}}
    for curs in ("2batx-ccss", "2batx-mii"):
        index[curs] = []
        fs = [f for f in glob.glob("materials/%s/pau-u*.html" % curs) if not f.endswith("-es.html")]
        for f in sorted(fs, key=lambda p: int(re.search(r"pau-u(\d+)", p).group(1))):
            num = int(re.search(r"pau-u(\d+)", f).group(1))
            fes = f.replace(".html", "-es.html")
            va = exercicis(f)
            es = exercicis(fes) if os.path.exists(fes) else va
            if [e["y"] for e in es] != [e["y"] for e in va]:
                raise SystemExit("%s: la versió en castellà no coincideix amb la valenciana" % fes)
            t, b = unitat_de(f)
            slug = os.path.basename(f)[:-5]
            index[curs].append({"u": num, "b": b, "t": t, "f": f, "fes": fes if os.path.exists(fes) else f,
                                # mateixa clau que fa servir la pàgina de la unitat (vegeu _eines/tema/aplica.py)
                                "k": "fentmates-pau-%s-%s" % (curs, slug),
                                "y": [e["y"] for e in va]})
            txt["va"].setdefault(curs, {})[str(num)] = [[e["conv"], e["h"]] for e in va]
            txt["es"].setdefault(curs, {})[str(num)] = [[e["conv"], e["h"]] for e in es]
    import hashlib
    # versió dels enunciats: canvia quan canvien, perquè el navegador no en faça servir una còpia vella
    ver = hashlib.sha1(json.dumps(txt, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:8]
    js = ("/* Generat per _eines/pau/dades-centre.py: no l'edites a mà. */\n"
          "window.PAU_CENTRE_V = \"%s\";\n" % ver +
          "window.PAU_CENTRE = " + json.dumps(index, ensure_ascii=False, separators=(",", ":")) + ";\n")
    open("assets/js/pau-centre.js", "w", encoding="utf-8").write(js)
    # pau.html carrega l'índex amb ?v=<versió>, perquè es renove quan canvia
    ph = open("pau.html", encoding="utf-8").read()
    ph2 = re.sub(r"pau-centre\.js\?v=[0-9a-z]+", "pau-centre.js?v=" + ver, ph)
    if ph2 != ph:
        open("pau.html", "w", encoding="utf-8").write(ph2)
    os.makedirs("assets/data", exist_ok=True)
    for l, d in txt.items():
        open("assets/data/pau-enunciats-%s.json" % l, "w", encoding="utf-8").write(
            json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    print("pau-centre.js %d KB · enunciats va %d KB, es %d KB · %s" % (
        len(js) // 1024, os.path.getsize("assets/data/pau-enunciats-va.json") // 1024,
        os.path.getsize("assets/data/pau-enunciats-es.json") // 1024,
        ", ".join("%s %d" % (c, sum(len(u["y"]) for u in v)) for c, v in index.items())))


if __name__ == "__main__":
    main()
