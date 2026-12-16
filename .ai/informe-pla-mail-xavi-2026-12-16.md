# Pla de feina — mail d'en Xavi del 15/12/2026 (18:01)

*Redactat el 16/12/2026. Pensat perquè qualsevol agent (Claude, DeepSeek…) pugui continuar la feina sense context previ. Mail original: `docs/2026-12-15-mail-xavi-prioritats-bostik.md` (repo privat).*

## 0. Context i regles que s'apliquen

- Bostik vol publicar. **Es pot publicar quan estiguin fetes les tasques prioritàries (T1–T4).** T5 depèn d'ells. La resta no bloqueja.
- **Cap canvi de disseny sense OK exprés de Joan.** Joan ha dit (16/12): *«el que digui en Xavi, al final ells decideixen»*, però cal igualment passar-ho per Joan.
- **Cap creació/esborrat de fitxes ni de parts de fitxes sense aprovació de Joan**, i s'anota a `.ai/REGISTRE-CANVIS-FITXES.md`.
- **No es fan més proves «fins a l'infinit»** (Joan, 16/12): per a tot el que és decisió d'ells (peu, fletxes) cal que **ells definissin el criteri concret** abans de fer res.
- Els fitxers de `Plànols APP/` i `Plànols APP.zip` (arrel del repo extern, 106 MB) **no es pugen a GitHub de moment**; els PDFs i imatges definitius sí que han d'entrar a `static/`.
- Després de cada push: comprovar `gh run list` (Deploy → GitHub Pages i pa11y-ci en verd) i actualitzar `static/admin/revisio/tasques.json` a cada tasca.

## 1. Resum de tasques i ordre

| # | Tasca | Tipus | Bloqueig | Qui la pot fer |
|---|---|---|---|---|
| T1 | «En paper» a dues columnes: opció A per defecte | Mecànica | Cap (Xavi ha triat A) | Qualsevol agent |
| T2 | Fletxa única als índexs laterals | Disseny | Cal criteri d'ells | Pendent |
| T3 | Peu de pàgina | Disseny | Cal criteri d'ells | Pendent |
| T4 | Portades, PDFs i retalls «en paper» | Mecànica amb taula de relació | **Confirmació d'ells de la taula (§4)** | Mecànic un cop confirmat |
| T5 | Color dels pins | Dades | Esperem la Mar | — |
| T6 | Galeria: portada de plànol com a foto de fitxa | Dades de fitxes | **OK de Joan** (toca fitxes) | Claude |
| T7 | Dades de les fitxes | — | Ho fa Xavi | — |

**Ordre proposat:** T1 → (en paral·lel: redactar mail amb la taula T4 i les preguntes T2/T3) → T6 (quan Joan doni OK) → T4 (quan confirmin) → T2/T3 (quan definissin criteri).

Tancats pel mail (no cal fer res): títol «Edifici d'habitatges» es manté; opció A triada; biografies d'arquitectes OK. **Pendents només de Joan:** redireccions d'URLs d'arquitectes sense accents.

---

## 2. T1 — «En paper» a dues columnes, opció A per defecte

**Estat actual.** La funció és opt-in: només s'activa amb `?columnes=1` (A) o `?columnes=2` (B).
- JS: `themes/guiesbcn-elglobusvermell/assets/js/mapa.js` ~línies 1531–1600, IIFE `provaDuesColumnes()`.
- CSS: `themes/guiesbcn-elglobusvermell/assets/css/main.css` ~línia 2935 («Prova ?columnes=1»), proposta B a ~2946, classes `.pub2c*`.
- Plantilla: `layouts/publicacions/term.html` (`<article class="publicacio" data-portada=…>`).

**Què cal fer.**
1. A `mapa.js`: renombrar la funció (p. ex. `duesColumnes`), eliminar la lectura de `?columnes`, aplicar-la **sempre** a `article.publicacio`, amb la variant A. Treure tot el codi de la variant B (`pub2c-b`).
2. Treure el badge «Prova: dues columnes…» (`.ample-badge`) i els seus enllaços.
3. A `main.css`: treure el comentari «Prova», eliminar les regles de la proposta B i deixar les de A com a estil base.
4. Mantenir el comportament mòbil ja arreglat (<breakpoint → una sola columna).
5. **No tocar textos** (Xavi en farà un mail a part).
6. Comprovar: `/publicacions/gatcpac/` i almenys 2 més (una amb molts temes, una amb pocs); mòbil i escriptori; pa11y-ci.
7. Actualitzar el tauler de revisió: marcar «dues columnes» com a fet i la decisió A.

**Verificació:** sense paràmetres la pàgina es veu en dues columnes; `?columnes=2` ja no canvia res; cap element amb `ample-badge`.

---

## 3. T2 i T3 — Fletxa i peu: demanar criteri, no proposar

### T2 — Fletxa als índexs laterals
Xavi proposa la mateixa fletxa a tota la web (coberta, carrusel, menús laterals): cercle blanc translúcid amb la fletxa a sobre, com als carrusels; alternativa: l'exemple de https://onepagelove.com/once-again.
- Tècnicament és viable amb el patró dels carrusels. **Falta especificar:** on exactament es mostra la fletxa en l'índex lateral, què indica (que hi ha més temes avall?), si desapareix en arribar al final, i mida/opacitat.
- Per a la coberta i el carrusel ja existeix el patró; cal localitzar-lo (`grep -n "carrusel" main.css`) i reutilitzar-lo com a component únic.

### T3 — Peu de pàgina
Estat actual (`partials/footer.html`, 49 línies), tres franges: (1) logo El Globus Vermell · llicència CC (SVG BY-SA 4.0) · «Crèdits del projecte» · `info@elglobusvermell.org`; (2) «© any · Fotografies CC BY-NC 4.0…» + Avís legal · Privacitat · Cookies · Accessibilitat; (3) «Powered by LinuxBCN.com — Consultancy | Development | Hosting | Design».

**Incoherència detectada:** la icona diu **CC BY-SA 4.0** i el text diu **CC BY-NC 4.0**. Cal que ells diguin quina és la correcta.

**Preguntes concretes per a ells** (per al mail; que responguin amb el que volen, no amb proves):
1. Quins elements han de sortir al peu, i en quin ordre? (logo, llicència, crèdits, contacte, enllaços legals, «Powered by»…). Cal **treure'n** algun? Cal **afegir-n'hi**? (xarxes socials, newsletter, adreça de la Nau Bòstik, patrocinadors…).
2. Agrupació: una sola franja, o columnes amb títol? Si són columnes, quins títols i què va a cadascuna?
3. La llicència: CC BY-SA o CC BY-NC? Una sola menció o dues (obra / fotografies)?
4. «Powered by LinuxBCN» i els serveis: es mantenen, es redueixen o es treuen?
5. Fons i color del peu: com ara, o el de la cooperativa de referència? (cal que ens enviïn la imatge `imatge.png`.)
6. Quin és l'ordre al mòbil?

Sense aquestes respostes **no es fa cap proposta**.

---

## 4. T4 — Portades, PDFs i retalls «en paper»

### 4.1 Com està muntat ara
- **PDFs:** `static/pdf/<slug>_<idioma>.pdf` (la plantilla `term.html` busca també `-`, `_web`, `-web`). Idiomes: `cat`, `esp`, `eng`, `fra` (només GATCPAC, Interiors d'illa, Poblenou).
- **Portades per idioma:** `static/img/publicacions/<slug>-<idioma>.jpg` (≈1237×1752). Mostrades a la secció «Descarregar el plànol-guia».
- **Portada base:** `static/img/publicacions/<slug>.jpg` (≈212×300, baixa resolució) i `<slug>-560.jpg` (560×793, generada per `scripts/genera-portades-mitjanes.py`) → carrusel de portades (`partials/carrusel-plans.html`, `shortcodes/portada-guia.html`).
- **`foto:` de cada `content/ca/publicacions/<slug>/_index.md`** apunta a `/img/publicacions/<slug>.jpg`. Avui la columna esquerra de «en paper» fa servir **aquesta portada sencera** (`data-portada`).
- Les fotos del carrusel «en paper» (`static/img/publicacions/paper/*`, front matter `fotos_paper`) són **un altre concepte**: no s'han de tocar.

### 4.2 Nou: «retall en paper»
Imatge `*_en-paper.jpg` (1181×1509): és la portada **sense logo**, per a la columna esquerra de T1.
- Destí proposat: `static/img/publicacions/portada-paper/<slug>.jpg` (carpeta nova, per no barrejar-la amb `paper/`).
- Nou paràmetre al front matter de cada publicació: `portada_paper: /img/publicacions/portada-paper/<slug>.jpg`.
- `term.html`: `data-portada` ha d'usar `portada_paper` si existeix, i sinó caure a `foto` (així Interiors d'illa i Poblenou, sense retall, continuen funcionant).

### 4.3 Taula de relació nou ↔ vell

**Llegenda:** ✅ relació clara · ⚠️ dubte, cal que ho confirmin.

| Plànol (slug web) | Carpeta nova | PDFs nous → destí | Portades per idioma (640x946) | Retall «en paper» | Estat |
|---|---|---|---|---|---|
| `09-25` (Arq 2010-2025) | `Arq 2010-2025` | `Arq_BCN_2010_2025_{CAT,ESP,ENG}_web.pdf` → `09-25_{cat,esp,eng}.pdf` | `10-25_{cat,esp,eng}-640x946.jpg` | `10-25_en-paper.jpg` | ⚠️ El nom nou és **2010**-2025 i el web **09**-25 (títol/edició?). Confirmar que és el mateix plànol |
| `76-08` (Arq 1975-2008) | `Arq 1975-2008` | `Arq_BCN_1975-2008_{CAT,ESP,ENG}_web.pdf` → `76-08_{cat,esp,eng}.pdf` | `75-08_{cat,esp,eng}-640x946.jpg` | `75-08_en-paper.jpg` | ⚠️ Nou diu **1975**-2008, web **76**-08. Confirmar |
| `50-75` (Arq 1950-1975) | `Arq 1950-1975` | Només `Arq_BCN_1950-1975_ENG_2e_web.pdf` → `50-75_eng.pdf` | Només `75_eng-640x946.jpg` | `50-75_en-paper.jpg` | ⚠️ **Falten CAT i ESP** (es mantenen els actuals?). ⚠️ `75_eng-640x946.jpg` fa **1740×1177 (apaïsada)** i el nom no diu 50-75: sembla una portada d'un altre plànol o girada. ⚠️ El PDF és «2e» (2a edició) |
| `biblioteques` | `Biblioteques BCN` | `biblios bcn_{CAT,ESP,ENG}_web.pdf` → `biblioteques_{cat,esp,eng}.pdf` | `biblioteques_{cat,esp,eng}-640x946.jpg` | `biblioteques_en-paper.jpg` | ✅ |
| `gatcpac` | `GATCPAC+Sert` | `GATCPAC+Sert_2026_{CAT,ESP,ENG}_2e_web.pdf` → `gatcpac_{cat,esp,eng}.pdf` | `gatpac_{cat,esp,eng}-640x946.jpg` (typo «gatpac» al nom) | `gatpac_en-paper.jpg` | ✅ (el PDF francès actual `gatcpac_fra.pdf` es manté: no hi ha versió nova) |
| `masies` | `Masies BCN` | `masies bcn_{CAT,ESP,ENG}_web.pdf` → `masies_{cat,esp,eng}.pdf` | `masies_{cat,esp,eng}-640x946.jpg` | `masies_en-paper.jpg` | ✅ |
| `new-babylon` | `New_Babylon BCN` | `New_Babylon_BCN_{CAT,ESP,ENG}_web.pdf` → `new-babylon_{cat,esp,eng}.pdf` | `new-babylon_{cat,esp,eng}-640x946.jpg` | `new-babylon_en-paper.jpg` | ✅ |
| `marina` | `La Marina` | **Cap** (avui només `marina_cat.pdf`) | `La-Marina-640x946.jpg` (única, **sense idioma**) → substitueix `marina.jpg` i genera `marina-560.jpg` | `la-marina_en-paper.jpg` | ✅ la portada (Xavi: la nova està centrada). ⚠️ Cal dir-los que no hi ha PDF nou |
| `barceloneta` | `Barceloneta` | **Cap** | **Cap** | `barceloneta_en-paper.jpg` | ⚠️ Només retall. PDF i portada es mantenen? |
| `mercats` | `Mercats` | **Cap** | **Cap** | `mercats_en-paper.jpg` | ⚠️ Idem |
| `tapies` | `Tàpies` | **Cap** | **Cap** | `tapies_en-paper.jpg` | ⚠️ Idem |
| `interiors-illa` | — | — | — | **Cap** (Xavi: no creat) | ✅ Cau a `foto` |
| `poblenou` | — | — | — | **Cap** (Xavi: no creat) | ✅ Cau a `foto` |

**Notes tècniques**
- Les «640x946» reals fan **1177×1740** (excepte la d'Arq 1950-1975): és el mateix format de les actuals `-<idioma>.jpg` (1237×1752). Cal regenerar `<slug>-560.jpg` i `<slug>.jpg` amb `scripts/genera-portades-mitjanes.py` perquè el carrusel no es quedi amb la portada antiga.
- Noms amb espais i `+` (`biblios bcn_CAT_web.pdf`, `GATCPAC+Sert_…`): **renombrar sempre** a l'estil `<slug>_<idioma>.pdf`.
- Pes: cada PDF pesa 1–6 MB; en tot són ~30 fitxers nous a git. Acceptable, però avisar Joan.
- Abans de substituir, fer còpia dels actuals fora de git (`entrega-client/` ja és fora de git) per poder tornar enrere.

### 4.4 Preguntes a Xavi (a incloure al mail)
1. Confirmeu la taula de relació (noms nous ↔ plànols web), sobretot 2010-2025 ↔ 09-25 i 1975-2008 ↔ 76-08.
2. Arq 1950-1975: la portada `75_eng-640x946.jpg` és apaïsada i es diu «75_eng». És correcta? Hi ha PDFs i portades CAT/ESP, o es mantenen els antics?
3. Barceloneta, La Marina, Mercats i Tàpies: no hi ha PDF nou. Es mantenen els actuals? Barceloneta, Mercats i Tàpies: es mantenen les portades actuals?
4. La Marina: les portades noves per idioma no existeixen; una única portada serveix per a tots els idiomes?

### 4.5 Execució (un cop confirmada la taula) — mecànica, delegable
1. Còpia de seguretat dels `static/pdf/*` i `static/img/publicacions/*` actuals a `entrega-client/` (fora de git).
2. Script `scripts/aplica-plans-nous.py` (nou) amb la taula en un dict: copia/renombra PDFs i portades, copia retalls a `portada-paper/`, i **no sobreescriu res que no estigui a la taula**. Mode `--dry-run` primer.
3. Executar `scripts/genera-portades-mitjanes.py`.
4. Afegir `portada_paper` als `_index.md` afectats.
5. `term.html`: usar `portada_paper` abans de `foto`.
6. Build staging, mirar cada publicació (carrusel, secció de descàrregues amb les 3 llengües, columna esquerra), pa11y-ci.

---

## 5. T6 — Galeria: portades de plànol usades com a foto de fitxa

**Diagnòstic (16/12).** `static/admin/galeria/dades.json` té 658 elements; no hi ha fotos trencades. Però **4 fitxes de biblioteques tenen com a `foto` un fitxer que és byte a byte `static/img/publicacions/biblioteques-cat.jpg`** (la portada del plànol), no una foto de l'edifici:
- `biblioteca-de-catalunya`
- `biblioteca-el-carmel-juan-marse`
- `biblioteca-el-clot-josep-benet`
- `biblioteca-francesc-candel`

(Ho vaig detectar comparant MD5 de cada foto amb les portades; poden haver-n'hi més amb una portada reescalada, cal una segona passada amb comparació per mida/aparença.) A més, 19 fitxes de biblioteques no tenen foto en absolut (és normal: no n'hi ha).

**Proposta (requereix OK exprés de Joan, i anotar-ho al registre):**
- No esborrar res. Mantenir el fitxer però **marcar-ho com a «sense foto real»** a l'eina de galeria (no al contingut de la fitxa), o, si Joan ho aprova, buidar el camp `foto` d'aquestes fitxes perquè surtin com a «sense foto».
- Alternativa: Xavi/equip envia la foto real de cadascuna.
- Afegir a `scripts/genera-galeria-dades.py` una detecció: si la foto és idèntica (hash) a una portada de `static/img/publicacions/`, etiquetar `foto_portada_plànol` i mostrar-ho amb una insígnia diferent a la galeria (igual que ja es fa amb `foto_trencada`).

Això últim **no toca fitxes** i es pot fer ja; el que toca fitxes espera el vistiplau de Joan.

---

## 6. Qüestions per a Joan (decisions pendents)
1. T6: vols que busqui totes les fitxes amb portada com a foto (inclosa reescalada) i que prepari el llistat per al registre abans de tocar res?
2. T4: envies tu el mail amb la taula §4.3/§4.4 i les preguntes de peu i fletxa §3? (Jo deixo l'esborrany a `docs/`.)
3. Redireccions d'URLs d'arquitectes sense accents: OK o no?

## 7. Protocol per a qui continuï (Claude, DeepSeek…)
1. Llegir aquest fitxer i `CLAUDE.md`.
2. Fer **una tasca per sessió**, en l'ordre de §1, sense saltar-se els bloquejos.
3. Cada tasca: canvi → build local (`hugo --minify --environment staging`) → commit `<type>: …` → push → `gh run list` en verd → actualitzar `static/admin/revisio/tasques.json` → anotar a `FULL-DE-RUTA.md` (a `docs/`, repo privat) → preguntar a Joan si s'ha vist bé.
4. En cas de dubte sobre disseny o fitxes: **preguntar, no fer**.
