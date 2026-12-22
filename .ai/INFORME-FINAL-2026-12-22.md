# Informe final del projecte — Guies de Barcelona d'El Globus Vermell

**Data:** 22/12/2026 · **Per a:** Joan (LinuxBCN) · **Estat:** el web és a punt per al tall del domini; falta el `sudo` del servidor i l'OK del tall.

---

## 1. Què és aquest document

Recull, en un sol lloc, **tot el que s'ha fet** al projecte des del primer commit (9 de juliol de 2026) fins avui, les **quatre auditories finals** fetes el 22 de desembre i **les hores** que hi ha registrades.

Les xifres són totes verificades contra el repositori o contra el build de producció del 22/12/2026. Els quatre informes complets de les auditories són a part (vegeu § 8).

---

## 2. El projecte en xifres

| | |
|---|---|
| Fitxes d'elements | **659** |
| Plànols-guia publicats | **13** |
| Arquitectes | **274** |
| Pàgines reals del build de producció | **1.018** |
| Redireccions de rutes velles del WordPress | **906** |
| URL al sitemap | **1.011** |
| Enllaços interns trencats | **0** |
| Redireccions amb destí inexistent | **0** |
| Fitxers al repositori | 1.955 |
| Commits | 2.324 |
| Hores registrades | `**188 h** (522 tasques, 10/6 – 22/12) |
| Canvis documentats al tauler del client | 115 fets · 49 decisions · 7 tasques obertes |

---

## 3. Què s'ha fet

### 3.1 Plataforma i migració

- **Del WordPress a Hugo 0.159/0.168**, amb tema propi (`themes/guiesbcn-elglobusvermell`) i sense cap dependència de Google.
- **Entorns:** local, staging a GitHub Pages (amb `noindex` i robots bloquejat) i la configuració de producció al domini `guiesbarcelona.elglobusvermell.org`.
- **Importació del contingut** des del dump SQL del WordPress: 659 fitxes amb coordenades, 13 publicacions, arquitectes, i **837 imatges optimitzades** (0 enllaços externs a les fitxes).
- **Redireccions** de totes les rutes velles: 906 pàgines d'àlies, i el mapa complet per passar-les a 301 al servidor (vegeu `.ai/REDIRECCIONS.md`).
- **Pla de migració al servidor** (`.ai/PLA-MIGRACIO-SERVIDOR.md`): accés SSH comprovat, dos escenaris, bloquejadors i ordre de treball.
- **Formulari de contacte** amb `envia.php` propi (`servidor/contacte/envia.php`), amb validació al servidor i trampa per a robots.

### 3.2 Contingut

- Neteja de la migració: 75 fitxes amb l'etiqueta «Categoria:» enganxada al text, autors i anys barrejats, textos tallats, adreces normalitzades, geocodificació de les 659 fitxes (una sola sense coordenada, a propòsit).
- Tipus d'intervenció normalitzats (i dos de nous, «Interiorisme» i «Nou edifici»), criteris d'autoria, duplicats d'arquitectes, nomenclàtor, «Anys de les xifres»...
- **CMS d'editors** (Sveltia) amb desplegable tancat per als tipus, i **renom automàtic**: si un editor canvia el títol d'una fitxa o d'un arquitecte, l'adreça, els àlies i les fitxes es refan sols (`scripts/renom.py`).
- **Verificació diària de les xifres** publicades a la portada (659 / 13 / 274 / 1928–2026) contra el contingut (`scripts/verifica-numeros-web.py` i workflow).

### 3.3 Mapa, cerca i rutes

- **Mapa** amb Leaflet i OpenStreetMap, tiles de Stadia Maps, marcadors amb els colors de cada plànol, **pins partits** (meitat i meitat o pastís) quan un element és de més d'un plànol.
- **Filtre per plànol** i **filtre per col·lecció** (Períodes, Tipologies, Barris, Art), excloent i amb els botons rodons.
- Cerca per època, arquitecte i text; accés directe al mapa des del mòbil.
- **Paleta oficial de colors** (13 colors) aplicada als pins i a les etiquetes.
- **Índex lateral** dels plànols-guia amb les dues columnes i les portades retallades.

### 3.4 Disseny, accessibilitat i rendiment

- **Peu de pàgina** nou en tres columnes amb el suport de l'Ajuntament; **pàgina de crèdits** posada al dia.
- **Accessibilitat:** `pa11y-ci` (WCAG 2.1 AA) al CI, 15/15 URLs en verd; enllaç de salt, focus visible, `lang`, `alt` a totes les imatges, formulari amb etiquetes i avisos accessibles, teclat als marcadors del mapa principal.
- **Rendiment:** portades de 560 px, imatges redimensionades per script, CSS i JS amb empaquetat i SRI, càrrega diferida.

### 3.5 SEO i dades estructurades

- Canonicals, `og:url` i sitemap al domini final; `robots.txt` per entorn; `llms.txt`; pàgina 404 amb cercador.
- **JSON-LD** a 654 fitxes (LandmarksOrHistoricalBuildings + WebPage amb speakable), 274 Person, 63 Organization i el WebSite.
- 906 redireccions de les rutes antigues del WordPress.

### 3.6 Seguretat i privadesa

- **Analítica privada** amb GoatCounter (sense galetes, 0 `Set-Cookie` comprovat), amb els scripts servits des del nostre domini i SRI.
- **Cap secret viu** al repositori ni a l'historial (10.116 blobs escanejats).
- Formulari amb neteja de capçaleres, validació i honeypot.
- `.gitignore` curós: les fotos originals i els documents del client no entren al repo.

### 3.7 Automatitzacions (GitHub Actions)

- **Deploy** a staging a cada push; **accessibilitat** (pa11y-ci); **estadístiques** (GoatCounter); **verificació de números**; avís per correu dels desplegaments.

### 3.8 Relació amb el client

- **Tauler de revisió** (`/admin/revisio/` i `/admin/stats/`): 115 canvis marcats com a fets amb el seu enllaç per verificar, 49 decisions obertes, i tot el que s'ha demanat i respost.
- **Correus** arxivats a `.ai/MAILS/` (cada un amb el que demanava i el que vam respondre).
- **Dues fases:** el 22/12 es va proposar a en Xavi d'acotar el projecte i deixar les peticions noves (miniatures de foto als llistats, etc.) per a una segona fase.

---

## 4. Les auditories finals (22/12/2026)

Quatre informes, tots amb el build de producció del dia i amb les xifres a la mà:

| Auditoria | Informe | Veredicte |
|---|---|---|
| **Pre-llançament** (enllaços, redireccions, sitemap, JSON-LD) | `.ai/auditoria-prellancament-2026-12-22.md` | 0 enllaços trencats, 0 redireccions trencades, 0 JSON-LD invàlids, 1.011 URLs al sitemap totes existents |
| **Accessibilitat** (WCAG 2.1 AA) | `.ai/auditoria-accessibilitat-2026-12-22.md` | 2 crítics, 7 importants, 9 menors; pa11y-ci 15/15 en verd; 0 imatges sense alt, 0 enllaços genèrics, `lang` correcte a 1.018/1.018 |
| **Seguretat** | `.ai/auditoria-seguretat-2026-12-22.md` | 0 crítics, 8 importants, 15 menors; 0 secrets a l'arbre i a l'historial; formulari correcte |
| **SEO** | `.ai/auditoria-seo-2026-12-22.md` | canonicals 1.007/1.007 correctes, JSON-LD 1.629/1.629 vàlid; punts greus en descripcions, títols, pes d'imatges i enllaçat intern |

### Què s'ha arreglat el mateix 22/12

- **Meta descripcions de les fitxes**: un error d'ordre a `head.html` feia que 976 de 1.007 pàgines compartissin la mateixa descripció de 39 caràcters. Ara cada pàgina fa servir la seva (335 descripcions diferents).
- **/mapa/ sense títol**: ara té un `h1` (per a lectors de pantalla).
- **`<main>` duplicat a /contacte/**: corregit.
- **Pàgina 404**: títol en català i `noindex`.
- **Contrasenya en text pla** en un document intern d'un repo públic: retirada (era inerta: el dashboard no en té).
- **4 enllaços trencats** (camps `web:` sense `https://`) i **2 enllaços d'arquitecte** mal escrits: corregits.
- **4 rutes antigues** que donaven 404: amb àlies nou.

### Què queda de les auditories (decisions o feina per a després)

- **Accessibilitat (crític):** el text blanc sobre el color de cada plànol no arriba a 4,5:1 en 9 dels 17 colors, i els marcadors del mapa de les fitxes i de la portada no es poden fer servir amb teclat. Són arreglos de CSS i JS, però el color és la paleta oficial del client: cal el seu OK.
- **SEO (important):** 671 pàgines encara fan servir la descripció genèrica del lloc (n'hi ha prou amb escriure'n o generar-les), els títols arrosseguen un sufix de 42 caràcters, les fotos de les fitxes pesen massa (mediana 352 KB, màxim 4,2 MB) i les 654 fitxes no tenen cap enllaç intern `<a href>` (les URLs només viuen dins el JavaScript del mapa).
- **Seguretat (important):** `/admin/` és públic (sense autenticació: `/admin/stats/analytics.json`, `/admin/revisio/tasques.json`...), el repo públic conté la infraestructura interna del servidor (`.ai/`), falta SRI a Chart.js i a Sveltia, el formulari no té límit de freqüència, i caldrà posar capçaleres de seguretat al nginx (GitHub Pages no les permet).
- **Bloquejant de llançament:** el workflow de producció encara construeix amb l'entorn `staging` (per tant surt amb `noindex`). És una línia, i es canvia el dia del tall.

---

## 5. Les hores

| Font | Període | Tasques | Hores |
|---|---|---|---|
| `docs/.taques/guia-globus-vermell/` (log sincronitzat) | 10/06 – 15/12 | 481 | 165 h 13 min |
| `.taques/elglobusvermell.org/` (log local del dia a dia) | 04/09 – 22/12 | 76 | 38 h 33 min |
| **Total sense comptar dos cops els dies que surten als dos** | **10/06 – 22/12** | **522** | **`188 h** |

**Com s'ha comptat:** cada tasca porta hora d'inici i durada al seu log diari. On els dos logs coincideixen en un dia (8 dies), s'ha comptat un sol cop; la resta se sumen. El mètode i els resums setmanals són a `docs/.taques/guia-globus-vermell/projecte-resum.md`, i el resum de les últimes tasques s'obté amb `python3 scripts/resum-tasques.py`.

**Avís honest:** són les hores **registrades**. La feina que no deixa commit (reunions, trucades, correus no arxivats) no hi consta tota; la xifra real és, per tant, una mica més alta.

---

## 6. Què queda pendent

**Bloquejat per tercers**
- **Jorge / Hetzner:** el `sudo` del servidor (pla A del correu, o mode rescat del pla B). És l'únic que impedeix el tall.
- **Mar:** les mides i la llicència dels estils de text; la llicència dels crèdits (BY-SA 4.0 vs BY-NC-SA 4.0).
- **Xavi:** la llista d'arquitectes a eliminar i la decisió sobre les quatre fitxes en esborrany.

**Decisions teves**
- Escenari del tall (A: GitHub Pages + DNS, o B: VPS Hetzner amb 301 de debò — recomanat).
- Tancar `/admin/` al públic (avui és obert) i fer privat el repositori o treure'n `.ai/`.
- Aprovar els arreglos d'accessibilitat que toquen la paleta de colors.
- Si vols l'informe en format client (HTML amb la marca), es fa amb la plantilla d'informe de manteniment.

**Feina nostra, sense bloqueig**
- Les 4 fitxes en esborrany (publicar o redirigir) i les 2 rutes antigues d'artefactes del WordPress (`/sitemap.html`, la del connector d'estadístiques).
- Descripcions de les 671 pàgines que encara fan servir la genèrica; escurçar els títols.
- Rebaixar el pes de les fotos de les fitxes i del `window.MAPA_PUNTS` que es repeteix a cada fitxa (76 MB al build).
- Enllaços interns a les fitxes d'edifici (avui no n'hi ha cap `<a href>`).
- Contrast dels colors i teclat als mapes de les fitxes.

---

## 7. Com es manté

- **Controls abans de lliurar** (`hugo --minify --environment production -d /tmp/audit-prod`):
  - `python3 scripts/audita-prellancament.py --build /tmp/audit-prod` → enllaços, canonicals, sitemap, JSON-LD.
  - `python3 scripts/mapa-redireccions.py --build /tmp/audit-prod --escriu` → mapa de redireccions i regles nginx.
- **Redimensionar imatges** (`scripts/redimensiona-imatges.py`, ja al workflow) i **portades de 560 px** (`scripts/genera-portades-mitjanes.py`).
- **Xifres** (`scripts/verifica-numeros-web.py`, cada dia).
- **Hores** (`.taques/` i `scripts/resum-tasques.py`).

---

## 8. On és tot

| Document | Què hi ha |
|---|---|
| `.ai/REDIRECCIONS.md` | rutes velles, equivalències i com es fan els 301 |
| `servidor/redireccions/redireccions.csv` i `nginx-redireccions.conf` | el mapa complet, en dades i en regles de servidor |
| `.ai/auditoria-prellancament-2026-12-22.md` | enllaços, redireccions, sitemap, JSON-LD |
| `.ai/auditoria-accessibilitat-2026-12-22.md` | WCAG 2.1 AA |
| `.ai/auditoria-seguretat-2026-12-22.md` | seguretat |
| `.ai/auditoria-seo-2026-12-22.md` | SEO |
| `.ai/PLA-MIGRACIO-SERVIDOR.md` | el tall del domini, pas a pas |
| `.ai/TALL-DOMINI.md` | kit del tall (escenari A) |
| `.ai/TASKS.md` | la llista de tasques del projecte |
| `.ai/HANDOFF-2026-12-21.md` | l'estat del dia a dia, sessió per sessió |
| `.ai/MAILS/` | tots els correus amb el client |
| `static/admin/revisio/tasques.json` | el tauler que veu el client |
| `docs/.taques/guia-globus-vermell/` | els logs d'hores |
