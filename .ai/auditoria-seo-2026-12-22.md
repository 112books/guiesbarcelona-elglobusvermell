# Auditoria SEO final — guiesbarcelona.elglobusvermell.org

**Data:** 22 de desembre de 2026
**Objecte:** auditoria SEO del web Hugo abans del llançament al domini final.
**Mètode:** build de producció en local, sense tocar el repo:

```bash
hugo --minify --environment production -d /tmp/audit-seo-prod   # 1364 pàgines, 901 aliases, 1920 fitxers HTML
hugo --minify --environment staging    -d /tmp/audit-seo-staging
```

Totes les xifres surten d'analitzar els dos builds amb scripts de Python (parseig d'HTML i de `sitemap.xml`), no de suposicions. Els scripts són a `/tmp/seo-audit/` i no s'han versionat.

> **Nota de context:** el build de producció es va fer a les **20:34** del 22/12/2026. A les **20:58-20:59**, mentre s'escrivia aquest informe, una altra tasca ha modificat 9 fitxers de `content/ca/` (`git status`: `bloc-dels-pescadors`, `graner`, `la-bascula`, `la-chalmeta`, `gatcpac`, `prince-smith--son`, `sv60-cordón--liñán-arquitectos`, `albert-viaplana-i-veà`, `a&eb`) que corresponen als enllaços trencats **I6** i a part dels àlies **M5**. Els punts I6 i M5 descriuen el build de les 20:34 i caldria reconfirmar-los amb un build nou. No he tocat cap d'aquests fitxers.

---

## Resum en 5 línies

1. **976 de 1007 pàgines** (97%) comparteixen exactament la mateixa meta description de 39 caràcters (`Guies de Barcelona d'El Globus Vermell.`) per un bug d'ordre a `head.html:15-16`; només **31** pàgines en tenen una de pròpia.
2. **Canonicals, `og:url` i `sitemap` són correctes**: 1007/1007 canonicals i 1007/1007 `og:url` apunten a `https://guiesbarcelona.elglobusvermell.org/`, i el `sitemap.xml` té **1011 URLs, totes existents** al build.
3. **Staging és net**: 1017 de 1018 pàgines porten `noindex, nofollow, noai…` + `robots.txt` amb `Disallow: /` (l'única excepció és un fitxer estàtic de `/admin/`).
4. **Pes**: la fitxa típica baixa **~1,5 MB** (mediana de la foto principal **352 KB**, màxim **4,2 MB**; 83% de les fotos > 200 KB) i **656 pàgines HTML superen els 100 KB** perquè duen 116,7 KB de `window.MAPA_PUNTS` incrustats.
5. **Enllaçat intern**: les **654 fitxes d'edifici tenen zero enllaços interns `<a href>`** que hi portin (cap fitxer HTML del build conté `href=/elements/`); només s'hi arriba pel `sitemap.xml` i pel JS del mapa.

---

## Taula per àrea

| Àrea | Resultat | Comprovació |
|---|---|---|
| **Títols** | 1007/1007 amb títol; llargada mediana **63** caràcters; **671 > 60** i **212 > 70**; **10 grups duplicats (50 pàgines)**, el pitjor: 32 pàgines titulades literalment «Edifici d'habitatges — …» | `len(<title>)` + `Counter` sobre els 1007 fitxers |
| **Descripcions** | **976/1007 amb la mateixa** cadena de 39 caràcters; 31 de pròpies; 0 > 160 caràcters; 11 pàgines sense cap description (les de `/admin/`, correcte) | `Counter` de `meta[name=description]` |
| **Canonicals** | 1007/1007 presents, 0 relatius, **0 fora del domini final**, 1 per pàgina | `link[rel=canonical]` a tot el build |
| **`og:url` / OG** | 1007/1007 `og:url` al domini final; 1007/1007 `og:image` (0 trencats, 648 amb `og-default.jpg` 1200×630 58 KB); `og:type` = `article` a 1006 pàgines | parseig de `meta[property^=og:]` |
| **Staging noindex** | 1017/1018 HTML amb `meta robots` noindex; 902 pàgines alias també amb `noindex` | grep al build de staging |
| **Estructura (H1/H2)** | **1006/1007 pàgines amb exactament 1 `<h1>`**; 0 salts de nivell de heading a tot el lloc; `/mapa/` **no té cap `h1` ni cap `h2`** | recorregut de l'arbre de headings |
| **Imatges** | 5497 `<img>`: **0 sense atribut `alt`**; 3021 amb `alt=""` (logos decoratius); 4139 sense `width/height`; 3022 sense `loading`; **cap `srcset`/`<picture>`** | recompte d'atributs |
| **Enllaços interns** | 15317 `<a>` interns; **8 trencats**; **654 pàgines òrfenes** (654 de 654 fitxes d'edifici) | graf de enllaços normalitzat (unquote) |
| **JSON-LD** | 1629 blocs, **0 JSON invàlid** (`json.loads`); tipus: `LandmarksOrHistoricalBuildings` 654, `WebPage` (speakable) 654, `Person` 257, `Organization` 63, `WebSite` 1; **cap `BreadcrumbList` ni `Article`**; 32 pàgines sense cap JSON-LD | `json.loads` de cada bloc + `Counter(@type)` |
| **sitemap.xml** | 1011 `<url>` (1006 únics), **1011/1011 existeixen** al build, **5 entrades duplicades**, 6 sense `lastmod`, 28 dates `lastmod` diferents (2026-07-16 → 2026-12-22) | `xml.etree` + `os.path.exists` per URL |
| **robots.txt (prod)** | `Allow: /`, `Disallow: /admin/`, 13 bots d'IA permesos, `Sitemap: https://guiesbarcelona.elglobusvermell.org/sitemap.xml` | lectura del fitxer generat |
| **llms.txt** | 2572 bytes, 22 enllaços, **0 trencats** | comprovació d'existència de cada destí |
| **404.html** | Existeix (59,7 KB), amb `<h1>` «Coordenades incorrectes» i cercador d'elements; **sense `meta robots noindex`** i amb `<title>` en anglès («404 Page not found — …») | lectura del fitxer |
| **Redireccions (alias)** | 902 pàgines alias (900 de Hugo + 2 estàtiques a `/admin/`): `<meta http-equiv="refresh" content="0; url=…">` + `<link rel=canonical>` + `<meta name=robots content=noindex>`, servides amb **HTTP 200** | inspecció de les 902 pàgines |
| **Internacionalització** | `content/en` i `content/es` **no existeixen** (0 fitxers `.md`); `i18n/es.yaml` té 1 línia; `hreflang` ja s'emet per idioma (només `ca` + `x-default`) | `ls content/`, `grep hreflang` |
| **Rendiment** | Portada 1,13 MB / 26 peticions; fitxa típica 1,4–1,6 MB / 14 peticions; pitjor fitxa **8,6 MB**; Hugo processa **0 imatges** («Processed images │ 0») | suma de mides reals dels actius del build |

---

## Punts per gravetat

### 🔴 Crític

#### C1. 976 de 1007 pàgines comparteixen la mateixa meta description (bug de plantilla)

**Evidència**

`themes/guiesbcn-elglobusvermell/layouts/partials/head.html:15-17`:

```go-html-template
{{ $metaDesc := .Description | default site.Params.description }}
{{ if and (not $metaDesc) .Params.descripcio }}{{ $metaDesc = .Params.descripcio | truncate 155 "…" }}{{ end }}
{{ with $metaDesc }}<meta name="description" content="{{ . }}">{{ end }}
```

`site.Params.description` val `Guies de Barcelona d'El Globus Vermell.` (39 caràcters, `config/_default/hugo.toml:34`), de manera que `$metaDesc` **mai no és buit** i la branca que faria servir `.Params.descripcio` **no s'executa mai**.

Recompte sobre el build de producció:

```
descripcions duplicades: 1 grups, 976 pàgines
  x976  "Guies de Barcelona d'El Globus Vermell."
pàgines amb description pròpia (no fallback): 31
fitxes amb .Params.descripcio (visible al JSON-LD): 293 de 654
```

És a dir: **293 fitxes tenen una descripció redactada que no arriba mai a la SERP**. Les 31 descripcions pròpies fan entre 50 i 154 caràcters (mediana 103), dins del rang recomanat.

**Què cal fer:** invertir la prioritat, per exemple:

```go-html-template
{{ $metaDesc := .Description | default .Params.descripcio }}
{{ if not $metaDesc }}{{ $metaDesc = site.Params.description }}{{ end }}
{{ with $metaDesc }}<meta name="description" content="{{ . | truncate 155 "…" }}">{{ end }}
```

Després, completar `.Params.descripcio` de les 361 fitxes que no en tenen (361 de 654).

#### C2. Les imatges de les fitxes són enormes i no es processen

**Evidència** (`Processed images │ 0` al build; `grep -n srcset` a `layouts/` no retorna res)

- Foto principal (LCP, la que va amb `<link rel=preload as=image>`) de les 346 fitxes que en tenen: **total 141 MB**, mitjana **399 KB**, mediana **352 KB**, màxim **4,2 MB**.
- **83% (287) > 200 KB**, **25% (88) > 500 KB**, **5 > 1 MB**, **3 > 2 MB**.
- Pitjors: `biblioteca-francesca-bonnemaison` → `002 IMG_20251105_101813.jpg` (4 227 KB); `biblioteca-sant-gervasi-joan-maragall` → `19 IMG_20251011_180738 h.jpg` (3 579 KB); `biblioteca-jaume-fuster` → `22 IMG_20251011_184727.jpg` (2 491 KB).
- La fitxa `/elements/biblioteca-jaume-fuster/` baixa **8 237 KB d'imatges** (5 839 815 B + 2 550 588 B) i les dues amb `preload`/`fetchpriority=high`.
- **4 imatges tenen espais al nom de fitxer** (`22 IMG_20251011_184506.jpg`, `002 IMG_20251105_101813.jpg`, `19 IMG_20251011_180738 h.jpg`, `22 IMG_20251011_184727.jpg`), que surten URL-encodejades com `22%20IMG_…`.
- Les imatges es declaren amb dimensions reals (`width=3060 height=2448`) però el CSS les mostra molt més petites, i no hi ha `srcset`.

**Què cal fer:** passar les fotos per `hugo images` (escalat a 1600/960/560 px + WebP) i emetre `srcset`; renombrar els 4 fitxers amb espais; deixar de pre-carregar la foto gran quan no és la LCP de la pàgina.

#### C3. Les 654 fitxes d'edifici no tenen cap enllaç intern que hi porti

**Evidència**

```bash
grep -rl 'href="/elements/\|href=/elements/' --include=*.html /tmp/audit-seo-prod | wc -l
# → 0
```

- `/elements/index.html` és un **àlies** cap a `/mapa/` (meta refresh), no una llista.
- El mapa (`/mapa/index.html`, 216,8 KB) conté les 653 URLs d'elements **dins d'un `<script>` inline** (`window.MAPA_PUNTS`), no com a `<a href>`.
- Resultat del graf intern: **654 pàgines òrfenes** (654 de 654 fitxes d'edifici), de 1007 pàgines del lloc.
- La portada també incrusta `window.MAPA_PUNTS` (653 URLs), però també en JS.

**Què cal fer:** retornar una pàgina índex real a `/elements/` (llista alfabètica o per barri/any, enllaços `<a href>` reals), i enllaçar des de les fitxes relacionades. És la palanca més gran de rastreig del web: **65% de les pàgines** només les pot descobrir Google pel `sitemap.xml` o renderitzant JS.

#### C4. 656 pàgines HTML superen els 100 KB per duplicar el mateix JSON de mapa

**Evidència**

```
/elements/biblioteca-jaume-fuster/index.html  total 133 680 B
  blocs <script> inline: 13, 120 676 caràcters
  script més gran: 116 752 caràcters  →  window.MAPA_PUNTS=[{lat:…}]  (653 punts)
/index.html       133 134 B  (116 655 B de MAPA_PUNTS)
/mapa/index.html  216 818 B  (207 952 B de MAPA_PUNTS)
find /tmp/audit-seo-prod -name "*.html" -size +100k | wc -l   # → 656
```

Són **~76 MB de dades de mapa duplicades** dins l'HTML (no es cachegen com un fitxer a part i bloquegen el parser). La resta de l'HTML d'una fitxa són només 13 KB.

**Què cal fer:** servir `MAPA_PUNTS` com un `/data/punts.min.json` estàtic (o dos fitxers: complet al mapa, reduït —nom+coords— a les fitxes) carregat amb `fetch` en `defer`. Reduiria l'HTML de 133 KB a ~17 KB.

### 🟠 Important

#### I1. Títols massa llargs i 32 fitxes amb títol idèntic

**Evidència**

- 1006 de 1007 títols acaben amb el sufix ` — Guies de Barcelona de El Globus Vermell` (**42 caràcters**). La part pròpia té una mediana de **21** caràcters.
- Amb el sufix: mediana **63** caràcters, **671 > 60**, **212 > 70**, màxim **126**.
- Amb un sufix de 20 caràcters (` — Guies de Barcelona`), **942 de 1006** quedarien per sota de 60.
- Duplicats (10 grups, 50 pàgines): 32 pàgines amb `Edifici d'habitatges — …` (p. ex. `/elements/edifici-dhabitatges-bach-7/`, `/elements/edifici-dhabitatges-carrer-bach-2/`, `/elements/edifici-dhabitatges-carrer-balmes/`), 2 × `Conjunt residencial`, 2 × `Edifici d'oficines`, i les 6 parelles d'arquitectes duplicats (I2).

**Què cal fer:** escurçar el sufix a ` — Guies de Barcelona` (o `| El Globus Vermell`); desambiguar els 32 títols «Edifici d'habitatges» amb el carrer (`.Params.adreca` ja existeix).

#### I2. 6 parelles de fitxes d'arquitecte duplicades (amb accent i sense)

**Evidència** (títols duplicats × 2 + normalització de slugs)

```
correa-mila-arquitectes      / correa-milà-arquitectes
enric-soria-i-badia          / enric-sòria-i-badia
josep-fontsere-i-mestre      / josep-fontserè-i-mestre
marcellia-coquillat-i-llofriu / marcellià-coquillat-i-llofriu
pere-falques-i-urpi          / pere-falqués-i-urpí
rafael-de-caceres-zurita     / rafael-de-cáceres-zurita
```

Són **12 pàgines indexables** (320 termes d'arquitecte en total: 257 `Person` + 63 `Organization`), totes dues al `sitemap.xml`, amb el mateix `<title>` i el mateix contingut. El problema és la diferència entre el terme de taxonomia (sense accent, tal com surt a `arquitectes:` de les fitxes) i el directori de contingut amb accent.

**Què cal fer:** deixar una sola URL per terme (la del directori de contingut) i convertir l'altra en àlies; normalitzar els noms a les fitxes d'edifici.

#### I3. 5 URLs duplicades dins del `sitemap.xml`

**Evidència**

```
total locs: 1011 | únics exactes: 1006
x2 https://guiesbarcelona.elglobusvermell.org/arquitectes/arriola--fiol-arquitectes/
x2 …/arquitectes/clotet-paricio--associats/
x2 …/arquitectes/oab-office-of-architecture-in-barcelona/
x2 …/arquitectes/prince-smith--son/
x2 …/arquitectes/sv60-cord%C3%B3n--li%C3%B1%C3%A1n-arquitectos/
```

Causa: el terme de taxonomia (`Arriola & Fiol Arquitectes`) es slugifica amb `--`, que coincideix amb el nom del directori de contingut `content/ca/arquitectes/arriola--fiol-arquitectes/_index.md`; Hugo emet **dues pàgines amb el mateix permalink** i el sitemap les llista dues vegades. L'especificació del sitemap exigeix URLs úniques i Search Console ho marca com a error.

**Què cal fer:** fer que el directori de contingut i el terme no col·lideixin (renombrar el directori o corregir el terme amb `Arriola + Fiol`).

#### I4. Les redireccions són meta refresh (HTTP 200), no 301

**Evidència:** 902 fitxers HTML contenen exactament

```html
<meta name="robots" content="noindex">
<link rel="canonical" href="https://guiesbarcelona.elglobusvermell.org/elements/…/">
<meta http-equiv="refresh" content="0; url=https://guiesbarcelona.elglobusvermell.org/elements/…/">
```

(`themes/guiesbcn-elglobusvermell/layouts/alias.html`). Format de tots 902: `0; url=…`. Destins: 900 al domini final, 2 relatius (`/admin/cms-admin/`, `/admin/guia-admin/` — estàtics). Cap àlies apunta a si mateix; tots els destins existeixen (`evaluate` sobre 900 fitxers).

**Com es resol avui una URL antiga del WordPress:** HTTP **200** amb meta refresh a 0 s + canonical + noindex.
**Què hauria de ser:** HTTP **301** (permanent) amb `Location`. Google tracta el meta refresh com una redirecció (ho diu explícitament a la documentació de *redirects*), però: el senyal de permanència és més feble, triga més a consolidar el canvi d'URL, i els enllaços externs antics passen per una pàgina intermèdia.

**Risc de SEO:** mitjà. Cal tenir-ho present perquè **GitHub Pages no permet capçaleres ni redireccions de servidor** (no hi ha `_redirects` ni `.htaccess`, comprovat: `find . -name _redirects -o -name .htaccess` només retorna `oauth/.htaccess`). Si s'acaba triant l'**escenari B** (VPS Hetzner, `.ai/PLA-MIGRACIO-SERVIDOR.md § 4`), els ~900 àlies es poden convertir en 301 reals amb un bloc `rewrite`/`return 301` generat des de les mateixes dades del front matter. Amb l'escenari A (GitHub Pages), el meta refresh és el màxim que es pot fer i és acceptable, però convé no perdre-ho de vista.

#### I5. `/mapa/` (la destinació de la portada en mòbil) no té cap `h1` ni cap `h2`

**Evidència:** recompte de headings de `/mapa/index.html` = `h1: []`, `h2: []`. `head.html:4-12` fa `location.replace('/mapa/')` en pantalles ≤ 48 rem, de manera que **Googlebot Smartphone indexa la portada com el contingut del mapa**: una pàgina de 216,8 KB sense cap heading i amb tot el contingut en JS.

**Què cal fer:** posar un `<h1>` real (i un text introductori) a `/mapa/`, i revisar si el redireccionament per JS de la portada en mòbil és el que es vol (ja estava marcat com a debat obert a `.ai/informe-seo-geo-aeo-2026-09-01.md:204-207`).

#### I6. 8 enllaços interns trencats

| URL | On | Causa |
|---|---|---|
| `/www.blocdelspescadors.cc` | `/elements/bloc-dels-pescadors/` | falta `https://` |
| `/www.granerbcn.cat` | `/elements/graner/` | falta `https://` |
| `/www.labascula.cat` | `/elements/la-bascula/` | falta `https://` |
| `/www.lachalmeta.coop` | `/elements/la-chalmeta/` | falta `https://` |
| `/arquitectes/prince-smith-son/` | `/elements/ca-laranyo/` | el slug real és `prince-smith--son` |
| `/arquitectes/sv60-cordón-liñán-arquitectos/` | `/elements/conjunt-dhabitatges-illa-glories/` | el slug real és `sv60-cordón--liñán-arquitectos` |
| `/arquitectes/luis-lacasa/` | `/publicacions/gatcpac/` | el slug real és `luis-lacasa-navarro` |
| `/arquitectes/ricard-de-churruca/` | `/publicacions/gatcpac/` | el slug real és `ricard-de-churruca-dotres` |

### 🟡 Menor

#### M1. Dades estructurades: què hi ha i què milloraria

**Estat (1629 blocs, 0 invàlids segons `json.loads`):**

| `@type` | Blocs | On |
|---|---|---|
| `LandmarksOrHistoricalBuildings` | 654 | fitxes d'edifici |
| `WebPage` (speakable) | 654 | fitxes d'edifici |
| `Person` | 257 | termes d'arquitecte |
| `Organization` | 63 | estudis d'arquitectura |
| `WebSite` | 1 | portada |

**Què milloraria:**

1. **No hi ha cap `BreadcrumbList`** (ni `Article`), tot i que `CLAUDE.md` els dona per fets. 32 pàgines no tenen cap JSON-LD: `/404.html`, `/accessibilitat/`, `/arquitectes/`, `/contacte/`, `/credits/`, `/en-paper/`, `/llicencia/`, `/mapa/`, `/presentacio/`, tot `/legal/` (4), `/publicacions/` (14) i `/temes/` (5). Les 13 publicacions (contingut editorial llarg, el millor per a `Article`/`CreativeWork`) són les que més guanyarien.
2. El bloc `WebPage` de speakable (`schema.html:53-65`) només porta `url` i `speakable`: no té `name`, `description`, `isPartOf`, `breadcrumb` ni `dateModified`. Les 654 fitxes haurien de ser un sol `@graph` amb `@id` enllaçats (`WebPage` → `mainEntity` → `LandmarksOrHistoricalBuildings`), no dos `<script>` independents.
3. Fitxes incompletes: **361 de 654 sense `description`**, **308 sense `image`**, 18 sense `address`, 1 sense `geo`.
4. `dateCreated` (433 blocs) no sempre és una data vàlida: **22 són números JSON pelats** (p. ex. `"dateCreated": 2013`, haurien de ser cadena) i **62 són text no ISO**: `s. XVIII` (19), `s. XVII` (12), `s. XVI` (9), `s. XIX` (7), `s. XV` (5), `s. XVI-XVII`, `2014 (1a fase)`. A més, és un any de construcció, no una data de creació de l'objecte: valdria més `"dateCreated": "1800/1899"` o `temporalCoverage` per als segles, i deixar `dateCreated` només per als anys de 4 xifres.
5. `schema.html:10` té `"inLanguage": "ca"` **escrit a mà** (i el `name`/`description` del `WebSite` també). En activar EN/ES cal fer-ho dinàmic.
6. `og:type` val `article` a **1006 de 1007** pàgines (només la portada és `website`): les llistes, `/mapa/`, `/legal/` també surten com a article. Hauria de ser `website` a pàgines d'índex i `article`/ específic a les fitxes.
7. Cap fitxa porta `article:modified_time` ni data visible de modificació (ni `dateModified` al JSON-LD).

#### M2. `404.html` sense `noindex` i amb títol en anglès

`<title>404 Page not found — Guies de Barcelona de El Globus Vermell</title>` (`.Title` per defecte de Hugo). No hi ha `<meta name="robots" content="noindex">`. El servidor retorna 404 de debò, així que el risc és baix, però el títol en anglès en un web en català sí que es veu. La pàgina sí que té `<h1>` i cercador (654 elements a l'índex).

#### M3. 6 URLs del `sitemap.xml` sense `lastmod`

`/arquitectes/francesc-perales-mascaró/`, `/josep-anglès-pascual/`, `/josep-gonzàlez-modrego/`, `/mariano-romaní-rius/`, `/pere-lópez-i-íñigo/`, `/sv60-cordón--liñán-arquitectos/`. La resta (1005) en tenen, amb 28 dates diferents entre 2026-07-16 i 2026-12-22.

#### M4. `robots.txt`: el `Disallow: /admin/` només s'aplica a `User-agent: *`

Els 13 blocs de bots d'IA (`GPTBot`, `ClaudeBot`, `PerplexityBot`…) tenen el seu propi `Allow: /` i **no** hereten el `Disallow: /admin/`. A la pràctica no és un problema (les pàgines de `/admin/` porten `noindex` i no són al sitemap), però la intenció del fitxer és una altra. Afegir `Disallow: /admin/` a cada bloc, o agrupar els bots amb `User-agent: *` i una sola llista.

#### M5. 7 àlies declarats al front matter que no generen cap fitxer

```
/avantguarda-1928-1938/reforma-dun-atic/ …  (5: les fitxes són draft: true i no es construeixen)
/arquitectes/albert-viaplana/   (el directori és albert-viaplana-i-veà)
/arquitectes/aeb/  i  /arquitectes/a&eb/   (el directori és a&eb)
```

Els 2 de `/arquitectes/` sí que són URLs antigues reals: si algú hi arriba, 404. (Els 5 de `/avantguarda-1928-1938/` són de fitxes en esborrany; el directori `/avantguarda-1928-1938/` sí que existeix al build.)

#### M6. Imatges: 4139 sense `width`/`height` i 3022 sense `loading`

Els logos decoratius i les portades de publicacions en tenen; les imatges de les fitxes porten `width/height` reals (bo per al CLS) però la majoria no tenen `loading="lazy"`. Cap `<img>` no té `alt` buit per error: els 3021 `alt=""` són logos i decoratius, correcte.

#### M7. Canonicals amb accents: 118 diferències només d'escapament

El `canonical` de 118 pàgines d'arquitecte surt com `…/arquitectes/albert-de-pineda-%C3%A1lvarez/` mentre el fitxer és `…/arquitectes/albert-de-pineda-álvarez/index.html`. És la **mateixa URL** (l'escapament percentual és correcte i equivalent). No és cap problema: la comprovació "canonical = URL pròpia" dona 118 falsos positius per aquest motiu i 0 discrepàncies reals.

### ✅ Cap problema

| Punt | Evidència |
|---|---|
| Canonicals al domini final | 1007/1007 comencen per `https://guiesbarcelona.elglobusvermell.org/`; 0 relatius; 0 amb >1 canonical |
| `og:url` al domini final | 1007/1007; hosts detectats: només `guiesbarcelona.elglobusvermell.org` |
| `og:image` | 1007/1007 presents, **0 trencats**; `og-default.jpg` = 1200×630, 58 KB |
| Staging noindex | 1017/1018 pàgines amb `meta robots` noindex (l'excepció: `/admin/cms/index.html`, fitxer estàtic); `robots.txt` de staging = `Disallow: /` per a tots els agents; staging **no** emet `og:url` ni `og:image` (condició `if ne site.Params.env "staging"`, `head.html:23`) |
| JSON-LD vàlid | 1629/1629 blocs passen `json.loads`; 0 sense `@context`; 0 errors d'escapament |
| H1 | 1006/1007 pàgines amb 1 sol `h1`; 0 pàgines amb més d'un `h1`; **0 salts de nivell** de heading a tot el lloc |
| Alt de les imatges | 0 de 5497 `<img>` sense atribut `alt` |
| `sitemap.xml` | 1011 URLs, **1011/1011 existeixen** al build; 0 URLs del sitemap que no siguin pàgina; només en queden fora `/404.html` i les 11 de `/admin/` (per disseny) |
| `robots.txt` de producció | `Allow: /`, `Disallow: /admin/`, `Sitemap: https://guiesbarcelona.elglobusvermell.org/sitemap.xml`, 13 bots d'IA permesos |
| `llms.txt` | 2572 B, 37 línies, 22 enllaços, **0 trencats** |
| `404.html` | Existeix, amb `h1`, cercador i índex de 654 elements |
| `html lang` | `<html lang="ca">` a tot el lloc (`baseof.html:2`, dinàmic) |
| RSS | `/index.xml` 203 KB, 661 `<item>` |
| `hreflang` avui | `ca` + `x-default` a les 1007 pàgines, apuntant a la pròpia URL (autoreferència correcta amb un sol idioma) |

---

## Rendiment (dades per SEO)

| Pàgina | HTML | CSS | JS | Imatges | Peticions pròpies | Total |
|---|---|---|---|---|---|---|
| Portada `/` | 133,1 KB | 65,3 KB (3) | 166,6 KB (5) | 768,8 KB (17) | 26 | **1 131 KB** |
| Fitxa típica `/elements/biblioteca-jaume-fuster/` | 133,7 KB | 65,3 KB (3) | 165,5 KB (4) | 8 237 KB (6) | 14 | **8 600 KB** |
| Fitxa mediana | ~131 KB | 65,3 KB | 165,5 KB | **352 KB** (foto LCP) | 13 | **~1 500 KB** |
| `/mapa/` | 216,8 KB | 65,3 KB | 196,2 KB | 43,7 KB | 12 | 518 KB |
| `/arquitectes/` | 66,5 KB | 49,8 KB | 1,1 KB | 43,7 KB | 8 | 160 KB |

Observacions amb conseqüències SEO:
- **Leaflet (147,5 KB de JS + 15,8 KB de CSS) es carrega a la portada i a les 654 fitxes** (654/654 contenen `vendor/leaflet/leaflet.js`), a més de `/mapa/`. A `flors-de-la-rambla` ni tan sols hi ha `window.FITXA_PUNT`, o sigui que el mapa no s'arriba a crear mai i els 147 KB són per res.
- El **`MAPA_PUNTS` de 116,7 KB** és el 87% de l'HTML de cada fitxa (C4).
- El pes d'imatges de la portada (768,8 KB en 17 portades de 60–80 KB) és raonable però no òptim; són portades a 560 px mostrades a 150 px.
- Recursos externs: només `https://gc.zgo.at/count.js` (GoatCounter, amb SRI) com a script; a més, els *tiles* del mapa de `tiles.stadiamaps.com` (`mapa.js:67-69`, `home-mapa.js:9`, `fitxa.js:19`), que són imatges PNG addicionals (~10-20 per vista de mapa) no comptades a la taula. Bona notícia per als `Core Web Vitals` pel que fa a tercers: no hi ha cap script pesat de tercers.
- Cap `srcset`, cap WebP a les fitxes, cap processament d'imatge de Hugo.

---

## Internacionalització: què caldrà quan s'activin EN i ES

**Estat actual:** `content/` només té `ca/`; `content/en` i `content/es` **no existeixen** (0 fitxers `.md`). `i18n/ca.yaml` i `i18n/en.yaml` tenen 9 línies; `i18n/es.yaml` en té **1** (buit). A `config/_default/hugo.toml` els idiomes `en` i `es` hi són amb `disabled = true` i amb `title`/`description`/`ogLocale` ja definits. `defaultContentLanguageInSubdir = false` → el català queda a l'arrel i EN/ES aniran a `/en/` i `/es/` (correcte).

**Què caldrà fer, en ordre:**

1. **Crear `content/en/` i `content/es/`** amb el contingut traduït (o, si es vol començar amb una part, els bundles amb `translationKey` per enllaçar traduccions).
2. **`hreflang`**: `head.html:19-20` ja itera `.AllTranslations`, així que en activar idiomes emetrà sol les etiquetes `ca`/`en`/`es`. Dos ajustos: (a) **`x-default` hauria d'apuntar sempre a la versió catalana**, ara apunta a `.Permalink` (o sigui, a la pàgina en l'idioma que sigui); (b) les traduccions han d'anar enllaçades bidireccionalment (`translationKey` o mateix camí) o no es generen.
3. **`sitemap.xml` amb alternates**: avui té **0** `xhtml:link` (només un idioma). Hugo els emet automàticament amb el sitemap multilingüe; cal verificar-ho al build.
4. **Canonical per idioma**: `.Permalink` ja és per idioma, no cal tocar res.
5. **`schema.html:10`**: `"inLanguage": "ca"` està escrit a mà → `{{ site.Language.Lang }}`. També el `name`/`description` del `WebSite` (`schema.html:7-9`).
6. **Menús**: `config/_default/hugo.toml:96-115` només té `[[languages.ca.menus.main]]`; calen sengles blocs per a `en` i `es`.
7. **`i18n/es.yaml`**: omplir-lo (ara té 1 línia).
8. **Pàgines llegals i `/admin/`**: decidir si es tradueixen o es deixen només en català (i llavors no enllaçar-les des dels menús d'EN/ES).
9. **`llms.txt`**: afegir-hi les versions EN/ES quan existeixin.

---

## Accions abans del llançament

Per ordre de rendibilitat (cap no és gran):

1. **Arreglar la meta description** (C1) — 3 línies a `head.html:15-17`. Recupera 976 descripcions úniques de cop.
2. **Convertir `/elements/` en una pàgina índex real amb enllaços** (C3) — treu 654 pàgines de l'orfandat.
3. **Treure `MAPA_PUNTS` de l'HTML** i servir-lo com a JSON estàtic (C4) — 656 pàgines passen de >100 KB a ~17 KB.
4. **Optimitzar les fotos de les fitxes** (C2) — escalat + WebP + `srcset` amb `hugo images`; com a mínim, renombrar els 4 fitxers amb espais i baixar les 5 imatges de >1 MB.
5. **Escurçar el sufix del `<title>`** (I1) i desambiguar els 32 títols «Edifici d'habitatges».
6. **Resoldre les 6 parelles d'arquitectes duplicats** (I2) i les **5 URLs duplicades del sitemap** (I3).
7. **Corregir els 8 enllaços interns trencats** (I6) — 4 són un `https://` que falta.
8. **Posar un `<h1>` (i text) a `/mapa/`** (I5).
9. **Afegir `BreadcrumbList` i `Article` a les publicacions**, i completar `description`/`image` de les fitxes al JSON-LD (M1) — 361 i 308 buits.
10. **Decidir l'escenari de redireccions** (I4): amb GitHub Pages queden com a meta refresh; amb VPS es poden fer 301 reals.
11. Detalls: `noindex` i títol en català al `404.html` (M2), `Disallow: /admin/` als blocs de bots (M4), 6 `lastmod` que falten (M3).

---

## Què queda per després del tall

Referència: **`.ai/PLA-MIGRACIO-SERVIDOR.md § 6`** (línies 128-136) i **`.ai/informe-seo-geo-aeo-2026-09-01.md`** (secció «El tall del domini — pas a pas», línies 172-207; el PDF `.ai/informe-seo-geo-aeo-2026-09-01.pdf` hi és, 233 KB, i `.ai/TALL-DOMINI.md` en és el kit operatiu).

Llistat, sense executar res:

1. **Google Search Console**: verificar la propietat del domini (registre TXT al DNS, o el prefix d'URL si no es pot tocar el DNS), **enviar `sitemap.xml`** (`https://guiesbarcelona.elglobusvermell.org/sitemap.xml`) i demanar la indexació de la portada i d'una fitxa de mostra.
2. **Bing Webmaster Tools** + **IndexNow** (indexació ràpida; Bing és la font de ChatGPT Search).
3. **Monitoratge diari dels 404** d'URLs antigues del WordPress a GSC durant uns dies (i comprovar que les ~900 redireccions es van consolidant).
4. **Comprovar que el domini final no arrossega res del WordPress antic**: `site:` a Google, i que no hi hagi cap `noindex` inesperat (avui el build de producció no en té cap fora de `/admin/`).
5. **Capçaleres de seguretat** (CSP, HSTS, X-Frame-Options) — a GitHub Pages no es poden posar; a l'escenari B, sí.
6. **Restringir `/admin/` i `/admin/stats/analytics.json`** al servidor (avui són públics: `robots.txt` només demana que no s'indexin).
7. **`hreflang` quan s'activin EN i ES** (secció d'internacionalització d'aquest informe).
8. **Retirar el WordPress de Hetzner** només quan el DNS ja no hi apunti i amb l'OK explícit de Joan.

---

## Què no hem pogut comprovar

- **Resposta HTTP real del servidor final.** Tot s'ha mesurat sobre fitxers del build; no s'ha pogut comprovar si el servidor (GitHub Pages o Hetzner) retornarà 301, 404 i capçaleres `Content-Type`/`Cache-Control` correctes, ni si comprimeix amb Brotli/gzip (les mides de C2 i C4 són de disc, sense comprimir).
- **Core Web Vitals reals** (LCP, CLS, INP): no hi ha mesura de camp ni s'ha executat Lighthouse. El que hi ha són pesos de fitxer i peticions, no temps de render.
- **Indexació efectiva**: no s'ha consultat Search Console, ni el `site:` de Google, ni l'estat del WordPress antic. No se sap quantes URLs del WordPress són indexades avui.
- **Cobertura de les URLs antigues del WordPress**: el recompte i l'encreuament amb els 907 àlies del front matter el fa el pare per una altra banda. Aquí només s'ha verificat que `907 declarats → 900 fitxers d'àlies generats`, amb els 7 que falten llistats a M5.
- **Comportament de Googlebot amb el JS del mapa**: no s'ha provat amb una eina de renderitzat (no s'ha carregat cap pàgina en navegador). Per tant, no se sap del cert si Googlebot Smartphone descobreix les 654 fitxes pel JS de `/mapa/`.
- **Contingut traduït**: EN/ES no existeixen, no s'ha pogut avaluar la qualitat de cap traducció.
- **Els PDF de `static/pdf` (98 MB)** no s'han auditat per SEO (títols, mida, indexabilitat); només s'ha comptat el pes.
- **El `.ai/informe-seo-geo-aeo-2026-09-01.pdf`** no s'ha llegit sencer: se n'ha fet servir la versió Markdown (`.ai/informe-seo-geo-aeo-2026-09-01.md`) com a referència.
- **L'estat de `static/admin/revisio/tasques.json`** no s'ha tocat: la regla d'aquesta tasca era escriure només aquest informe.
