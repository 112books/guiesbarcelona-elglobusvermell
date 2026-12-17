---
name: Portades retallades «en paper» — aplicades (17/12)
description: Els 11 retalls sense logo ni «CAT» de Xavi ja són a la columna esquerra dels plànols, més el títol del plànol a dalt de l'índex (17/12/2026)
type: project
originSessionId: 61836960-b27f-4f7b-ad6b-2d6ea0baa8db
---
Els retalls `*_en-paper.jpg` que Xavi va enviar el 15/12 **ja estan aplicats** (17/12, després que ell ho confirmés per mail). El que es va fer:

1. Imatges a `static/img/publicacions/portada-paper/<slug>.jpg` (1181×1509, tal com els va enviar) + versió de 560 px `<slug>-560.jpg` per a la columna esquerra (264 px), que genera `scripts/genera-portades-mitjanes.py` (ara també processa `portada-paper/`).
2. `portada_paper: /img/publicacions/portada-paper/<slug>.jpg` al front matter de les 11 publicacions: 09-25, 50-75, 76-08, barceloneta, biblioteques, gatcpac, marina, masies, mercats, new-babylon, tapies.
3. `themes/guiesbcn-elglobusvermell/layouts/publicacions/term.html`: el `data-portada` fa servir `portada_paper` si n'hi ha (i la seva `-560` si existeix) i, si no, `foto`.

**Why:** la repetició de logos a la columna esquerra (el logo d'Arquitectura i Urbanisme de Barcelona sortia dues vegades amb mides i textos diferents, i també el «CAT» de l'idioma) només passava aquí; als carrusels es continua veient la portada sencera. Interiors d'illa i Poblenou no tenen retall perquè la seva portada no porta ni logo ni idioma: mantenen la portada sencera (`foto`), ara servida en la versió de 560 px en comptes de la de 212 px.

**How to apply:** si algun dia s'han de canviar les portades, cal tocar els dos llocs (l'original i la `-560`), o bé esborrar la `-560` i tornar a passar `python3 scripts/genera-portades-mitjanes.py`. La còpia amb la portada anglesa d'Arq 1950-1975 **ja girada** continua sent `~/Downloads/'Plànols APP'` (la de `~/Documents/Obsidian/elglobusvermell-web/Plànols APP/` encara la té apaïsada).

**Relacionat:** el títol del plànol a dalt de l'índex lateral (petició de Xavi del 17/12, retocada per Joan perquè només surti quan la portada ja no és a la vista) viu a `themes/guiesbcn-elglobusvermell/assets/js/mapa.js` (bloc `duesColumnes`, `.pub2c-titol` + `IntersectionObserver`) i a `main.css` (`.pub2c-titol`, `.pub2c-titol-visible .pub2c-titol`).

**Pendent:** PDFs nous i portades per idioma de la resta del mail del 16/12 (segona passada). Taula completa de correspondència: `.ai/informe-pla-mail-xavi-2026-12-16.md` §4.3.
