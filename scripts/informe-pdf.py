#!/usr/bin/env python3
"""Munta l'informe d'auditoria en HTML (i PDF amb weasyprint).

Ajunta el resum digerible i els quatre informes (.ai/auditoria-*.md) en un sol
document amb la imatge de LinuxBCN, un índex i salts de pàgina entre informes.

Ús:
  python3 scripts/informe-pdf.py                 # escriu .ai/informe-auditoria.html
  python3 scripts/informe-pdf.py --pdf           # i el PDF amb weasyprint
"""
import argparse
import html
import os
import re
import subprocess
import sys

RESUM = ".ai/auditoria-resum-2026-12-22.md"
INFORMES = [
    (".ai/auditoria-prellancament-2026-12-22.md", "Enllaços, redireccions i dades estructurades"),
    (".ai/auditoria-accessibilitat-2026-12-22.md", "Accessibilitat (WCAG 2.1 AA)"),
    (".ai/auditoria-seguretat-2026-12-22.md", "Seguretat"),
    (".ai/auditoria-seo-2026-12-22.md", "SEO i cercadors"),
]
SORTIDA_HTML = ".ai/informe-auditoria-2026-12-22.html"
SORTIDA_PDF = ".ai/informe-auditoria-2026-12-22.pdf"

# Dades que no han de sortir a la versió que es comparteix
SANEJAR = [
    ("195.201.2.76", "[adreça del servidor]"),
    ("-p 21100", "-p [port]"),
    ("21100", "[port]"),
    ("tech@", "[usuari]@"),
    ("87:fd:58:6c:49:4e:ac:8e:7c:36:0a:ca:9f:ab:fb:7c", "[fingerprint]"),
    ("~/.ssh/linuxbcn", "[clau SSH]"),
]

ESTIL = """
:root{
  --bg:#ffffff; --header-bg:#fdf6ef;
  --ink:#111110; --ink-head:#262626; --ink2:#555550; --ink3:#6f6f6a;
  --accent:#d4600a; --accent-text:#ad5209; --accent-faint:#fef0e6;
  --border:#ddddd8;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  --display:"Helvetica Neue",Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:15.5px;line-height:1.6;-webkit-font-smoothing:antialiased}
header.site-header{background:var(--header-bg);border-bottom:1px solid var(--border);padding:1.4rem 1.5rem 1.1rem}
.header-inner{max-width:1100px;margin:0 auto;display:flex;align-items:baseline;gap:1.4rem;flex-wrap:wrap}
.brand-name{font-family:var(--display);font-weight:700;font-size:1.6rem;letter-spacing:-.025em;line-height:1;color:var(--ink)}
.brand-name .bcn{color:var(--accent)}
.brand-tagline{font-family:var(--mono);font-size:.65rem;color:var(--ink3);letter-spacing:.03em;line-height:1;border-left:1px solid var(--border);padding-left:1.4rem}
main{max-width:760px;margin:0 auto;padding:2.2rem 1.4rem 5rem}
.eyebrow{font-family:var(--mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-text);margin:0 0 .5rem}
h1{font-family:var(--display);font-size:2rem;line-height:1.12;letter-spacing:-.02em;color:var(--ink-head);margin:0 0 .6rem}
.meta{font-family:var(--mono);font-size:.78rem;color:var(--ink3);margin:0 0 1.8rem;padding-bottom:1.2rem;border-bottom:1px solid var(--border)}
h2{font-family:var(--display);font-size:1.22rem;letter-spacing:-.01em;color:var(--ink-head);margin:2.2rem 0 .7rem;padding-top:1rem;border-top:1px solid var(--border)}
section.informe h2{border-top:0;padding-top:0;margin-top:0}
h3{font-size:1rem;color:var(--ink-head);margin:1.3rem 0 .35rem}
p{margin:0 0 .95rem;color:var(--ink2)}
strong{color:var(--ink)}
ul,ol{margin:0 0 .95rem;padding-left:1.25rem;color:var(--ink2)}
li{margin:.3rem 0}
a{color:var(--accent-text);word-break:break-word}
code{font-family:var(--mono);font-size:.86em;background:var(--accent-faint);padding:.05rem .3rem;border-radius:3px;color:var(--ink)}
pre{background:#faf9f7;border:1px solid var(--border);border-radius:5px;padding:.8rem .9rem;overflow-x:auto;font-size:.82em;line-height:1.45}
pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;margin:.6rem 0 1.2rem;font-size:.88em}
th,td{border:1px solid var(--border);padding:.42rem .55rem;text-align:left;vertical-align:top;color:var(--ink2)}
th{background:#f7f6f3;color:var(--ink);font-weight:600}
blockquote{margin:.6rem 0 1rem;padding:.2rem 0 .2rem 1rem;border-left:3px solid var(--accent);color:var(--ink2)}
hr{border:0;border-top:1px solid var(--border);margin:1.8rem 0}
.indice{background:#faf9f7;border:1px solid var(--border);border-radius:6px;padding:1rem 1.2rem;margin:0 0 2rem}
.indice h2{margin:0 0 .5rem;border:0;padding:0;font-size:1rem}
.indice ol{margin:0;padding-left:1.2rem}
.indice a{text-decoration:none}
section.informe{page-break-before:always}
section.resum{page-break-after:auto}
.annex{font-family:var(--mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-text);margin:0 0 .3rem}
@page{size:A4;margin:16mm 15mm 18mm}
@media print{
  body{font-size:10.2pt;line-height:1.48}
  header.site-header{padding:.8rem 0 .7rem;border-bottom:1px solid var(--border);background:none}
  main{max-width:none;padding:0}
  h1{font-size:20pt}
  h2{font-size:13pt;page-break-after:avoid}
  h3{font-size:11pt;page-break-after:avoid}
  p,li{orphans:3;widows:3}
  table{font-size:8.6pt;page-break-inside:auto}
  tr{page-break-inside:avoid}
  pre{font-size:8.2pt;page-break-inside:avoid}
  a{text-decoration:none}
}
"""


def sanea(text):
    for vell, nou in SANEJAR:
        text = text.replace(vell, nou)
    return text


def converteix(md):
    import markdown

    return markdown.markdown(
        md, extensions=["tables", "fenced_code", "sane_lists", "attr_list"], output_format="html5"
    )


def treu_primer_h1(md):
    """Retorna (titol, md sense el primer h1)."""
    m = re.search(r"^#\s+(.+)$", md, re.M)
    if not m:
        return "", md
    return m.group(1).strip(), md[: m.start()] + md[m.end():]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()

    resum = open(RESUM, encoding="utf-8").read() if os.path.isfile(RESUM) else ""
    _, resum = treu_primer_h1(resum)

    seccions = []
    for i, (cami, titol) in enumerate(INFORMES, start=1):
        if not os.path.isfile(cami):
            print("falta:", cami, file=sys.stderr)
            continue
        md = sanea(open(cami, encoding="utf-8").read())
        _, cos = treu_primer_h1(md)
        seccions.append((i, titol, converteix(cos)))

    indice = "".join(
        f'<li><a href="#informe-{i}"><strong>{html.escape(t)}</strong></a></li>' for i, t, _ in seccions
    )

    parts = [
        "<!doctype html>",
        '<html lang="ca">',
        "<head>",
        '<meta charset="utf-8">',
        "<title>Auditoria del web — Guies de Barcelona d'El Globus Vermell (22/12/2026)</title>",
        f"<style>{ESTIL}</style>",
        "</head>",
        "<body>",
        '<header class="site-header"><div class="header-inner">'
        '<span class="brand-name">Linux<span class="bcn">BCN</span></span>'
        '<span class="brand-tagline">Auditoria del web · Guies de Barcelona d\u2019El Globus Vermell</span>'
        "</div></header>",
        "<main>",
        '<p class="eyebrow">Auditoria final abans del llançament</p>',
        "<h1>Guies de Barcelona d\u2019El Globus Vermell</h1>",
        '<p class="meta">22 de desembre de 2026 · resum i quatre informes · linuxbcn.com</p>',
        '<nav class="indice"><h2>Contingut</h2><ol>'
        "<li><a href=\"#resum\"><strong>Resum</strong></a></li>" + indice + "</ol></nav>",
        '<section class="resum" id="resum">',
        "<h2>Resum</h2>",
        converteix(resum),
        "</section>",
    ]
    for i, titol, cos in seccions:
        parts.append(f'<section class="informe" id="informe-{i}">')
        parts.append(f'<p class="annex">Informe {i} de {len(seccions)}</p>')
        parts.append(f"<h2>{html.escape(titol)}</h2>")
        parts.append(cos)
        parts.append("</section>")
    parts += [
        "<hr>",
        '<p class="meta">LinuxBCN · hola@linuxbcn.com · linuxbcn.com — document generat el 22/12/2026 '
        "amb <code>scripts/informe-pdf.py</code> a partir dels informes de <code>.ai/</code>.</p>",
        "</main>",
        "</body>",
        "</html>",
    ]

    html_out = "\n".join(parts)
    with open(SORTIDA_HTML, "w", encoding="utf-8") as f:
        f.write(html_out)
    print(f"escrit: {SORTIDA_HTML} ({len(html_out)//1024} KB)")

    if args.pdf:
        subprocess.run(["weasyprint", SORTIDA_HTML, SORTIDA_PDF], check=True)
        print(f"escrit: {SORTIDA_PDF} ({os.path.getsize(SORTIDA_PDF)//1024} KB)")


if __name__ == "__main__":
    main()
