# Auditoria de pre-llançament (enllaços, redireccions, sitemap, JSON-LD)

**Data:** 22/12/2026 · **Build:** producció (~hugo --minify --environment production~), 22/12/2026

Dues eines noves, totes dues reexecutables:

- ~scripts/audita-prellancament.py~ — enllaços i recursos interns, canonicals, pàgines d'àlies, sitemap, ~robots.txt~, 404, ~llms.txt~ i blocs JSON-LD.
- ~scripts/mapa-redireccions.py~ — mapa de rutes velles → noves (CSV i regles nginx) i contrast amb les rutes antigues del WordPress. Detall a ~.ai/REDIRECCIONS.md~.

## Què s'ha trobat i què s'ha arreglat avui

- **8 enllaços interns trencats**, tots arreglats: 4 fitxes amb el camp ~web:~ sense ~https://~ (graner, la-bascula, la-chalmeta, bloc-dels-pescadors) i 2 enllaços d'arquitecte mal escrits a la pàgina del GATCPAC.
- **4 rutes d'arquitecte que donaven 404**, amb àlies nou: ~/arquitectes/a&eb/~, ~/arquitectes/albert-viaplana/~, ~/arquitectes/prince-smith-son/~ i ~/arquitectes/sv60-cordón-liñán-arquitectos/~.
- **6 rutes antigues del WordPress sense destí** (4 fitxes en esborrany i 2 artefactes del WordPress): pendents de decisió, a ~.ai/REDIRECCIONS.md~ § 5.
- **0 trencats** després dels arreglos, amb 35.568 enllaços i recursos comprovats.

## Redireccions

| | |
|---|---|
| Rutes antigues del WordPress (sitemap 2/9/2026) | 683 |
| Pàgines d'àlies al build | 906 |
| Àlies amb destí inexistent | 0 |
| Àlies en cadena | 0 |
| Rutes antigues sense destí | 6 |

## Resultat del build (22/12/2026)

Generada amb `scripts/audita-prellancament.py` sobre el build de producció (`hugo --minify --environment production`).

| Comprovació | Resultat |
|---|---|
| Pàgines del build | 1924 (906 d'alias) |
| Enllaços i recursos interns | 35568 |
| **Enllaços trencats** | **0** (0 destins) |
| Canonicals amb destí inexistent | 0 |
| Alias trencats | 0 |
| URLs al sitemap | 1011 (0 inexistents) |
| robots.txt / 404.html / llms.txt | sí / sí / sí |
| Blocs JSON-LD invàlids | 0 |

## Com es torna a passar

    hugo --minify --environment production -d /tmp/audit-prod
    python3 scripts/audita-prellancament.py --build /tmp/audit-prod --informe .ai/auditoria-prellancament-2026-12-22.md
    python3 scripts/mapa-redireccions.py --build /tmp/audit-prod --escriu
