# Auditoria final d'accessibilitat — Guies de Barcelona (El Globus Vermell)

**Data:** 22 de desembre de 2026
**Objecte:** auditoria d'accessibilitat (WCAG 2.1 AA) abans del llançament
**Àmbit avaluat:** build de producció (`hugo --minify --environment production -d /tmp/audit-prod`), 1.018 pàgines reals
**Estat del repo:** només lectura (cap fitxer del web ni dels documents existents modificat; cap commit ni push)

---

## Resum

1. El web surt molt bé en l'estructura: `lang=ca` a 1.018/1.018 pàgines, un sol `h1` a 1.015/1.018, 0 imatges sense `alt`, 0 enllaços amb text genèric, 0 taules sense `th`, 0 `tabindex` positiu, 0 referències ARIA trencades.
2. `pa11y-ci` passa 15/15 URLs amb 0 errors en local (pa11y-ci 5.0.0 / axe-core 4.13.0), però només cobreix **15 URLs de 1.018 pàgines (1,5 %)** i **no veu cap estat dinàmic** (filtres actius, resultats de cerca, popups).
3. **Problema crític de contrast**: el text blanc sobre el color de cada publicació (`--pub-color`) no arriba a 4,5:1 en **9 dels 17 colors** (1,89:1 a 4,01:1) — afecta els filtres actius del mapa i l'etiqueta de publicació de les 654 fitxes d'edifici.
4. **Problema crític de teclat**: els marcadors de Leaflet són operables amb teclat al mapa general (`mapa.js:213-230`) però **no** al mapa de la portada (`home-mapa.js:23-25`) ni al mapa de la fitxa (`fitxa.js:47-64`), tot i que la declaració d'accessibilitat ho afirma.
5. La declaració de `/accessibilitat/` fa tres afirmacions que el codi contradiu (contrast 4,5:1, marcadors amb `tabindex`/`role=button`, `role`+`aria-label` a «mapa, navegació, seccions») — caldrà ajustar-la o arreglar el codi.

---

## Metodologia: què s'ha executat

| Ordre | Objectiu |
|-------|----------|
| `hugo --minify --environment production -d /tmp/audit-prod` | Build de producció aïllat (hugo v0.168.0 extended): 1.364 pàgines, 1.922 fitxers `.html` (1.018 pàgines reals + 904 àlies de redirecció) |
| `python3 /tmp/a11y_audit.py` (`bs4`) | Anàlisi estàtica de les 1.018 pàgines reals: `lang`, `h1`, jerarquia, imatges, enllaços, taules, formularis, ARIA, `tabindex`, `iframe`, botons |
| `python3 /tmp/contrast.py` | Càlcul de ratio de contrast de les 148 regles del CSS amb `color:` (fórmula WCAG 2.x sobre luminància relativa) |
| `python3 /tmp/pubcolor.py` | Contrast dels 17 valors `--pub-color` reals extrets del build |
| `hugo server --environment staging --port 1313` + `npx pa11y-ci --config .pa11yci.json` | Execució real de pa11y-ci (mateix procediment que el CI) |
| `grep`/lectura de `themes/guiesbcn-elglobusvermell/{layouts,assets}` | Revisió de codi de plantilles, CSS i JS (mapa, carrusel, fitxa, TTS) |

> Cap escriptura al repo: tots els scripts i el build són a `/tmp`.

---

## Resultats per àrea

| Àrea | Xifra | Valoració |
|------|-------|-----------|
| `lang` a l'`<html>` | 1.018/1.018 amb `lang=ca` | Cap problema |
| Un sol `h1` | 1.015/1.018 tenen exactament 1 `h1`; **0 pàgines amb més d'un**; 3 sense cap `h1` (`/mapa/`, `/admin/cms/`, `/admin/stats/`) | Important |
| Jerarquia de títols | 1 salt de nivell en 1 pàgina (`h1→h3`, `/admin/tipografia/`) | Menor |
| Imatges sense `alt` | 0 de 1.018 pàgines | Cap problema |
| Imatges amb `alt` buit | 3.021 ocurrències de només **2 fitxers** (logos SVG): 2.014 + 1.007 — tots dins d'enllaços amb `aria-label` o d'un `div aria-hidden` | Cap problema (correcte) |
| Enllaços amb text genèric | 0 («aquí», «més», «més informació», «llegir-ne més», «veure més», text buit) | Cap problema |
| Taules | 0 taules sense `<th>` | Cap problema |
| Formularis | 1 sol camp sense etiqueta a tot el web: `input[type=password]#pwd` de `/admin/stats/`. El formulari de contacte: 4/4 camps etiquetats, `aria-required`, `aria-describedby`, `role=alert`, `role=status` | Cap problema (públic) |
| ARIA mal posat | 31 instàncies d'`aria-label` en `div/section` sense `role` (ignorat per AT); 1 `aria-hidden` sobre contenidor amb camp focusable, resolt amb `tabindex=-1` | Menor |
| `aria-live` | 18 elements; 2 contenidors amb controls interactius a dins (`#mapa-filtres`, `#cerca-filtres` a `/mapa/`) | Important |
| Skip link | 1.007/1.018 pàgines (falten les 11 d'`/admin/`); és el primer element focusable | Cap problema (públic) |
| Ordre de tabulació | Cap `tabindex` > 0 (0 ocurrències) | Cap problema |
| IDs duplicats | `id="llistat"` duplicat a 11 pàgines de publicació | Important |
| Contrast del CSS | 21 regles amb `color:` per sota de 4,5:1 (de 148); 41 per sota de 7:1 | Crític |
| `prefers-reduced-motion` | 3 blocs al CSS, però `scroll-behavior: smooth` i l'scroll suau del carrusel no hi estan coberts | Menor |
| Àrees clicables | 4 grups per sota de 44 px (32 px, 24 px, 33,6 px); cap per sota de 24 px (WCAG 2.2 SC 2.5.8 es compliria) | Menor |
| Teclat (mapes) | `mapa.js`: sí (marcadors amb `tabindex`, `role=button`, `aria-label`, Enter/Espai). `fitxa.js` i `home-mapa.js`: **no** | Crític |
| Teclat (carrusels) | Botons reals amb `aria-label`, fletxes ←/→, `aria-pressed` als punts, clons de l'infinit amb `aria-hidden`+`tabindex=-1`; 0 trampes de focus | Cap problema |
| Estat dels botons de filtre | 0 `aria-pressed` a `mapa.js`; només classe `.actiu` + `opacity` | Important |
| `pa11y-ci` local | 15/15 URLs, 0 errors | Cap problema (però cobertura baixa) |
| Cobertura de `pa11y-ci` | 15 URLs / 1.018 pàgines reals = 1,5 %; 1 de les 15 és un àlies | Important |

---

## Punts per gravetat

### CRÍTIC

#### C1 · Contrast: text blanc sobre els colors de publicació (9 de 17 colors per sota de 4,5:1)

**Evidència** — `themes/guiesbcn-elglobusvermell/assets/css/main.css`:

- línia 601-602: `.filtre-btn.actiu { background: var(--pub-color, #333); color: #fff; }`
- línia 887-888: `.fitxa-pub-tag { background: color-mix(in srgb, var(--pub-color, #888), #000 20%); color: #fff; }`
- línia 2711: `.cerca-resultat-xip { background: var(--pub-color, #888); color: #fff; }`
- línia 634: `.filtre-btn-info { background: #f0f0f0; color: var(--pub-color, #888); }` (la icona SVG fa `stroke: currentColor`)

Ratios calculats amb la fórmula WCAG sobre els 17 valors `--pub-color` extrets del build:

| `--pub-color` | Fitxa (blanc s/ color+20 % negre) | Filtre actiu (blanc s/ color) | Icona «i» (color s/ #f0f0f0) | Ocurrències al build |
|---|---|---|---|---|
| `#f39367` (Masies) | **3,50** ✗ | **2,29** ✗ | **2,01** ✗ | 175 |
| `#76b82a` (Jardins interiors) | **3,70** ✗ | **2,42** ✗ | **2,13** ✗ | 162 |
| `#f59c00` (Barceloneta) | **3,34** ✗ | **2,18** ✗ | **1,91** ✗ | 122 |
| `#b2bc00` (Revolució tranquil·la) | **3,22** ✗ | **2,08** ✗ | **1,83** ✗ | 118 |
| `#adc0c5` (Avantguarda) | **2,92** ✗ | **1,89** ✗ | **1,66** ✗ | 85 |
| `#f472b6` | **4,01** ✗ | **2,65** ✗ | **2,32** ✗ | 2 |
| `#c084fc` | **3,97** ✗ | **2,64** ✗ | **2,32** ✗ | 2 |
| `#fb923c` | **3,46** ✗ | **2,26** ✗ | **1,99** ✗ | 2 |
| `#4ade80` | **2,71** ✗ | **1,74** ✗ | **1,53** ✗ | 2 |
| `#213b89`, `#5e6f81`, `#006d6b`, `#2f296c`, `#861c66`, `#d1112d`, `#6f4110` | 5,37–14,64 ✓ | 5,16–12,69 ✓ | 4,53–11,14 ✓ | 744 |

Afecta: `.fitxa-pub-tag` present a **654 fitxes d'edifici**, els botons de filtre del mapa (`/mapa/` i `/elements/`, que és un àlies de `/mapa/`) i els xips de resultat de cerca. La declaració de `/accessibilitat/` diu literalment «paleta revisada per complir la ràtio mínima de 4.5:1 en text».

*Per què `pa11y` no ho veu:* a la càrrega inicial cap botó de filtre de publicació està `.actiu` (només «Cap», que fa servir el fallback `#333` → 12,5:1). El contrast deficient només apareix **després** d'un clic, i pa11y només analitza l'estat inicial. I la regla `color-contrast` d'axe marca com a *incomplete* (no com a error) els elements amb `opacity` — i `mapa.js:452/471/479` posa `style.opacity` a 0,45/0,4.

**Com arreglar-ho (fitxer concret):** generar a la CSS, per a cada publicació, dues variables: `--pub-color-fons` (el color fosc que passi 4,5:1 amb blanc) per als fons amb text blanc (`.fitxa-pub-tag`, `.cerca-resultat-xip`, `.filtre-btn.actiu` a `main.css:601`, `:887`, `:2711`) i `--pub-color-text` (el color enfosquit que passi 4,5:1 sobre `#f0f0f0`) per a `.filtre-btn-info` (`:634`). Alternativa ràpida i segura: aplicar `color-mix(in srgb, var(--pub-color) 45%, #000)` per al fons dels elements amb text blanc i `color-mix(in srgb, var(--pub-color) 70%, #000)` per al text de la icona «i». El color pur (`--pub-color`) es pot seguir fent servir per a vores i punts, que són gràfics (llindar 3:1).

#### C2 · Els marcadors del mapa de la portada i de la fitxa no són operables amb teclat

**Evidència:**

- `assets/js/mapa.js:213-230`: cada `circleMarker` rep `tabindex="0"`, `role="button"`, `aria-label` i un `keydown` que obre el popup amb Enter/Espai. ✔
- `assets/js/fitxa.js:47-64`: `L.circleMarker(...)` sense `tabindex`, sense `role`, sense `keydown`; només `m.on('click', ...)` (línia 63) per navegar.
- `assets/js/home-mapa.js:23-25`: igual, només `m.bindPopup(...)`; cap `tabindex`, cap `role`, cap manejador de teclat.
- `grep -c 'tabindex' assets/js/fitxa.js assets/js/home-mapa.js` → 0 i 0.

Conseqüència: **653 fitxes** amb `#fitxa-mapa` (`elements/single.html:347`) i la **portada** tenen marcadors que un usuari de teclat no pot enfocar ni activar. És una fallada de WCAG 2.1.1 (Nivell A). La declaració d'`/accessibilitat/` afirma el contrari («marcadors interactius del mapa (Leaflet) amb `tabindex`, `role="button"`, `aria-label` i suport Enter/Espai»).

**Com arreglar-ho:** extreure el bloc de `mapa.js:213-230` a una funció reutilitzable i cridar-la des de `fitxa.js` (després de la línia 54) i `home-mapa.js` (després de la línia 24), amb el mateix `aria-label` (`punt.title + ', ' + adreça`) i el mateix `keydown`. Alternativa: afegir a `fitxa.js:44-65` i `home-mapa.js:17-27` les 5 línies de `setAttribute` + `addEventListener`.

---

### IMPORTANT

#### I1 · `/mapa/` no té cap títol (ni `h1` ni cap `h1-h6`)

**Evidència:** `grep -o '<h[1-6][^>]*>' /tmp/audit-prod/mapa/index.html` → **cap coincidència** (0 títols a tota la pàgina). `themes/guiesbcn-elglobusvermell/layouts/mapa/list.html` comença directament amb `<div class="mapa-contenidor">` (línia 3): no hi ha cap `<h1>`. És l'única pàgina pública del web sense títol.

Agravant: `layouts/partials/head.html:4-12` fa `location.replace('/mapa/')` quan l'ample és ≤48rem, o sigui que **tot el trànsit mòbil de la portada aterra en una pàgina sense cap encapçalament**. `/mapa/` és també l'entrada «Mapa» del menú principal.

**Com arreglar-ho:** afegir un `<h1>` a `layouts/mapa/list.html` (per exemple `<h1 class="sr-only">Mapa dels elements</h1>` per no canviar el disseny, o visible). Mateix patró que `layouts/temes/single.html`, que sí que en porta.

#### I2 · Els botons de filtre del mapa no comuniquen el seu estat

**Evidència:** `grep -c 'aria-pressed' assets/js/mapa.js` → **0**. L'estat es pinta només amb classes i opacitat:

- `mapa.js:451-452`: `btn.classList.toggle('actiu', actiu); btn.style.opacity = actiu ? '1' : '0.45';`
- `mapa.js:459` («Cap»), `:470-471` (temes), `:478-479` (col·leccions) — mateix patró.

Contrast amb la resta del web, que sí que ho fa bé: `layouts/en-paper/list.html:25-26` (`aria-pressed="true/false"` als xips) i `assets/js/fitxa.js:95` (`dot.setAttribute('aria-pressed', ...)`). Els botons són `<button>` de debò (correcte), però per a un lector de pantalla són 15 botons idèntics sense estat. WCAG 4.1.2 / 1.3.1.

**Com arreglar-ho:** a `mapa.js`, als quatre punts on es fa `classList.toggle('actiu', ...)`, afegir-hi `btn.setAttribute('aria-pressed', String(actiu))`, i inicialitzar `aria-pressed="false"` en crear cada botó (línies 547, 643, 693) i `"true"` al botó «Cap» (línia 509).

#### I3 · `<main>` duplicat (niat) a `/contacte/`

**Evidència:** `_default/baseof.html:13` ja obre `<main id="main" tabindex="-1">`, i `layouts/contacte/list.html:2` n'obre un altre: `<main class="pagina-contingut contacte-pagina">`. Recompte del build: **`/contacte/index.html` té 2 `<main>`** (la resta de pàgines en tenen 1, excepte `/admin/cms/` que en té 0).

Conseqüència: dos punts de referència `main` niats, i el `#main` del skip link apunta al de fora. `pa11y` no ho detecta perquè la regla `landmark-no-duplicate-main` està marcada com a *best-practice*, no WCAG2AA.

**Com arreglar-ho:** a `layouts/contacte/list.html:2`, canviar `<main ...>` per `<div class="pagina-contingut contacte-pagina">` i el `</main>` de la línia 103 pel `</div>` corresponent. Les regles CSS de `.contacte-pagina` seleccionen per classe, no per etiqueta, així que no haurien de canviar.

#### I4 · `id="llistat"` duplicat a 11 pàgines de publicació

**Evidència:** anàlisi exacta amb `bs4` de les 1.018 pàgines → **11 pàgines** amb `llistat` 2 cops: `/publicacions/{76-08, poblenou, 09-25, 50-75, masies, gatcpac, mercats, marina, barceloneta, biblioteques, interiors-illa}/`.

Causa: `layouts/publicacions/term.html:120` (`<section class="llistat-cronologic" id="llistat">`) xoca amb l'`id` que Goldmark genera per al títol `## Llistat` dels fitxers `content/ca/publicacions/*/_index.md` → `<h2 id=llistat>Llistat</h2>` (comprovat al build: `...<h2 id=llistat>Llistat</h2>...<section class=llistat-cronologic id=llistat>`).

És una fallada de WCAG 2.1 **4.1.1 (Nivell A)**. El CI no la pot detectar: a l'axe-core 4.13.0 que porta pa11y-ci 5.0.0, la regla `duplicate-id` té `enabled: false` i els tags `wcag2a-obsolete`, `deprecated` (comprovat dins `axe.js` del paquet instal·lat).

**Com arreglar-ho:** canviar l'`id` de la plantilla (`layouts/publicacions/term.html:120` → `id="llistat-cronologic"`) — cap enllaç del web apunta a `#llistat` (`grep -rn '#llistat' themes/ layouts/` → 0). Si es vol mantener l'àncora, canviar el títol del markdown a «## Llistat cronològic».

#### I5 · `aria-live` en contenidors que contenen controls interactius

**Evidència:**

- `layouts/mapa/list.html:7`: `<div id="mapa-filtres" ... aria-live="polite" aria-label="Filtres del mapa">`
- `layouts/mapa/list.html:9`: `<div id="cerca-filtres" ... aria-live="polite" aria-label="Cercador del mapa">`
- Mateix patró a `layouts/publicacions/term.html:31` i `layouts/temes/single.html:28`.

A dins d'aquests contenidors, `mapa.js` injecta **tots** els botons de filtre i els `input`/`select` de cerca (línies 496-900). Una regió `aria-live` no ha de contenir elements enfocables: els canvis dins del contenidor es poden anunciar com a text interminable i l'anunci s'interromp en moure el focus. A més, `mapa.js:892` ja crea una regió específica per als resultats (`resultatsEl.setAttribute('aria-live', 'polite')`), que és la manera correcta.

Nota addicional: `aria-label` en un `<div>` sense `role` no és vàlid a ARIA 1.2 i els lectors de pantalla l'ignoren (vegeu M1).

**Com arreglar-ho:** treure `aria-live="polite"` de les 4 línies esmentades i deixar-hi només `role="group"` (o `role="search"` per al cercador) amb l'`aria-label`. L'anunci de resultats ja el fa `mapa.js:892`.

#### I6 · Les fletxes del teclat naveguen entre fitxes sense avisar

**Evidència:** `assets/js/fitxa.js:143-159`: un `keydown` enganxat a `document` que, amb ArrowLeft/ArrowRight, fa `window.location.href = prev.href` / `next.href`. Només s'exclouen `INPUT/TEXTAREA/SELECT` i `contentEditable` (línia 151) i els events ja `defaultPrevented`.

Conseqüència: en qualsevol de les 654 fitxes, prémer ← o → mentre el focus és al cos de la pàgina, en un enllaç qualsevol o a la barra de navegació **canvia de pàgina**. Un usuari de teclat que intenti desplaçar-se o que premi una fletxa per error perd el context. No hi ha manera de desactivar-ho.

**Com arreglar-ho:** posar el manejador al contenidor de la fitxa en lloc de `document`, o eliminar-lo, perquè la navegació entre fitxes ja és possible amb els enllaços visibles `.fitxa-nav-prev`/`.fitxa-nav-next` (que són enllaços reals).

#### I7 · Cobertura de `pa11y-ci`: 15 URLs i un àlies

Vegeu la secció específica més avall.

---

### MENOR

#### M1 · `aria-label` en `div`/`section` sense `role` (31 instàncies)

**Evidència** (recompte sobre el build): `Descarregues del plànol-guia` ×13, `Cercador de la publicació` ×11, `Cercador del tema` ×4, `Mapa interactiu dels elements` ×1, `Filtres del mapa` ×1, `Cercador del mapa` ×1. Tots són `aria-label` en un `div` o `section` sense `role`, on ARIA 1.2 el prohibeix: el nom accessible es descarta.

**Com arreglar-ho:** afegir `role="group"` (o `role="search"`) a `layouts/mapa/list.html:7,9`, `layouts/publicacions/term.html:31`, `layouts/temes/single.html:28` i al `mapa-contenidor` de `layouts/elements/list.html:9`, que no en porta cap.

#### M2 · Altres contrastos per sota de 4,5:1 (fora dels colors de publicació)

**Evidència** (tots de `main.css`, fons blanc o `#f0f0f0` segons la regla):

| Línia | Selector | Text / fons | Ratio |
|---|---|---|---|
| 422 | `.terms-count` | `#888` / `#fff` | 3,54 ✗ |
| 1752 | `.fitxa-dada dt` (només <36rem) | `#999` / `#fff` | 2,85 ✗ |
| 1283 | `.publicacio-idioma-placeholder` | `#999` / `#f0f0f0` | 2,50 ✗ |
| 2272 | `.stats-update` (admin) | `#888` / `#fff` | 3,54 ✗ |
| 2291 | `.stats-lab` (admin) | `#888` / `#fff` | 3,54 ✗ |
| 621 | `.filtre-btn-info` (fallback) | `#888` / `#f0f0f0` | 3,11 ✗ |
| 276 | `.accessibilitat-badge svg` (gràfic) | `#16a34a` / `#fff` | 3,29 ✗ (llindar gràfics: 3:1) |
| 533 | `.filtre-grup-label` | `#767676` / `#fff` | 4,54 ✓ (just) |
| 562 | `.filtre-input::placeholder` | `#767676` / `#fff` | 4,54 ✓ (just) |
| 289 | `--footer-gris` (`.site-footer`) | `#6f7375` / `#fff` | 4,79 ✓ |

Noteu que `.fitxa-dada dt` **descendeix** de 5,74:1 (línia 931, `#666`) a 2,85:1 a mòbil (línia 1752) — les etiquetes de la fitxa («Adreça», «Arquitectes», «Any») perden el contrast just al mòbil.

**Com arreglar-ho:** substituir `#999` per `#767676` (4,54:1) a les línies 1752 i 1283, i `#888` per `#6f7375` (4,79:1) a 422, 2272, 2291 i 621. El verd del badge: `#15803d` (5,06:1).

#### M3 · `prefers-reduced-motion` incomplet

**Evidència:** hi ha 3 blocs `@media (prefers-reduced-motion: ...)` (línies 2591, 2640, 2665) que només cobreixen el `scroll-snap` de la portada i l'animació de la fletxa del hero. Queden sense cobrir:

- `main.css:69`: `html { scroll-behavior: smooth; }`
- `assets/js/carrusel-plans.js:37` i `:46`: `track.scrollTo({ ..., behavior: 'smooth' })` i `scrollBy({ behavior: 'smooth' })`
- `main.css:2676-2687`: l'overlay `splash-mobil` (pantalla sencera, 1,6 s, `baseof.html:47-62`)

**Com arreglar-ho:** afegir `@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }` a `main.css` i comprovar `window.matchMedia('(prefers-reduced-motion: reduce)').matches` a `carrusel-plans.js` per posar `behavior: 'auto'`.

#### M4 · El splash mòbil tapa la pàgina 1,6 s

**Evidència:** `baseof.html:47-62` + `main.css:2676-2687`: `position: fixed; inset: 0; z-index: 2000`, es mostra un cop per sessió al mòbil durant 1.600 ms, sense botó de tancament i amb `aria-hidden="true"`. Els elements de sota segueixen essent enfocables mentre és visible (no hi ha `inert`), i com que el splash no és focusable, el primer Tab porta a un enllaç invisible.

**Com arreglar-ho:** afegir `inert` a `<main>`, `<header>` i `<footer>` mentre el splash és visible, o treure'l. Com a mínim, no mostrar-lo amb `prefers-reduced-motion: reduce`.

#### M5 · Cercadors en viu sense anunci dels resultats

**Evidència:** `layouts/404.html` (buscador en viu, `<ul id="e404-resultats">`): no té `aria-live` ni `role="status"`; el resultat buit és `<a class="e404-buit">Cap resultat</a>` (un enllaç sense `href`, no enfocable). `layouts/arquitectes/terms.html:5-7` + `assets/js/arquitectes.js:16-45`: la cerca en viu amaga `<li>` i mostra `#arquitectes-sense-resultats` sense regió viva. Contrast amb `mapa.js:892`, que sí que en té.

**Com arreglar-ho:** afegir `role="status" aria-live="polite"` a `#arquitectes-sense-resultats` i un `<p>` comptador amb la mateixa funció al `404.html`.

#### M6 · Àrees clicables per sota de 44 px

**Evidència** (mesures de la CSS, no del DOM renderitzat): `.nav-icon` 2rem = 32 px al mòbil (`main.css:163-167`), `.fitxa-descarrega` mínim 1,5rem = 24 px (`:703-704`), `.filtre-btn-info` `min-width: 2rem` = 32 px (`:628`), `.fitxa-carrusel-btn` 2,1rem = 33,6 px al mòbil (`:830`). En canvi, els punts del carrusel fan 2,75rem = 44 px (`:808-809`) i el botó a escriptori 2,5rem = 40 px.

Cap per sota de 24 px, així que **WCAG 2.2 SC 2.5.8 es compliria**; no arriba a l'SC 2.5.5 (AAA, 44 px). Els objectius principals del menú mòbil (32 px) són petits per a dits.

**Com arreglar-ho:** pujar `.nav-icon` a 2,75rem al mòbil i `.fitxa-descarrega` a `min-width/min-height: 2.75rem`.

#### M7 · Errada al nom accessible del mapa de la fitxa

**Evidència:** `layouts/elements/single.html:347`: `aria-label="Ubicació a l'mapa"` (hauria de ser «al mapa»). És el nom que sent un lector de pantalla, i surt a 653 fitxes.

**Com arreglar-ho:** canviar el text per `aria-label="Ubicació al mapa"`.

#### M8 · CSS mort: tema nocturn `html.tema-b` (i `tema-a`/`tema-c`)

**Evidència:** `grep -rl 'tema-b' /tmp/audit-prod --include='*.html' | wc -l` → **0** (també 0 per a `tema-a` i `tema-c`, que només apareixen a `main.css:1484-1570` i `:1583-1665`). El que `mapa.js:57-58` afegeix són `tema-<slug del tema transversal>`, no `tema-a/b/c`. Si mai s'activa el tema nocturn, `.site-footer` (`#6b7280` sobre `#111827` = 3,67:1) incompliria.

**Com arreglar-ho:** esborrar els blocs `html.tema-a/b/c` de `main.css` o activar-los amb les correccions de contrast.

#### M9 · Pàgines d'`/admin/` fora de tot control automàtic

**Evidència:** 11 pàgines reals a `/admin/` (cms, com-es-publica, galeria, guia-usuaris, guia, index, instal-la-al-mobil, revisio ×2, stats, tipografia): **cap té skip link** (1.007/1.018 el tenen, i les 11 que falten són aquestes), `/admin/cms/` i `/admin/stats/` no tenen `h1`, `/admin/stats/` té un `input[type=password]` sense etiqueta (`#pwd`), i `/admin/tipografia/` té l'únic salt de jerarquia del web (`h1 → h3`). Cap entrada de `.pa11yci.json` hi apunta.

**Com arreglar-ho:** decidir si són públiques. Si ho són, afegir una etiqueta per al camp `pwd` a `static/admin/stats/index.html` i un `h1` a cms i stats. Si són internes, no cal res però convé saber-ho.

---

### CAP PROBLEMA (comprovat)

- **Idioma**: `lang=ca` a 1.018/1.018 pàgines; `hreflang` ca + x-default correctes (`head.html:19-20`).
- **Un sol `h1`**: 0 pàgines amb més d'un `h1` a tot el web.
- **Imatges**: 0 `<img>` sense atribut `alt` a les 1.018 pàgines. Els 3.021 `alt` buits són decoratius i legítims: el logo del header (`partials/header.html:3-9`, dins d'un `<a aria-label>`) i el del splash (`baseof.html:8`, dins d'un `div aria-hidden`).
- **Enllaços**: 0 enllaços amb text genèric; el filtre va buscar «aquí», «més», «més informació», «llegir-ne més», «llegir més», «veure més», «veure», «info», «detalls» i enllaços buits. Els botons «‹»/«›» dels carrusels porten `aria-label` (`carrusel-plans.html:27-28`, `elements/single.html:313-314`).
- **Taules**: les 4 taules del web tenen `<th>`.
- **Formulari de contacte** (`layouts/contacte/list.html`): 3 camps + 1 casella, tots amb `<label for>` o dins del `<label>`, `required`+`aria-required`, `aria-describedby` cap a l'error, `aria-invalid` gestionat (línies 113-121), `role="alert"` a cada error, focus automàtic al primer error (línia 180) i `role="status"` + `tabindex="-1"` + `focus()` per al missatge de resultat (línies 17 i 194-215). El honeypot (`aria-hidden` + `tabindex="-1"`, línies 91-94) és correcte.
- **ARIA**: `aria-labelledby`/`aria-describedby` trencats: **0**; `iframe` sense `title`: 0; botons sense nom accessible: 0; 18 elements amb `aria-live`.
- **Skip link**: `baseof.html:11`, és el primer element focusable del document (abans del `<header>`), estil a `main.css:207-227` i `main:focus { outline: none }` a `:229`.
- **Focus visible**: regla global `:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px }` (`:189-192`) més 25 regles específiques (filtres, marcadors de Leaflet, dots, fletxes, logo del hero, cercador, pub2c…). Contrast del contorn `#222222` sobre blanc = 15,91:1; on s'usa `#1a5fb4` = 6,29:1.
- **`tabindex`**: 0 elements amb valor positiu (cap alteració de l'ordre natural).
- **Viewport**: `width=device-width,initial-scale=1` a 1.018/1.018 pàgines, sense `maximum-scale` ni `user-scalable=no`.
- **Carrusel de fotografies de la fitxa** (`fitxa.js:78-138`): botons reals amb `aria-label`, punts amb `aria-pressed` (`:95`), contador `role="status"` (`elements/single.html:323`), fletxes ←/→ amb el focus a dins del carrusel, sense trampa de focus.
- **Carrusel de plànols** (`carrusel-plans.js`): les fletxes són `<button>` amb `aria-label`; els clons del bucle infinit reben `aria-hidden="true"` i `tabindex="-1"` (`:115-116`), o sigui que no dupliquen parades de tabulació.
- **Leaflet**: `keyboard` no es desactiva enlloc (`mapa.js:75`, `fitxa.js:16`, `home-mapa.js:8`), per tant el contenidor del mapa rep `tabindex="0"` i el desplaçament amb fletxes; `scrollWheelZoom: false` evita la captura de la roda.
- **Botons del filtre del mapa**: són `<button>` de debò (`mapa.js:508, 547, 643, 693`), amb `<a>` per a la informació de la publicació i `aria-expanded` per al panell de tema (`mapa.js:724, 736, 1204-1218`, etc.). Només falta l'estat (vegeu I2).
- **Brot d'error 404** (`layouts/404.html`): té `h1`, `<label for>` al cercador i `autofocus`.

---

## Cobertura de `pa11y-ci` (detall)

**Configuració actual** — `.pa11yci.json`: `standard: WCAG2AA`, `timeout: 10000`, `wait: 2000`, 15 URLs, prefix `http://localhost:1313/guiesbarcelona-elglobusvermell/` (coincideix amb el `baseURL` de `config/staging/hugo.toml`).

**Execució local** (`hugo server --environment staging --port 1313` + `npx pa11y-ci --config .pa11yci.json`), resultat resumit:

```
Running Pa11y on 15 URLs:
 > .../guiesbarcelona-elglobusvermell/                            - 0 errors
 > .../guiesbarcelona-elglobusvermell/mapa/                      - 0 errors
 > .../guiesbarcelona-elglobusvermell/elements/antic-escorxador/ - 0 errors
 > .../guiesbarcelona-elglobusvermell/publicacions/interiors-illa/ - 0 errors
 > .../guiesbarcelona-elglobusvermell/arquitectes/enric-miralles-i-moya/ - 0 errors
 > .../contacte/ - 0 errors
 > .../presentacio/ - 0 errors
 > .../en-paper/ - 0 errors
 > .../accessibilitat/ - 0 errors
 > .../404.html - 0 errors
 > .../temes/ - 0 errors
 > .../temes/espai-public/ - 0 errors
 > .../temes/art-public/ - 0 errors
 > .../temes/dones-arquitectes/ - 0 errors
 > .../temes/nomenclator-femeni/ - 0 errors
OK 15/15 URLs passed
```

**Què cobreix** (12 tipus de pàgina): portada, mapa, fitxa d'edifici (1 de 654), detall de publicació (1 de 14), fitxa d'arquitecte (1 de 321, via redirecció), contacte, presentació, en-paper, accessibilitat, 404, índex de temes, 4 temes transversals (4 de 4).

**Què queda sense cobrir** (xifres del build de producció, 1.018 pàgines reals tant sols comptant les reals):

| Tipus de pàgina | Pàgines | Cobertes | Comentari |
|---|---|---|---|
| Índex d'arquitectes (abecedari + cerca en viu) | 1 | **0** | `/arquitectes/` no hi és |
| Fitxa d'arquitecte | 321 | 1 (via àlies) | l'URL del config és un **àlies** |
| Índex de publicacions | 1 | **0** | `/publicacions/` no hi és |
| Detall de publicació | 14 | 1 | falten 13 (11 amb `id=llistat` duplicat) |
| Legal: `/legal/`, `/legal/avis-legal/`, `/legal/privacitat/`, `/legal/cookies/` | 4 | **0** | inclou la privacitat enllaçada al formulari |
| `/llicencia/`, `/credits/` | 2 | **0** | |
| Fitxa d'edifici | 654 | 1 | la mostra triada (`antic-escorxador`) té `--pub-color: #5e6f81`, que **passa** el contrast (5,16:1): no detectaria C1 |
| `/admin/*` | 11 | **0** | decisió pendent (vegeu M9) |

**Problema de l'àlies:** la 5a URL del config és `arquitectes/enric-miralles/`, que al build de producció és una pàgina de redirecció (`<meta http-equiv=refresh content="0; url=.../arquitectes/enric-miralles-i-moya/">`). pa11y hi arriba igualment (segueix el refresc, i la sortida mostra la URL final), però la prova depèn d'un àlies generat per Hugo i del temps d'espera de 2 s.

**URLs concretes que caldria afegir** (13, totes verificades existents al build de producció):

```json
"http://localhost:1313/guiesbarcelona-elglobusvermell/arquitectes/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/arquitectes/enric-miralles-i-moya/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/arquitectes/oriol-bohigas-i-guardiola/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/publicacions/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/publicacions/poblenou/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/elements/masia-ca-la-figuera/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/elements/biblioteca-jaume-fuster/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/elements/antics-magatzems-sepu/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/legal/privacitat/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/legal/avis-legal/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/llicencia/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/credits/",
"http://localhost:1313/guiesbarcelona-elglobusvermell/temes/art-public/"
```

Raó de cada tria: `elements/masia-ca-la-figuera/` és de Masies de Barcelona (`#f39367`, el pitjor cas de contrast); `elements/biblioteca-jaume-fuster/` és una de les 4 fitxes amb carrusel de fotos (>1 imatge); `elements/antics-magatzems-sepu/` és d'Avantguarda (`#adc0c5`, 1,89:1); `publicacions/poblenou/` té l'`id=llistat` duplicat; `arquitectes/` és l'única pàgina amb cerca en viu i abecedari. (`arquitectes/enric-miralles/` es pot treure o deixar com a prova de redirecció.)

Amb aquesta llista es passaria de 15 a 27 URLs i es cobririen tots els tipus de pàgina pública llevat de les d'administració.

---

## CI: què s'executa al workflow vs. què he avaluat

`.github/workflows/accessibilitat.yml`:

| Element | Al CI | A la meva auditoria | Coincideix? |
|---|---|---|---|
| Config pa11y | `.pa11yci.json` | el mateix fitxer | ✔ |
| Versió de pa11y-ci | `npm install -g pa11y-ci` (sense versió fixa → avui 5.0.0) | `npx pa11y-ci@latest` → 5.0.0, axe-core 4.13.0 | ✔ |
| Servidor | `hugo server --environment staging --bind 0.0.0.0 --port 1313` | `hugo server --environment staging --port 1313` | ✔ (només el bind) |
| Versió de Hugo | **v0.159.0** (fitxer descarregat al workflow) | **v0.168.0** local | ✘ — no he comprovat el build amb 0.159.0 |
| HTML auditat | `hugo server` **sense `--minify`** → HTML sense minificar | build de producció **amb `--minify`** | ✘ formalment; les diferències són espais i cometes (`lang=ca` en lloc de `lang="ca"`), sense efecte semàntic conegut |
| Entorn del build | `staging` (afegeix `noindex`, treu OG/Twitter) | `production` | Cap efecte en accessibilitat |
| Espera per pàgina | 2.000 ms | 2.000 ms | ✔ |

Altres observacions del workflow: fa servir `ubuntu-latest` amb el Chrome que porta puppeteer (cap `PUPPETEER_EXECUTABLE_PATH`; al meu entorn he hagut d'apuntar al Chrome del sistema i usar `npm_config_cache=/tmp/npmcache` perquè `~/.npm` no és escrivible); la acció falla el job si pa11y falla (`|| { kill $SERVER_PID; exit 1; }`), però **no hi ha cap pas que comprovi si l'àlies del config ha canviat** ni cap límit de cobertura; i no hi ha cap `report` ni artefacte amb el detall dels errors quan falla.

---

## Accions prioritzades abans del llançament

1. **Arreglar el contrast dels colors de publicació** (C1) — `main.css:601-602, 634, 887-888, 2711`: enfosquir el fons dels elements amb text blanc i el color de la icona «i» fins a 4,5:1 per als 9 colors que fallen. És el punt que més usuaris afecta (654 fitxes + mapa) i el que contradiu la declaració pública.
2. **Fer operables amb teclat els marcadors de `fitxa.js` i `home-mapa.js`** (C2) — reutilitzar el bloc de `mapa.js:213-230`.
3. **Posar un `<h1>` a `/mapa/`** (I1) — `layouts/mapa/list.html:3`, perquè és on aterra la portada mòbil.
4. **Afegir `aria-pressed` als botons de filtre del mapa** (I2) — `mapa.js:451, 459, 470, 478`.
5. **Treure el `<main>` niat de `/contacte/`** (I3) — `layouts/contacte/list.html:2` i `:103`.
6. **Resoldre l'`id="llistat"` duplicat** (I4) — `layouts/publicacions/term.html:120` → `id="llistat-cronologic"`.
7. **Ampliar `.pa11yci.json` amb les 13 URLs de la llista** i substituir l'àlies `arquitectes/enric-miralles/` per l'URL real (I7).
8. **Treure `aria-live` dels contenidors de filtres i cercadors** (I5) i posar-hi `role="group"`/`"search"` (això també resol M1).
9. **Limitar o eliminar la navegació global amb fletxes** (I6) — `fitxa.js:143-159`.
10. **Corregir els grisos de contrast menor** (M2): `#999`→`#767676` (línies 1752, 1283) i `#888`→`#6f7375` (422, 2272, 2291, 621).
11. **Actualitzar la declaració de `/accessibilitat/`** perquè digui la veritat sobre el que ja es compleix i el que queda pendent, o acabar d'arreglar els punts 1, 2 i 5. La frase «Contrast de color: paleta revisada per complir la ràtio mínima de 4.5:1 en text» no és certa avui.
12. Menors, si hi ha temps: `prefers-reduced-motion` per a `scroll-behavior` i el carrusel (M3), `aria-label="Ubicació al mapa"` (M7), splash mòbil amb `inert` (M4), `role="status"` als cercadors del 404 i d'arquitectes (M5), i esborrar el CSS mort dels temes `a/b/c` (M8).

---

## Què no hem pogut comprovar

- **Proves amb lectors de pantalla reals** (NVDA, JAWS, VoiceOver) ni amb usuaris amb discapacitat: cap de les conclusions sobre anuncis, ordre de lectura o noms accessibles ve d'una prova amb AT; surt d'inspecció del DOM i de la especificació ARIA.
- **Contrast renderitzat**: tots els ratios són **calculats** amb la fórmula de luminància relativa a partir dels valors del CSS i del build, no mesurats sobre una captura. No he comprovat visualment els elements amb `opacity` (per exemple l'opacitat 0,45 dels filtres inactius de `mapa.js:452`), que encara baixen més el contrast efectiu però que no he quantificat.
- **Estats dinàmics de la interfície**: filtres actius, resultats de cerca, popups de Leaflet, carrusels en moviment, TTS en marxa. `pa11y-ci` només analitza l'estat inicial de cada URL, i jo no he automatitzat els estats posteriors: és possible que hi hagi més problemes de contrast o de nom accessible que només apareguin interactuant.
- **Zoom 200 %/400 %, reflow i text espaiat** (WCAG 1.4.4, 1.4.10, 1.4.12): no ho he provat amb navegador ni amb cap eina.
- **Àrees clicables reals**: les mides són de la CSS (en `rem`), no de `getBoundingClientRect()` en un navegador.
- **Build amb Hugo 0.159.0** (el del CI): només he comprovat amb la 0.168.0 local. No puc assegurar que el HTML generat per 0.159.0 sigui idèntic.
- **El `pa11y-ci` del CI no l'he executat en un `ubuntu-latest`** sinó al macOS local amb el Chrome del sistema; els 15/15 en verd són meus, i el proper push els ha de confirmar al CI.
- **Les pàgines d'`/admin/`** (11) només les he passades per l'anàlisi estàtica bàsica (`h1`, skip link, `label`); no les he revisat ni funcionalment ni visualment.
- **El WordPress de producció** (`guiesbarcelona.elglobusvermell.org`): no hi he entrat gens. Tot l'informe es refereix exclusivament al build de Hugo.
