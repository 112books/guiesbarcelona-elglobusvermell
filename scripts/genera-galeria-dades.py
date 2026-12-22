#!/usr/bin/env python3
"""
genera-galeria-dades.py
Regenera admin-intern/galeria/dades.json a partir del front matter real de
content/ca/elements/*.md.

S'executa sol a cada desplegament (.github/workflows/deploy-prod.yml), abans
de Hugo, perquè la galeria de l'administrador ensenyi sempre el que hi ha a
les fitxes. Abans s'havia d'executar a mà i el fitxer es va quedar al 30/7.

Una foto només compta si el fitxer existeix a static/: si una fitxa en
declara una que no hi és, la galeria la marca com a «foto trencada» (no com
a «amb foto»), igual que el visitant no la veuria.

Tampoc compta com a foto d'un edifici un fitxer idèntic (byte a byte) a una
portada de plànol-guia de static/img/publicacions/ (cas detectat el 16/12/2026:
quatre biblioteques tenien la portada del plànol com a «foto»). Es marca com a
«foto_portada» i la galeria la tracta com a «sense foto». No es modifica cap
fitxa: només canvia com la mostra aquesta eina.

Ús: python3 scripts/genera-galeria-dades.py
"""
import hashlib
import json
import sys
from pathlib import Path

import yaml

ARREL = Path(__file__).resolve().parent.parent
ELEMENTS_DIR = ARREL / "content" / "ca" / "elements"
STATIC_DIR = ARREL / "static"
OUT_FILE = ARREL / "admin-intern" / "galeria" / "dades.json"  # fora de static/: no es publica
PORTADES_DIR = STATIC_DIR / "img" / "publicacions"
EXTENSIONS_IMG = {".jpg", ".jpeg", ".png", ".webp"}


def hash_fitxer(path):
    return hashlib.md5(path.read_bytes()).hexdigest()


def hashos_portades():
    """MD5 de totes les portades de plànol-guia (en qualsevol idioma/mida)."""
    return {
        hash_fitxer(p)
        for p in PORTADES_DIR.glob("*")
        if p.is_file() and p.suffix.lower() in EXTENSIONS_IMG
    }


def llegeix_front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    parts = text.split("\n---", 1)
    if len(parts) < 2:
        return {}
    return yaml.safe_load(parts[0][3:]) or {}


def main():
    items = []
    errors = 0
    portades = hashos_portades()
    for f in sorted(ELEMENTS_DIR.glob("*.md")):
        if f.name == "_index.md":
            continue
        try:
            meta = llegeix_front_matter(f)
        except yaml.YAMLError as e:
            print(f"AVÍS: no s'ha pogut llegir {f.name}: {e}", file=sys.stderr)
            errors += 1
            continue
        foto = meta.get("foto") or None
        trencada = None
        portada = None
        if foto:
            fitxer = STATIC_DIR / str(foto).lstrip("/")
            if not fitxer.is_file():
                trencada, foto = foto, None
            elif hash_fitxer(fitxer) in portades:
                portada, foto = foto, None
        items.append({
            "slug": f.stem,
            "title": meta.get("title", f.stem),
            "foto": foto,
            "foto_trencada": trencada,
            "foto_portada": portada,
            "pubs": meta.get("publicacions", []) or [],
        })

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    amb = sum(1 for i in items if i["foto"])
    trenc = sum(1 for i in items if i["foto_trencada"])
    port = sum(1 for i in items if i["foto_portada"])
    print(f"Escrit {OUT_FILE.relative_to(ARREL)}: {len(items)} elements, "
          f"{amb} amb foto, {trenc} amb foto trencada, "
          f"{port} amb la portada del plànol com a foto")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
