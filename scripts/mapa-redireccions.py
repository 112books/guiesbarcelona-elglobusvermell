#!/usr/bin/env python3
"""Mapa de redireccions: rutes velles del WordPress -> rutes noves del web.

Genera, a partir del build de producció, el mapa complet de redireccions
(les pàgines d'alias que fa Hugo) i el contrasta amb la llista d'URL antigues
del WordPress (.ai/MAPATGE-URLS.md, treta del sitemap.xml del WP el 2/9/2026).

Sortides (a servidor/redireccions/):
  - redireccions.csv          ruta_vella;ruta_nova;tipus;nota
  - nginx-redireccions.conf   regles "return 301" per al servidor (Debian + nginx)

Ús:
  python3 scripts/mapa-redireccions.py                       # build a public/
  python3 scripts/mapa-redireccions.py --build /tmp/audit-prod
  python3 scripts/mapa-redireccions.py --escriu               # escriu els fitxers
"""
import argparse
import csv
import os
import re
import sys
from urllib.parse import unquote, urlparse

HOST = "guiesbarcelona.elglobusvermell.org"
CARPETA = "servidor/redireccions"
MAPATGE = ".ai/MAPATGE-URLS.md"

META_REFRESH = re.compile(
    r'<meta[^>]+http-equiv=["\']?refresh["\']?[^>]*content=["\']?\s*\d+\s*;\s*url=([^"\'>\s]+)',
    re.I,
)
CANONICAL = re.compile(r'<link[^>]+rel=["\']?canonical["\']?[^>]+href=["\']?([^"\'>\s]+)', re.I)


def ruta(url, desde=None):
    """De URL absoluta o relativa a ruta dins del web (/camí/), sense escapat."""
    url = url.strip()
    if url.startswith("http"):
        p = urlparse(url)
        return unquote(p.path) or "/"
    if url.startswith("/"):
        return unquote(url)
    # relativa: es resol contra la carpeta de la pàgina que la conté
    if desde:
        base = desde if desde.endswith("/") else desde.rsplit("/", 1)[0] + "/"
        return unquote(os.path.normpath(base + url) + ("/" if url.endswith("/") else ""))
    return unquote("/" + url)


def fitxer_del_build(build, ruta_url):
    """Retorna el fitxer del build que serveix aquesta ruta, o None."""
    r = ruta(ruta_url).split("?")[0].split("#")[0]
    base = os.path.join(build, r.lstrip("/"))
    candidats = [base + "index.html"] if r.endswith("/") else [base, base + "/index.html", base + ".html"]
    for c in candidats:
        if os.path.isfile(c):
            return c
    return None


def llegeix_alias(build):
    """Recorre el build i retorna {ruta_vella: ruta_nova} per a cada pàgina d'alias."""
    mapa = {}
    for arrel, _, fitxers in os.walk(build):
        for nom in fitxers:
            if not nom.endswith(".html"):
                continue
            cami = os.path.join(arrel, nom)
            try:
                with open(cami, encoding="utf-8", errors="ignore") as f:
                    html = f.read(2000)
            except OSError:
                continue
            m = META_REFRESH.search(html)
            if not m:
                continue
            rel = "/" + os.path.relpath(cami, build).replace(os.sep, "/")
            if rel.endswith("/index.html"):
                rel = rel[: -len("index.html")]
            mapa[rel] = ruta(m.group(1), desde=rel)
    return mapa


def llegeix_mapatge_wp():
    """URL antigues del WordPress: primera columna de les taules de 3 columnes
    del mapatge (URL WP | URL Hugo | Estat). Les taules d'una sola columna són
    la col·lecció nova d'arquitectes, que no ve del WordPress."""
    if not os.path.isfile(MAPATGE):
        return []
    velles = []
    vist = set()
    with open(MAPATGE, encoding="utf-8") as f:
        for linia in f:
            if not linia.startswith("|"):
                continue
            cel·les = [c.strip() for c in linia.strip().strip("|").split("|")]
            if len(cel·les) < 2:
                continue
            primera = cel·les[0]
            if not primera.startswith("http") or HOST not in primera:
                continue
            if primera not in vist:
                vist.add(primera)
                velles.append(primera)
    return velles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default="public")
    ap.add_argument("--escriu", action="store_true", help="escriu els fitxers a servidor/redireccions/")
    args = ap.parse_args()

    if not os.path.isdir(args.build):
        sys.exit(f"no trobo el build a {args.build}: fes abans 'hugo --minify --environment production'")

    alias = llegeix_alias(args.build)
    velles_wp = llegeix_mapatge_wp()

    files = []
    for vella, nova in sorted(alias.items()):
        desti = fitxer_del_build(args.build, nova)
        nota = ""
        tipus = "alias"
        if desti is None:
            nota = "DESTÍ INEXISTENT"
            tipus = "trencada"
        elif ruta(nova) in alias:
            nota = "cadena: el destí també és un alias"
            tipus = "cadena"
        files.append((vella, ruta(nova), tipus, nota))

    cobertes = {ruta(u) for u in velles_wp}
    rutes_alias = set(alias)
    rutes_build = set()
    for arrel, _, fitxers in os.walk(args.build):
        for nom in fitxers:
            rel = "/" + os.path.relpath(os.path.join(arrel, nom), args.build).replace(os.sep, "/")
            if rel.endswith("/index.html"):
                rel = rel[: -len("index.html")]
            rutes_build.add(rel)

    sense = []
    for u in velles_wp:
        r = ruta(u)
        if r in rutes_alias:
            continue
        if r in rutes_build:
            continue  # mateixa adreça: no cal redirecció
        sense.append(r)

    print(f"build: {args.build}")
    print(f"alias al build: {len(alias)}")
    print(f"URL antigues del WordPress al mapatge: {len(velles_wp)}")
    print(f"alias trencats: {sum(1 for f in files if f[2] == 'trencada')}")
    print(f"alias en cadena: {sum(1 for f in files if f[2] == 'cadena')}")
    print(f"URL antigues sense destí ni alias: {len(sense)}")
    for r in sorted(sense):
        print("   sense destí:", r)

    if args.escriu:
        os.makedirs(CARPETA, exist_ok=True)
        csv_cami = os.path.join(CARPETA, "redireccions.csv")
        with open(csv_cami, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["ruta_vella", "ruta_nova", "tipus", "nota"])
            for fila in files:
                w.writerow(fila)
            for r in sorted(sense):
                w.writerow([r, "", "sense desti", "cal decidir destí (fitxa en esborrany, pàgina retirada o adreça nova)"])
        nginx_cami = os.path.join(CARPETA, "nginx-redireccions.conf")
        with open(nginx_cami, "w", encoding="utf-8") as f:
            f.write("# Redireccions 301 del web vell (WordPress) al web nou.\n")
            f.write("# Generat per scripts/mapa-redireccions.py el 2026-12-22. No editar a mà.\n")
            f.write("# Ús: incloure'l dins del bloc 'server' del subdomini (nginx de YunoHost),\n")
            f.write("# ABANS del 'try_files' que serveix el web nou.\n")
            f.write("# Les redireccions són de ruta exacta: només toquen les URL antigues.\n\n")
            for vella, nova, tipus, _ in files:
                if tipus == "trencada":
                    continue
                f.write(f"location = {vella} {{ return 301 {nova}; }}\n")
        print(f"escrit: {csv_cami} ({len(files)} redireccions + {len(sense)} sense destí)")
        print(f"escrit: {nginx_cami}")


if __name__ == "__main__":
    main()
