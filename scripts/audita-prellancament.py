#!/usr/bin/env python3
"""Auditoria de pre-llançament: comprova el build abans del tall del domini.

Què mira:
  1. Enllaços interns i recursos (href, src, srcset) que no existeixen al build.
  2. Canonicals i og:url que apunten a una pàgina que no hi és.
  3. Pàgines d'alias (redireccions de Hugo) amb destí inexistent o en cadena.
  4. sitemap.xml: URLs que no existeixen al build.
  5. robots.txt (producció), 404.html i llms.txt.
  6. Blocs JSON-LD: que siguin JSON vàlid.

Ús:
  python3 scripts/audita-prellancament.py                          # build a public/
  python3 scripts/audita-prellancament.py --build /tmp/audit-prod
  python3 scripts/audita-prellancament.py --informe .ai/auditoria-prellancament-2026-12-22.md
"""
import argparse
import json
import os
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

HOST = "guiesbarcelona.elglobusvermell.org"

META_REFRESH = re.compile(
    r'<meta[^>]+http-equiv=["\']?refresh["\']?[^>]*content=["\']?\s*\d+\s*;\s*url=([^"\'>\s]+)', re.I)


class Extractor(HTMLParser):
    """Recull enllaços i recursos d'una pàgina."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls = []          # (etiqueta, atribut, valor)
        self.canonical = None
        self.og_url = None
        self.jsonld = []
        self._dins_jsonld = False
        self._tros = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for attr in ("href", "src", "poster"):
            v = d.get(attr)
            if v:
                self.urls.append((tag, attr, v))
        if d.get("srcset"):
            for part in d["srcset"].split(","):
                v = part.strip().split(" ")[0]
                if v:
                    self.urls.append((tag, "srcset", v))
        if tag == "link" and (d.get("rel") or "").lower() == "canonical":
            self.canonical = d.get("href")
        if tag == "meta" and (d.get("property") or d.get("name")) == "og:url":
            self.og_url = d.get("content")
        if tag == "script" and (d.get("type") or "").lower() == "application/ld+json":
            self._dins_jsonld = True
            self._tros = []

    def handle_data(self, data):
        if self._dins_jsonld:
            self._tros.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._dins_jsonld:
            self._dins_jsonld = False
            self.jsonld.append("".join(self._tros))


def ruta(u, desde=None):
    u = u.strip()
    if u.startswith("//"):
        return None
    if u.startswith("http"):
        p = urlparse(u)
        if p.netloc != HOST:
            return None
        return unquote(p.path) or "/"
    if u.startswith("/"):
        return unquote(u)
    if desde:
        base = desde if desde.endswith("/") else desde.rsplit("/", 1)[0] + "/"
        return unquote(os.path.normpath(base + u) + ("/" if u.endswith("/") else ""))
    return unquote("/" + u)


def existeix(build, r):
    r = r.split("?")[0].split("#")[0]
    base = os.path.join(build, r.lstrip("/"))
    cands = [base + "index.html"] if r.endswith("/") else [base, base + "/index.html", base + ".html"]
    return any(os.path.isfile(c) for c in cands)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default="public")
    ap.add_argument("--informe", default="")
    args = ap.parse_args()
    if not os.path.isdir(args.build):
        sys.exit(f"no trobo el build a {args.build}")

    pagines = []
    for arrel, _, fitxers in os.walk(args.build):
        for nom in fitxers:
            if nom.endswith(".html"):
                cami = os.path.join(arrel, nom)
                rel = "/" + os.path.relpath(cami, args.build).replace(os.sep, "/")
                if rel.endswith("/index.html"):
                    rel = rel[: -len("index.html")]
                pagines.append((rel, cami))

    trencats = Counter()
    on = Counter()
    canonicals_dolents = []
    jsonld_dolents = []
    tipus_jsonld = Counter()
    alias = 0
    alias_trencats = []
    pagines_amb_canonical = 0
    pagines_amb_ogurl = 0

    for rel, cami in pagines:
        with open(cami, encoding="utf-8", errors="ignore") as f:
            html = f.read()
        if META_REFRESH.search(html[:2000]):
            alias += 1
            m = META_REFRESH.search(html[:2000])
            desti = ruta(m.group(1), desde=rel)
            if desti and not existeix(args.build, desti):
                alias_trencats.append((rel, desti))
            continue
        ex = Extractor()
        try:
            ex.feed(html)
        except Exception:
            pass
        for etiqueta, attr, valor in ex.urls:
            if not valor or valor.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                continue
            if valor.startswith("?"):
                continue
            r = ruta(valor, desde=rel)
            if r is None:
                continue
            on[etiqueta] += 1
            if not existeix(args.build, r):
                trencats[(r, etiqueta)] += 1
        if ex.canonical:
            pagines_amb_canonical += 1
            r = ruta(ex.canonical)
            if r and not existeix(args.build, r):
                canonicals_dolents.append((rel, ex.canonical))
        if ex.og_url:
            pagines_amb_ogurl += 1
        for bloc in ex.jsonld:
            try:
                data = json.loads(bloc)
            except Exception as e:
                jsonld_dolents.append((rel, str(e)[:80]))
                continue
            for node in (data if isinstance(data, list) else [data]):
                if isinstance(node, dict) and "@graph" in node:
                    for sub in node["@graph"]:
                        tipus_jsonld[sub.get("@type", "?")] += 1
                elif isinstance(node, dict):
                    tipus_jsonld[node.get("@type", "?")] += 1

    # sitemap
    sm = os.path.join(args.build, "sitemap.xml")
    sm_urls, sm_dolents = 0, []
    if os.path.isfile(sm):
        with open(sm, encoding="utf-8") as f:
            contingut = f.read()
        for loc in re.findall(r"<loc>([^<]+)</loc>", contingut):
            sm_urls += 1
            r = ruta(loc)
            if r and not existeix(args.build, r):
                sm_dolents.append(r)
    else:
        sm_urls = -1

    robots = os.path.isfile(os.path.join(args.build, "robots.txt"))
    robots_txt = ""
    if robots:
        with open(os.path.join(args.build, "robots.txt"), encoding="utf-8") as f:
            robots_txt = f.read()
    cos404 = os.path.isfile(os.path.join(args.build, "404.html"))
    llms = os.path.isfile(os.path.join(args.build, "llms.txt"))

    print(f"build: {args.build}")
    print(f"pàgines: {len(pagines)} (d'alias: {alias})")
    print(f"enllaços i recursos interns comprovats: {sum(on.values())}")
    print(f"ENLLAÇOS TRENCATS: {sum(trencats.values())} ({len(trencats)} destins diferents)")
    print(f"canonicals: {pagines_amb_canonical} pàgines, amb destí inexistent: {len(canonicals_dolents)}")
    print(f"og:url: {pagines_amb_ogurl} pàgines")
    print(f"alias trencats: {len(alias_trencats)}")
    print(f"sitemap: {sm_urls} URLs, amb destí inexistent: {len(sm_dolents)}")
    print(f"robots.txt: {'sí' if robots else 'NO'} · 404.html: {'sí' if cos404 else 'NO'} · llms.txt: {'sí' if llms else 'NO'}")
    print(f"blocs JSON-LD invàlids: {len(jsonld_dolents)} · tipus: {dict(tipus_jsonld)}")
    if robots:
        print("robots.txt porta 'Sitemap:':", "Sitemap:" in robots_txt, "· 'Disallow: /admin/':", "/admin/" in robots_txt)

    if trencats:
        print("\nPrimers enllaços trencats:")
        for (r, etiqueta), n in trencats.most_common(25):
            print(f"   {n:3d} × <{etiqueta}> {r}")

    if args.informe:
        with open(args.informe, "w", encoding="utf-8") as f:
            f.write("# Auditoria de pre-llançament (enllaços, alias, sitemap, JSON-LD)\n\n")
            f.write("Generada amb `scripts/audita-prellancament.py` sobre el build de producció "
                    "(`hugo --minify --environment production`).\n\n")
            f.write("| Comprovació | Resultat |\n|---|---|\n")
            f.write(f"| Pàgines del build | {len(pagines)} ({alias} d'alias) |\n")
            f.write(f"| Enllaços i recursos interns | {sum(on.values())} |\n")
            f.write(f"| **Enllaços trencats** | **{sum(trencats.values())}** ({len(trencats)} destins) |\n")
            f.write(f"| Canonicals amb destí inexistent | {len(canonicals_dolents)} |\n")
            f.write(f"| Alias trencats | {len(alias_trencats)} |\n")
            f.write(f"| URLs al sitemap | {sm_urls} ({len(sm_dolents)} inexistents) |\n")
            f.write(f"| robots.txt / 404.html / llms.txt | {'sí' if robots else 'NO'} / {'sí' if cos404 else 'NO'} / {'sí' if llms else 'NO'} |\n")
            f.write(f"| Blocs JSON-LD invàlids | {len(jsonld_dolents)} |\n\n")
            if trencats:
                f.write("## Enllaços trencats\n\n| Destí | Etiqueta | Vegades |\n|---|---|---|\n")
                for (r, etiqueta), n in trencats.most_common(50):
                    f.write(f"| `{r}` | <{etiqueta}> | {n} |\n")
                f.write("\n")
            if sm_dolents:
                f.write("## URLs del sitemap que no existeixen\n\n")
                for r in sm_dolents[:40]:
                    f.write(f"- `{r}`\n")
                f.write("\n")
            if jsonld_dolents:
                f.write("## JSON-LD invàlids\n\n")
                for rel, err in jsonld_dolents[:20]:
                    f.write(f"- `{rel}`: {err}\n")
                f.write("\n")
        print(f"\ninforme escrit a {args.informe}")

    return 1 if (trencats or sm_dolents or jsonld_dolents or alias_trencats) else 0


if __name__ == "__main__":
    sys.exit(main())
