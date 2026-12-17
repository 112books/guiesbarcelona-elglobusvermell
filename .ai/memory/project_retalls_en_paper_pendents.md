---
name: Retalls «en paper» pendents d'aplicar — espera OK Xavi (17/12)
description: Les 11 portades retallades (*_en-paper.jpg) de Xavi estan rebudes però no aplicades; pendent que ell confirmi el mail del 17/12 per executar-les
type: project
originSessionId: 61836960-b27f-4f7b-ad6b-2d6ea0baa8db
---
Les imatges retallades sense logo (`*_en-paper.jpg`) de Xavi del 15/12 **no s'han aplicat encara**. Esperem que ell confirmi el mail del 17/12 (`.ai/resposta-xavi-2026-12-17-index-i-portades.md`) i, quan ho faci, s'executa aquesta comanda per aplicar-les totes:

```
python3 scripts/aplica-plans-nous.py --origen ~/Downloads/'Plànols APP' --aplica
```

**Why:** la carpeta `~/Downloads/Plànols APP/` és la que conté la portada anglesa d'Arq 1950-1975 **ja girada per Joan** (1177×1740, vertical); l'altra còpia a `~/Documents/Obsidian/elglobusvermell-web/Plànols APP/` encara té la versió apaïsada (1740×1177). Per això es passa `--origen` explícit en comptes del valor per defecte del script.

**How to apply:** quan Xavi confirmi, cal fer, en aquest ordre:
1. Executar l'ordre de dalt.
2. `python3 scripts/genera-portades-mitjanes.py` (regenerar les miniatures del carrusel).
3. Afegir `portada_paper: /img/publicacions/portada-paper/<slug>.jpg` als `_index.md` de les 11 publicacions afectades (Interiors d'illa i Poblenou no en tenen).
4. Build staging i validar cada plànol.
5. Un cop OK i validat pa11y + Pages, informar Xavi.

Les 11 slugs afectats: 09-25, 50-75, 76-08, barceloneta, biblioteques, gatcpac, marina, masies, mercats, new-babylon, tapies.

Taula completa de correspondència i dubtes resolts: `.ai/informe-pla-mail-xavi-2026-12-16.md` §4.3.
