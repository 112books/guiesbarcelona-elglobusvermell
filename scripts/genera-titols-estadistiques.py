#!/usr/bin/env python3
"""Genera titols.json: mapa de camí → títol de la pàgina, per a la pàgina
d'estadístiques (/admin/estadistiques/), que així ensenya títols i no URL.

Es passa el directori del build de Hugo i escriu el JSON al costat de la
pàgina d'estadístiques (per defecte, <build>/admin/estadistiques/titols.json).

Ús:
  python3 scripts/genera-titols-estadistiques.py public-prod
  python3 scripts/genera-titols-estadistiques.py public-prod --sortida /tmp/titols.json
"""
import argparse
import json
import os
import re

SUFIX = ' — Guies de Barcelona de El Globus Vermell'
TITOL = re.compile(r'<title>(.*?)</title>', re.S | re.I)
H1 = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S | re.I)
CANONICAL = re.compile(r'<link[^>]+rel=["\']?canonical["\']?[^>]+href=["\']?([^"\' >]+)', re.I)
TITOL_MOGUDA = 'Moguda'


def neteja(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    if s.endswith(SUFIX):
        s = s[: -len(SUFIX)]
    return s


def main():
    ap = argparse.ArgumentParser(description="Genera titols.json per a les estadístiques")
    ap.add_argument('build', help='directori del build de Hugo (p. ex. public-prod)')
    ap.add_argument('--sortida', default=None, help='camí del JSON (per defecte, dins el build)')
    args = ap.parse_args()

    arrel = args.build.rstrip('/')
    titols = {}
    mogudes = {}   # pàgines d'alias → camí de destí (per heretar-ne el títol)
    for dirpath, dirnames, filenames in os.walk(arrel):
        if 'index.html' not in filenames:
            continue
        cami = os.path.join(dirpath, 'index.html')
        rel = os.path.relpath(dirpath, arrel)
        url = '/' if rel == '.' else '/' + rel.replace(os.sep, '/') + '/'
        try:
            html = open(cami, encoding='utf-8', errors='ignore').read(20000)
        except OSError:
            continue
        m = TITOL.search(html)
        t = neteja(m.group(1)) if m else ''
        if not t:
            m = H1.search(html)
            t = neteja(m.group(1)) if m else ''
        if t == TITOL_MOGUDA:
            # Pàgina d'alias (redirecció del WordPress antic): agafem el títol del destí
            m = CANONICAL.search(html)
            if m:
                desti = m.group(1)
                desti = re.sub(r'^https?://[^/]+', '', desti)
                mogudes[url] = desti if desti.endswith('/') else desti + '/'
            continue
        if t:
            titols[url] = t

    # Les pàgines d'alias hereten el títol del destí, si el tenim
    for url, desti in mogudes.items():
        if desti in titols:
            titols[url] = titols[desti]

    sortida = args.sortida or os.path.join(arrel, 'admin', 'estadistiques', 'titols.json')
    os.makedirs(os.path.dirname(sortida), exist_ok=True)
    with open(sortida, 'w', encoding='utf-8') as fp:
        json.dump(titols, fp, ensure_ascii=False, indent=0, sort_keys=True)
    print(f"→ {sortida}: {len(titols)} títols")


if __name__ == '__main__':
    main()
