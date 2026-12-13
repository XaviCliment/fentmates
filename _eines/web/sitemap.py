#!/usr/bin/env python3
"""Genera sitemap.xml (la llista de pàgines que llegeixen Google i altres cercadors).

Hi entren les pàgines de l'arrel i les pàgines .html dels materials que es veuen al
web (les de assets/js/materials.js sense «hidden: true»). Les unitats que no són a
materials.js (p. ex. les ocultes, que només s'obrin amb l'enllaç directe) no hi entren.
La data de cada pàgina és la de l'últim canvi a git.
Ús (des de l'arrel del web):  python3 _eines/web/sitemap.py
"""
import glob
import os
import re
import subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WEB = "https://fentmates.org/"
OCULTES = {"laboratori.html", "index-metro.html"}


def data(rel):
    d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT,
                       capture_output=True, text=True).stdout.strip()
    return d


def main():
    pagines = [os.path.basename(f) for f in sorted(glob.glob(os.path.join(ROOT, "*.html")))
               if os.path.basename(f) not in OCULTES]
    pagines.sort(key=lambda f: (f != "index.html", f))
    mats = []
    for linia in open(os.path.join(ROOT, "assets", "js", "materials.js"), encoding="utf-8"):
        if "url:" not in linia or "hidden: true" in linia:
            continue
        for u in re.findall(r'"(materials/[^"]+\.html)"', linia):
            if u not in mats and os.path.exists(os.path.join(ROOT, u)):
                mats.append(u)
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for rel in pagines + mats:
        loc = WEB + ("" if rel == "index.html" else rel)
        d = data(rel)
        out.append("  <url><loc>%s</loc>%s</url>" % (loc, "<lastmod>%s</lastmod>" % d if d else ""))
    out.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("sitemap.xml:", len(pagines), "pàgines de l'arrel +", len(mats), "materials")


if __name__ == "__main__":
    main()
