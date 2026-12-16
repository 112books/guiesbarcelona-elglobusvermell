#!/usr/bin/env python3
"""
copia-wp-guies.py
Còpia de seguretat de LECTURA del WordPress de producció de les guies
(https://guiesbarcelona.elglobusvermell.org) abans del tall i la migració.

NO toca el WordPress: només fa peticions GET, a poc a poc.

Què copia
  rest/        Contingut públic de la REST API: entrades, pàgines, mèdia,
               categories, etiquetes, menús, tipus i taxonomies (JSON).
  site/        robots.txt, sitemap.xml i wp-sitemap*.xml.
  uploads/     Els fitxers de wp-content/uploads: l'original de cada mèdia i
               totes les imatges que citen les entrades i pàgines al contingut.
               Es descarreguen directament (estàtics de nginx, no passen per
               WordPress ni pel plugin WP Cerber).
  MANIFEST.sha256 i RESUM.md amb el recompte, mides i errors.

Què NO copia (cal una còpia al servidor: base de dades + wp-content)
  Usuaris, comentaris, configuració, plugins, tema, contingut no públic.
  Aquesta còpia NO substitueix un dump de la base de dades.

Seguretat envers el servidor (WP Cerber bloqueja el trànsit de robot a les
pàgines renderitzades): cap pàgina HTML, REST amb 1,5 s entre peticions, estàtics
amb 0,15 s, i S'ATURA SOLA davant d'un 403/429/503.

Es pot reprendre: no torna a baixar el que ja existeix.

Ús:
  python3 scripts/copia-wp-guies.py                 # a ../entrega-client/copia-wp-guies-<data>/
  python3 scripts/copia-wp-guies.py --desti RUTA
  python3 scripts/copia-wp-guies.py --nomes-rest    # sense imatges
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://guiesbarcelona.elglobusvermell.org"
UA = "LinuxBCN-copia-seguretat/1.0 (lectura; contacte: hola@linuxbcn.com)"
ARREL = Path(__file__).resolve().parent.parent
PAUSA_REST, PAUSA_ESTATIC = 1.5, 0.15
ATURA = {403, 429, 503}

REST = ["posts", "pages", "media", "categories", "tags", "menu-items", "menus", "types", "taxonomies"]
SITE = ["robots.txt", "sitemap.xml", "wp-sitemap.xml"]


class Aturat(Exception):
    pass


def get(url, binari=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        if e.code in ATURA:
            raise Aturat(f"El servidor ha respost {e.code} a {url}. M'aturo per no fer saltar la seguretat.")
        return e.code, b"", dict(e.headers or {})


def desa_rest(desti, nom, log):
    """Baixa tots els resultats paginats d'un endpoint de la REST API."""
    items, pag, total_pag = [], 1, 1
    sep = "&" if nom in ("types", "taxonomies") else "&"
    while pag <= total_pag:
        url = f"{BASE}/wp-json/wp/v2/{nom}?per_page=100&page={pag}"
        st, cos, cap = get(url)
        time.sleep(PAUSA_REST)
        if st == 400 and pag > 1:
            break
        if st != 200:
            log.append(f"REST {nom}: HTTP {st} a la pàgina {pag}")
            break
        dades = json.loads(cos)
        if isinstance(dades, dict):  # types / taxonomies
            items = dades
            break
        items.extend(dades)
        total_pag = int(cap.get("X-WP-TotalPages", cap.get("x-wp-totalpages", "1")))
        pag += 1
    (desti / "rest").mkdir(parents=True, exist_ok=True)
    (desti / "rest" / f"{nom}.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    return items


def urls_uploads(items_posts, items_media):
    urls = set()
    for m in items_media:
        if m.get("source_url"):
            urls.add(m["source_url"])
    patro = re.compile(r"https?://guiesbarcelona\.elglobusvermell\.org/wp-content/uploads/[^\s\"'<>)\\]+", re.I)
    for it in items_posts:
        txt = json.dumps(it, ensure_ascii=False).replace("\\/", "/")
        for u in patro.findall(txt):
            urls.add(u.rstrip(".,;"))
    return sorted(urls)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--desti", type=Path)
    ap.add_argument("--nomes-rest", action="store_true")
    args = ap.parse_args()
    desti = args.desti or ARREL.parent / "entrega-client" / f"copia-wp-guies-{datetime.date.today().isoformat()}"
    desti.mkdir(parents=True, exist_ok=True)
    log, inici = [], datetime.datetime.now()
    print(f"Destí: {desti}")

    try:
        dades = {}
        for nom in REST:
            dades[nom] = desa_rest(desti, nom, log)
            n = len(dades[nom])
            print(f"  REST {nom}: {n}")
        (desti / "site").mkdir(exist_ok=True)
        for f in SITE:
            st, cos, _ = get(f"{BASE}/{f}")
            time.sleep(PAUSA_REST)
            if st == 200:
                (desti / "site" / f).write_bytes(cos)
            else:
                log.append(f"site/{f}: HTTP {st}")
        if not args.nomes_rest:
            urls = urls_uploads(dades["posts"] + dades["pages"], dades["media"])
            print(f"  Fitxers d'uploads a baixar: {len(urls)}")
            ok = salta = 0
            for i, u in enumerate(urls, 1):
                ruta = urllib.parse.unquote(urllib.parse.urlparse(u).path).split("/wp-content/", 1)[1]
                dest = desti / ruta
                if dest.exists() and dest.stat().st_size > 0:
                    salta += 1
                    continue
                st, cos, _ = get(u)
                time.sleep(PAUSA_ESTATIC)
                if st == 200 and cos:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(cos)
                    ok += 1
                else:
                    log.append(f"{ruta}: HTTP {st}")
                if i % 100 == 0:
                    print(f"    {i}/{len(urls)} (baixats {ok}, ja existien {salta})")
            print(f"  Uploads: baixats {ok}, ja existien {salta}")
    except Aturat as e:
        log.append(str(e))
        print("\n!! " + str(e))

    # Manifest + resum
    fitxers = sorted(p for p in desti.rglob("*") if p.is_file() and p.name not in ("MANIFEST.sha256", "RESUM.md"))
    total = 0
    with open(desti / "MANIFEST.sha256", "w", encoding="utf-8") as mf:
        for p in fitxers:
            total += p.stat().st_size
            mf.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(desti)}\n")
    durada = datetime.datetime.now() - inici
    resum = [
        f"# Còpia del WordPress de les guies — {datetime.date.today().isoformat()}",
        "",
        f"- Origen: {BASE} (només lectura)",
        f"- Fitxers: {len(fitxers)} · {total / 1024 / 1024:,.1f} MB · durada {str(durada).split('.')[0]}",
        f"- Entrades: {len(json.loads((desti/'rest'/'posts.json').read_text())) if (desti/'rest'/'posts.json').exists() else 0}"
        f" · pàgines: {len(json.loads((desti/'rest'/'pages.json').read_text())) if (desti/'rest'/'pages.json').exists() else 0}"
        f" · mèdia: {len(json.loads((desti/'rest'/'media.json').read_text())) if (desti/'rest'/'media.json').exists() else 0}",
        "- NO inclou base de dades, usuaris, comentaris, plugins ni tema.",
        "",
        "## Incidències",
        *(["- " + l for l in log] or ["- Cap."]),
    ]
    (desti / "RESUM.md").write_text("\n".join(resum) + "\n", encoding="utf-8")
    print("\n" + "\n".join(resum))
    return 1 if log else 0


if __name__ == "__main__":
    sys.exit(main())
