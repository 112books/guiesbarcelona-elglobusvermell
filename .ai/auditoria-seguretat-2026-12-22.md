# Auditoria de seguretat del web — Guies de Barcelona (El Globus Vermell)

**Data:** 22 de desembre de 2026
**Redactada per:** LinuxBCN (auditoria automatitzada, sense tocar cap fitxer del web)
**Abast:**
- Repositori `112books/guiesbarcelona-elglobusvermell`, branca `main`, commit `045a8472`, 1.955 fitxers rastrejats (repo **públic**, verificat: `api.github.com/repos/112books/guiesbarcelona-elglobusvermell` → `private=false, visibility=public`).
- Build de producció: `hugo v0.168.0 --minify --environment production -d /tmp/audit-prod` → 1.364 pàgines, 901 aliases, 564 fitxers estàtics, 2.826 fitxers i 1.922 `.html` a la sortida.
- Staging públic `https://112books.github.io/guiesbarcelona-elglobusvermell/` (sondejat amb `curl`).
- Domini de producció `https://guiesbarcelona.elglobusvermell.org/`: **només consulta** (`curl -sI`), serveix encara el WordPress antic.
- PHP local: **no arrenca** (detall a «Què no hem pogut comprovar»).

> **Nota afegida el mateix 22/12, al vespre, després de l'auditoria.** S'han tret de la part pública del web totes les pàgines i dades internes de `/admin/`: el panell d'estadístiques amb `analytics.json`, la galeria de fotos amb `dades.json`, la pàgina de comparació de tipografia i «Fer un canvi al web». Ara són a `admin-intern/`, fora del que es publica. Només queden en línia l'editor de continguts (`/admin/cms/`), el tauler de revisió del client (`/admin/revisio/`) i les guies d'ús per als editors, que no contenen cap dada interna. El punt I1 d'aquest informe ha de llegir-se amb això al davant.

---

## Resum (5 línies)

1. **Cap secret viu dins del repo ni de l'historial**: 10.116 blobs escanejats amb els patrons de tokens i claus privades (`ghp_`, `github_pat_`, `AKIA`, `BEGIN PRIVATE KEY`, `sk-`, `xox`, `AIza`) → **0 coincidències**; cap `.env`, `.pem`, `id_rsa` rastrejat. Però **sí que hi ha una contrasenya en text pla** en un diari intern (`.ai/memory/diary/2026-07-19.md:142` i `:153`) dins d'un repo que és públic.
2. **Tota la carpeta `/admin/` queda publicada sense cap autenticació**: `/admin/stats/analytics.json` respon **200 amb 60.302 bytes**, `/admin/revisio/tasques.json` **200 amb 200.845 bytes**, `/admin/cms/config.yml` **200 amb 19.407 bytes**; el dashboard té la contrasenya **desactivada** (`pwHash: ''`, `static/admin/stats/index.html:21`).
3. **El formulari de contacte està ben resolt en validació i injecció de capçaleres** (`envia.php:58-64` neteja `\r\n\0`, `:90` `filter_var`, `:110-119` capçaleres constants + assumpte base64), però **no té cap límit de freqüència** i el PHP **no s'ha pogut passar per l'intèrpret** en aquesta màquina.
4. **A l'staging només hi ha HSTS**: `curl -sI` retorna `strict-transport-security: max-age=31556952` i prou — **falten** `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Content-Security-Policy` i `Permissions-Policy`; GitHub Pages no permet capçaleres pròpies, així que s'han de posar al nginx de Hetzner.
5. **El workflow anomenat «Deploy → Producció (GitHub Pages)» construeix amb `--environment staging`** (`.github/workflows/deploy-prod.yml:101`): si el tall del domini es fes sense tocar-ho, el web de producció es publicaria amb `noindex, nofollow, noai` i un `robots.txt` amb `Disallow: /` — invisible per als cercadors.

**Veredicte:** cap punt crític; **8 importants**, 15 menors, i 15 comprovacions positives. No hi ha res que impedeixi el llançament des del punt de vista de seguretat **si** es tanquen els punts I1 (admin públic), I2 (contrasenya al repo) i I7 (`--environment staging`), i si les capçaleres (I6) entren al pla del servidor.

---

## Taula per àrea

| # | Àrea | Resultat | Comprovació principal |
|---|---|---|---|
| 1 | Secrets i credencials | **Important** (cap secret viu; 1 contrasenya en clar + infraestructura interna en repo públic) | `grep` de patrons sobre 1.955 fitxers rastrejats → 1 coincidència benigna (`static/admin/guia/index.html:319`, que només explica que un PAT comença per `ghp_`); escombrat de l'historial (10.116 blobs <300 KB) → 0; `.ai/memory/diary/2026-07-19.md:142` amb `[contrasenya retirada]`; `.gitignore` correcte (32 línies, `docs/`, `.taques/`, `.claude/settings.local.json`, imatges grans) |
| 2 | Superfície pública | **Important** | `curl -o /dev/null -w '%{http_code}'` contra staging: `/admin/` **200** (15.482 B), `/admin/stats/analytics.json` **200** (60.302 B), `/admin/revisio/tasques.json` **200** (200.845 B), `/admin/galeria/dades.json` **200** (119.105 B), `/admin/guia/` **200** (26.360 B), `/admin/cms/config.yml` **200** (19.407 B); `/contacte/envia.php` **404** (corregit el 21/12). Cap fitxer de `.ai/`, `docs/`, `.taques/` al build: `find /tmp/audit-prod` → 0 `.md`, 0 `.php` |
| 3 | Formulari de contacte | **Important** (pel risc d'abús) + **cap problema** en injecció | `servidor/contacte/envia.php` (123 línies) llegit sencer: `:58-64` `neteja_linia`, `:74-76` honeypot, `:87-95` validació, `:110-119` capçaleres, `:121` `mail()`, `:45-49` redirecció 303 amb codi genèric. `layouts/contacte/list.html:23` `action` = `relURL`. **`php -l` no s'ha pogut executar** |
| 4 | Recursos de tercers | **Important** (SRI) + la resta bé | Build de producció escanejat (1.922 `.html`): càrregues externes = `tiles.stadiamaps.com` (993 pàgines amb `preconnect`, teseles des de 3 bundles JS), `gc.zgo.at` (1.007 pàgines), i **només a /admin/**: `cdn.jsdelivr.net`, `fonts.googleapis.com`, `fonts.gstatic.com`, `fonts.bunny.net`. SRI: GoatCounter sí i vàlid; Chart.js **no**; Sveltia **no**. 0 recursos `http://`; 12/12 `target="_blank"` amb `rel=noopener` |
| 5 | Capçaleres i transport | **Important** | `curl -sI` staging: només `strict-transport-security: max-age=31556952` + `access-control-allow-origin: *`. `curl -sI` producció (WP): `max-age=63072000; includeSubDomains; preload`, `x-content-type-options: nosniff`, `x-frame-options: SAMEORIGIN`, `content-security-policy: upgrade-insecure-requests`, `permissions-policy: interest-cohort=()`. `http://` → 301 a tots dos costats |
| 6 | GitHub Actions | **Important** (cadena de subministrament) + **important** (entorn de build) | 4 workflows llegits sencers: `deploy-prod.yml:101` `--environment staging`; `accessibilitat.yml` **sense `permissions:`**; 9 `uses:` fixats per etiqueta (`@v4`/`@v5`), cap per SHA; Hugo per `wget` sense checksum; `pip install`/`npm install` sense versió; cap `pull_request_target` ni `issue_comment` |
| 7 | Privadesa i complància | **Menor** | 0 `Set-Cookie` (staging i endpoint de GoatCounter); `gc.zgo.at/count.js` (9.213 B) amb **0 ocurrències de «cookie»** i només `localStorage.skipgc`; `/legal/avis-legal/`, `/legal/privacitat/`, `/legal/cookies/` responen **200**; 3 inexactituds als textos (servidor, cartografia, DNT) |
| 8 | Dependències | **Menor** | Leaflet **1.9.4** (`static/vendor/leaflet/leaflet.js:2`) duplicat a `themes/…/static/vendor/`; `leaflet-gesture-handling` **sense versió identificable**; Chart.js **4.4.0** (jsDelivr); Sveltia CMS **0.224.0** (unpkg); GoatCounter `count.js` **sense versió** amb hash fix; Hugo **0.159.0** a CI vs **0.168.0** local; cap `dependabot.yml` |

---

## Punts per gravetat

### Crítics

**Cap.** No s'ha trobat cap credencial activa filtrada, cap execució remota de codi, ni cap punt d'entrada que permeti escriure al web o al repositori.

---

### Importants

#### I1 — Tota la carpeta `/admin/` és pública i sense autenticació (dades internes de negoci)
**Evidència:**
```
curl -s -o /dev/null -w '%{http_code} %{size_download}b' https://112books.github.io/guiesbarcelona-elglobusvermell/admin/stats/analytics.json
→ 200 60302b
/admin/revisio/tasques.json  → 200 200845b
/admin/galeria/dades.json    → 200 119105b
/admin/index.html            → 200 15482b
/admin/guia/                 → 200 26360b
/admin/com-es-publica/       → 200 22810b
```
- `static/admin/stats/index.html:21` → `pwHash: ''` i `:436` → `if (!CFG.pwHash || sessionStorage.getItem('gc_ok')) showDashboard();`: la contrasenya es va **treure** al commit `41eaa788` («hub icons SVG, stats sense contrasenya»). Avui no hi ha cap barrera, ni al client ni al servidor.
- El bloqueig és només per a cercadors: `<meta name="robots" content="noindex, nofollow">` a totes les pàgines `/admin/` (10 fitxers verificats) i `Disallow: /admin/` a `/tmp/audit-prod/robots.txt`. Cap URL pública enllaça amb `/admin/` (0 resultats a les pàgines públiques), però el node `/admin/index.html` enllaça a `cms/`, `revisio/`, `stats/`, `galeria/`, `guia/`, i fins i tot a `https://github.com/112books/guiesbarcelona-elglobusvermell/settings/access`.
- El contingut no és sensible en termes d'RGPD: `analytics.json` és agregat (claus `hits_by_day`, `hits`, `by_section`, `browsers`, `systems`, `locations`, `refs`; total 3.543 visites; `total_unique: 0`; països `ES 3540 / US 60`). Però `tasques.json` (200 KB) porta decisions i preguntes internes del projecte, i `analytics.json` dona el tràfic del web a qualsevol.
**Correcció proposada:**
1. Treure de `static/` els fitxers que no han de ser públics (`admin/stats/analytics.json`, `admin/revisio/tasques.json`) o, millor, treure **tot `/admin/`** de la build de producció i servir-lo des d'una ruta privada del VPS amb `auth_basic` (o el SSO de YunoHost) — vegeu § «Què queda per al servidor».
2. Si s'ha de quedar publicat, com a mínim posar una contrasenya al dashboard (`pwHash` SHA-256 a `static/admin/stats/index.html:21`, instruccions a la mateixa línia 15) — però **no podeu penjar la contrasenya al repo** (vegeu I2).

#### I2 — Contrasenya en text pla en un repositori públic
**Evidència:**
```
.ai/memory/diary/2026-07-19.md:142  … Contrasenya: `[contrasenya retirada]` (SHA-256) …
.ai/memory/diary/2026-07-19.md:153  - **Contrasenya dashboard**: `[contrasenya retirada]` (SHA-256 hardcoded) …
```
El fitxer està **rastrejat** (`git ls-files .ai/memory` → 33 fitxers) i el repo és **públic**. La contrasenya ja no protegeix res (I1: `pwHash` buit), cosa que la fa, si de cas, pitjor: és una cadena documentada que algú pot haver reutilitzat.
**Correcció proposada:**
1. Confirmar si `[contrasenya retirada]` s'usa avui en lloc (compte de GoatCounter, YunoHost/panel, GitHub, correu). Si sí: **canviar-la avui mateix**.
2. Esborrar les dues línies del diari i, si es vol net, purgar-les de l'historial (`git filter-repo --replace-text`); tingueu present que el repo és públic i que els blobs antics ja són a GitHub.
3. Regla: cap contrasenya dins `.ai/`; només noms de variable o la referència al gestor de contrasenyes.

#### I3 — Informació d'infraestructura interna publicada al repo públic
**Evidència:** `.ai/` té **139 fitxers rastrejats**. A dins hi ha, en clar:
- `.ai/PLA-MIGRACIO-SERVIDOR.md:34` → `ssh -i ~/.ssh/linuxbcn -p 21100 tech@195.201.2.76` (IP, port SSH no estàndard i usuari)
- `.ai/PLA-MIGRACIO-SERVIDOR.md:62` → fingerprint MD5 de la clau (`87:fd:58:6c:49:4e:ac:8e:7c:36:0a:ca:9f:ab:fb:7c`), projecte de `console.hetzner.cloud` i el procediment complet de **mode rescat** per aconseguir `root`
- `.ai/auditoria-servidor.md` (rutes `/var/www/wordpress__2|__3`, panell YunoHost, arquitectura de correu)
No és explotable sense accés al compte de Hetzner, però és un plànol de reconeixement gratuït («on és el servidor, per quin port, amb quin usuari, i com es guanya root»).
**Correcció proposada:** fer el repositori **privat** (canvi d'un clic a Settings → General → Danger Zone → Change visibility; compte que els col·laboradors i el CMS hi continuen tenint accés) o treure `.ai/` del control de versions amb el mateix patró que ja es fa servir per a `docs/` (existeix a `.gitignore`).

#### I4 — SRI absent a Chart.js (regressió) i a Sveltia CMS; la pàgina del CMS guarda PAT d'editors
**Evidència:**
- `static/admin/stats/index.html:11`: `<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js" defer></script>` — **sense `integrity`**. El commit `260ccca1` («fix(seguretat): SRI GoatCounter/Chart.js») el va posar a la línia 12 i el commit `17c7ff6a` el va **treure**. El hash antic encara és bo: `openssl dgst -sha384 -binary` del `chart.umd.min.js` 4.4.0 baixat avui de jsDelivr = `e6nUZLBkQ86NJ6TVVKAeSaK8jWa3NhkYWZFomE39AvDbQWeie9PlQqM3pmYW5d1g` (idèntic al del commit).
- `static/admin/cms/index.html:180`: `s.src = 'https://unpkg.com/@sveltia/cms@0.224.0/dist/sveltia-cms.js'` — **sense `integrity`**, en un `<script>` injectat per codi. És la pàgina on cada editor enxufa un **PAT clàssic amb `public_repo`** (permís d'escriptura al repo). `CLAUDE.md` encara afirma «SRI per a GoatCounter i Chart.js: no canviar versions sense actualitzar hashes» — la realitat del codi no hi coincideix.
- No hi ha `Content-Security-Policy` (I6), o sigui que qualsevol script injectat en aquesta pàgina podria llegir el token des del `localStorage` d'Sveltia.
**Correcció proposada:** (1) tornar la línia d'`integrity` a Chart.js amb el hash de dalt (canvi d'una línia, sense risc); (2) posar SRI a Sveltia o, millor, allotjar-lo a `static/vendor/sveltia/` (el bundle és gran, però així desapareix la dependència d'unpkg); (3) descarregar Sveltia a màquina, calcular el hash i fixar-lo al codi.

#### I5 — Formulari de contacte sense límit de freqüència (abús i reputació del correu)
**Evidència:** `servidor/contacte/envia.php` (123 línies): l'única defensa contra automatització és el honeypot (`:74-76`), i la redirecció final (`:45-49`) no dona cap informació interna. No hi ha cap límit per IP, ni finestra temporal, ni registre, ni captcha, ni cap comprovació d'origen. `mail()` (`:121`) envia amb `From: web@guiesbarcelona.elglobusvermell.org` constant (`:37`, `:111`): un bot pot omplir la bústia `info@elglobusvermell.org` i, pitjor, malmetre la reputació SPF/DKIM del domini (l'auditoria del servidor confirma que el mateix VPS fa de servidor de correu).
**Correcció proposada:** `limit_req` al nginx (p. ex. 5 peticions/minut per IP a `/contacte/envia.php`), un camp de temps mínim o un token per sessió, i registre dels enviaments fallits. Alternativa: passar a SMTP autenticat amb cua en lloc de `mail()`.

#### I6 — Capçaleres de seguretat: a l'staging només hi ha HSTS
**Evidència:**
```
curl -sI https://112books.github.io/guiesbarcelona-elglobusvermell/ | grep -iE 'strict-transport|x-frame|x-content|referrer|content-security|permissions-policy'
strict-transport-security: max-age=31556952
access-control-allow-origin: *          ← (GitHub Pages l'envia a tot arreu)
```
Absents: `X-Content-Type-Options`, `X-Frame-Options`/`frame-ancestors`, `Referrer-Policy`, `Content-Security-Policy`, `Permissions-Policy`. Al build de producció no hi ha cap `<meta name="referrer">` ni `<meta http-equiv="Content-Security-Policy">` (0 coincidències a `/tmp/audit-prod/index.html`).
El WordPress actual sí que les serveix (`curl -sI https://guiesbarcelona.elglobusvermell.org/`: HSTS `max-age=63072000; includeSubDomains; preload`, `x-content-type-options: nosniff`, `x-frame-options: SAMEORIGIN`, `content-security-policy: upgrade-insecure-requests`, `permissions-policy: interest-cohort=()`). O sigui: **el tall del domini faria perdre capçaleres** si el nginx nou no les posa.
**Correcció proposada:** GitHub Pages **no admet** capçaleres pròpies (ni `_headers`, ni `nginx`), així que: (a) al repo, afegir `<meta name="referrer" content="strict-origin-when-cross-origin">` a `layouts/_default/baseof.html` (funciona avui mateix); (b) al servidor, el bloc `add_header` del § «Què queda per al servidor»; (c) si s'escull l'escenari A (web a GitHub Pages), cal una capa al davant (Cloudflare o el mateix nginx) perquè `frame-ancestors` no es pot posar amb `<meta>`.

#### I7 — El desplegament d'anomenada «Producció» construeix en entorn `staging` (bloquejant de llançament, no de seguretat)
**Evidència:** `.github/workflows/deploy-prod.yml:101` → `run: hugo --minify --environment staging`, dins d'un workflow que es diu «Deploy → Producció (GitHub Pages)». La diferència no és cosmètica:
- `config/staging/hugo.toml` dona `baseURL = https://112books.github.io/guiesbarcelona-elglobusvermell/` i `[params] env = "staging"`; el build resultant porta `<meta name="robots" content="noindex, nofollow, noai, noimageai, noarchive, nositelinkssearchbox">` (verificat a la resposta HTTP de staging) i `robots.txt` amb `Disallow: /` per a tots els bots (607 bytes).
- `config/production/hugo.toml` dona `baseURL = https://guiesbarcelona.elglobusvermell.org/`, i el build de producció genera un `robots.txt` amb `Allow: /` i 13 bots d'IA permesos (`layouts/robots.txt`).
- El pla `.ai/PLA-MIGRACIO-SERVIDOR.md` (escenari A, §4) ja ho recull com «una línia»; només cal que ningú no ho oblidi.
**Correcció proposada:** canviar la línia 101 a `--environment production` **el mateix commit** que el canvi de DNS (escenari A), o deixar-la com a `staging` si el desplegament a GitHub Pages continua sent només l'entorn de proves i la producció es fa per `rsync` (escenari B) — en aquest cas convé **renombrar** el workflow perquè el nom no enganyi.

#### I8 — Cadena de subministrament del CI (accions, binari de Hugo i dependències sense fixar) en jobs amb escriptura
**Evidència:**
- `.github/workflows/accessibilitat.yml`: **cap bloc `permissions:`** → hereta el permís per defecte del repositori (pot ser lectura/escriptura segons la configuració de l'organització, que no hem pogut consultar). Els altres tres sí que en tenen.
- 9 `uses:` fixats per etiqueta mutable: `actions/checkout@v4` (×4), `actions/setup-node@v4`, `actions/setup-python@v5` (×2), `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3`, `actions/deploy-pages@v4`.
- Hugo s'instal·la amb `wget` i `tar -xzf` **sense cap comprovació de checksum** (`deploy-prod.yml` i `accessibilitat.yml`, pas «Install Hugo»).
- `pip install requests` (`goatcounter.yml`), `pip install pyyaml` (`verifica-numeros.yml`), `python3 -m pip install Pillow` i `PyYAML` (`deploy-prod.yml`), `npm install -g pa11y-ci` (`accessibilitat.yml`): **cap versió fixada**.
- `deploy-prod.yml:28-31` dona `contents: write` al job `build`, que és precisament el que executa aquests `pip install` i el que després puja l'artefacte de Pages. `actions/checkout@v4` deixa la credencial desada a `.git/config` per defecte.
**Correcció proposada:** `permissions: contents: read` a `accessibilitat.yml`; `persist-credentials: false` allà on no es fa `push`; fixar les accions per SHA (o com a mínim, per als workflows de desplegament); verificar el `sha256` del tarball de Hugo; fixar `requests==`, `pyyaml==`, `Pillow==`, `pa11y-ci@x.y.z`.

---

### Menors

| # | Punt | Evidència | Correcció |
|---|---|---|---|
| M1 | `envia.php` va ser dins `static/` durant 7 minuts i es va publicar com a text | commits `1de8fdd5` (21/12 23:04:50) → `622b11b7` (21/12 23:11:36); avui `/contacte/envia.php` = **404** a staging; el fitxer queda a l'historial de git (repo públic) i a `public/contacte/envia.php` local. No conté cap secret (només `info@elglobusvermell.org` i `web@guiesbarcelona…`) | Res (ja resolt). Si molesta, purgar de l'historial |
| M2 | `.DS_Store` dins del build de producció | `find /tmp/audit-prod -name .DS_Store` → 3 (`/`, `/img/`, `/vendor/`). No es serveixen: `curl` a `/.DS_Store`, `/vendor/.DS_Store`, `/img/.DS_Store` → **404** | Afegir `--exclude '.DS_Store'` al `rsync` del servidor i treure'ls del repo local |
| M3 | Límits del formulari desiguals entre client i servidor | `list.html:55` `maxlength="254"` per a l'email vs `envia.php:41` `MAX_EMAIL = 190`; missatge 2.000 al client (`list.html:69`) vs 4.000 al servidor (`:42`). Una adreça de 200 caràcters es trunca en silenci → `Reply-To` incorrecte | Igualar a 190 (i a 2.000) als dos llocs |
| M4 | `(string) ($_POST['nom'] ?? '')` amb un array (`nom[]=x`) | `envia.php:79-83`: el cast dona `"Array"`, passa la comprovació de no-buit (`:87`) i s'envia un correu amb el nom «Array» (a més, *warning* a PHP 8) | Comprovar `is_string($_POST['nom'])` abans del cast |
| M5 | `X-Mailer: PHP/<versió>` a la capçalera | `envia.php:115` | Treure la línia |
| M6 | `action` relatiu al formulari | `layouts/contacte/list.html:23` → `{{ "contacte/envia.php" | relURL }}`. A GitHub Pages, un POST hi aniria a un 404 (no hi ha PHP). Rere l'escenari A caldrà l'URL absolut del servidor | Deixar-ho preparat amb un paràmetre `envia_php_url` a `config/production/hugo.toml` (ja previst al pla) |
| M7 | `oauth/index.php` (encara no desplegat) | `:16` `session_start()` sense paràmetres → cookie de sessió sense `HttpOnly` ni `SameSite`; `oauth/.htaccess:1-17` és sintaxi **Apache** i el servidor és **nginx** → si un dia es copia `oauth/` amb un `.env` al costat, nginx el serviria com a text; `:36` `scope: public_repo` per a tots els editors | `session_set_cookie_params(['httponly'=>true,'secure'=>true,'samesite'=>'Lax'])`; regla `location ~ /\.` al nginx; valorar scope més ajustat |
| M8 | La pàgina de galetes diu «OpenStreetMap i CartoDB» però les teseles són de **Stadia Maps** | `themes/…/assets/js/mapa.js:67-69`, `fitxa.js:19`, `home-mapa.js:9` → `tiles.stadiamaps.com/tiles/alidade_smooth/`; 993 pàgines amb `preconnect`; cap clau API al codi (la tesela respon 200 avui, provat) | Corregir el text legal i, si Stadia ho comença a exigir, registrar-s'hi i posar clau |
| M9 | Textos de privadesa inexactes | (a) `/legal/privacitat/`: «Aquest web no recull cap dada personal identificable… No hi ha formularis de registre» i tot seguit descriu el formulari de contacte; `envia.php:108` desa la IP del visitant al cos del correu; (b) «Respecta l'encapçalament Do Not Track» — el `count.js` de GoatCounter baixat avui (9.213 B) té **0** ocurrències de `doNotTrack`; (c) `/legal/cookies/` diu que el servidor és «GitHub Pages» mentre `/credits/` diu «VPS de Hetzner, amb Debian i YunoHost» | Ajustar els tres punts abans de publicar (també la frase de DNT: treure-la o verificar-la) |
| M10 | Pàgines internes amb tercers de tipografia | `static/admin/stats/index.html:8-10` → `fonts.googleapis.com` + `fonts.gstatic.com`; `static/admin/tipografia/index.html:8-9` → `fonts.bunny.net`. Contradiu «Sense dependències de Google» de `CLAUDE.md` | Servir les fonts des del propi lloc (ja es fa amb Public Sans al web públic) |
| M11 | 4 enllaços `http://` a webs d'arquitectes | `/tmp/audit-prod`: 4 pàgines, 4 enllaços (`http://sergigodia.net/`, `http://www.llrrarq.com/`, `http://www.roldanberengue.com/`, `http://www.viaplana.com/`) | Passar-los a `https://` (o deixar-los, no és contingut mixt perquè no es carrega cap recurs) |
| M12 | SRI de GoatCounter amb URL que no porta versió | `layouts/partials/head.html:62-65` → `https://gc.zgo.at/count.js` amb `integrity="sha384-2UjvVpptg4JlEVgJI2PdscrjOjPcil/4F1ZvIMJ81CShQnEDSlPI+l4PfogvTLYi"`. Avui **coincideix** (hash recalculat sobre els 9.213 bytes servits). Si GoatCounter actualitza el fitxer, el navegador el bloquejarà i les estadístiques s'aturaran **en silenci** | Afegir una comprovació periòdica (ja hi ha `verifica-numeros.yml` diari) que torni a calcular el hash |
| M13 | Hugo diferent a CI i a la màquina | workflows: `v0.159.0`; local: `v0.168.0` | Alinear les dues versions |
| M14 | Cap actualització automàtica de dependències | `.github/` només té `workflows/` (no hi ha `dependabot.yml` ni `renovate`) | Afegir `dependabot.yml` per a `github-actions` |
| M15 | `robots.txt` de producció obre explícitament tots els bots d'IA | `/tmp/audit-prod/robots.txt` → 13 `Allow: /` (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot, cohere-ai, Meta-ExternalAgent…) + `Sitemap`; a staging està bloquejat (607 B, `Disallow: /` per a 15 UA) | És una decisió deliberada (GEO, `/llms.txt`); només cal que sigui conscient |

---

### Cap problema (comprovacions positives)

| # | Comprovació | Resultat |
|---|---|---|
| C1 | Escombrat de **tot l'historial** de git buscant secrets | 10.116 blobs <300 KB amb `git cat-file --batch` i patró `ghp_\|gho_\|github_pat_\|ghs_\|AKIA\|BEGIN … PRIVATE KEY\|sk-…\|xox…\|AIza…` → **0 coincidències** |
| C2 | Fitxers sensibles rastrejats | `git ls-files | grep -iE '(\.env|secret|credential|token|id_rsa|id_ed25519|\.pem|\.p12|\.key)'` → només `pytest.ini`. Cap clau SSH al repo |
| C3 | SRI de GoatCounter | Present i **correcte**: `openssl dgst -sha384` del `count.js` servit avui = `2UjvVpptg4JlEVgJI2PdscrjOjPcil/4F1ZvIMJ81CShQnEDSlPI+l4PfogvTLYi` |
| C4 | `target="_blank"` | 12 de 12 amb `rel="noopener"` o `noopener noreferrer` (`grep -rn` a `layouts/`) |
| C5 | Contingut mixt | 0 recursos carregats per `http://` al build (només `http://www.w3.org/2000/svg` com a espai de noms i 4 enllaços, M11) |
| C6 | Galetes | Cap `Set-Cookie` a les pàgines de staging ni a `https://guiesbarcelona.goatcounter.com/count` (provat amb POST); `count.js` amb 0 ocurrències de «cookie», només `localStorage.skipgc` opcional. Coherent amb «no cal bàner de consentiment» |
| C7 | Fitxers interns dins del build | `find /tmp/audit-prod` → 0 `.md`, 0 `.php`, 0 `.yml`, 0 `.toml`; cap `.ai/`, `docs/` ni `.taques/` |
| C8 | Bloqueig de l'staging | `robots.txt` amb `Disallow: /` per a `*` i 15 UA d'IA + `<meta name="robots" content="noindex, nofollow, noai, noimageai, noarchive, nositelinkssearchbox">` |
| C9 | Injecció de capçaleres al formulari | `neteja_linia()` elimina `\r`, `\n` i `\0` (`envia.php:61`), el correu passa per `filter_var(FILTER_VALIDATE_EMAIL)` (`:90`), l'assumpte va en `=?UTF-8?B?…?=` (`:119`), `From` és una constant del domini (`:37`, `:111`) i `Reply-To` surt de l'adreça validada (`:112`). La IP (`:108`) va al cos, no a les capçaleres |
| C10 | Honeypot i errors | Camp `web` invisible (`list.html:91-94`) que retorna fals èxit sense enviar res (`envia.php:74-76`); els errors són un codi a la query (`envia.php:47`, `list.html:200-209`) i no filtren rutes ni versions |
| C11 | Secrets d'Actions | `SMTP_*`, `GOATCOUNTER_TOKEN`, `GOATCOUNTER_SITE` passen per `env:` (no interpolats dins del `run:`); `scripts/build-stats.py:50` surt si falten; `scripts/renom.py:1142` **redacta** contrasenya i usuari del missatge d'error de SMTP |
| C12 | Transport | `http://` → **301** cap a https al domini de producció i a GitHub Pages; HSTS present als dos costats |
| C13 | Esdeveniments dels workflows | Només `push`, `workflow_run`, `schedule` i `workflow_dispatch`; cap `pull_request_target` ni `issue_comment` → no hi ha el patró clàssic de robatori de token en PRs |
| C14 | `.gitignore` | 32 línies, 12 regles: `docs/`, `.taques/`, `.claude/settings.local.json`, `originals/`, imatges de 880 MB, PDFs del client i `portades-finals/` correctament exclosos (cap `.DS_Store` rastrejat) |
| C15 | Contingut de `analytics.json` | Agregat: no hi ha IPs, ni session id, ni cap dada individual (`total_unique: 0`, països i navegadors sumats). El problema és qui hi arriba (I1), no el que hi ha |

---

## Què es pot fer ara al repo (sense tocar el servidor)

1. **Tornar el SRI de Chart.js** (una línia, `static/admin/stats/index.html:11`) amb `integrity="sha384-e6nUZLBkQ86NJ6TVVKAeSaK8jWa3NhkYWZFomE39AvDbQWeie9PlQqM3pmYW5d1g" crossorigin="anonymous"` — hash verificat avui contra el fitxer de jsDelivr.
2. **SRI o *vendoring* de Sveltia** (`static/admin/cms/index.html:180`), especialment perquè aquella pàgina custodia PAT amb escriptura.
3. **Traslladar `analytics.json` i `tasques.json` fora de `static/`** (i decidir si tot `/admin/` ha de sortir de la build de producció).
4. **Esborrar `[contrasenya retirada]`** de `.ai/memory/diary/2026-07-19.md:142` i `:153`; confirmar que no s'usa enlloc.
5. **Decidir sobre `.ai/`** al repo públic (repositori privat o `.gitignore`): hi ha IP, port SSH, usuari i el procediment de rescat de Hetzner.
6. **`permissions: contents: read`** a `.github/workflows/accessibilitat.yml`; `persist-credentials: false` on no es fa `push`; fixar `pip`/`npm` i el checksum de Hugo; accions per SHA.
7. **`--environment production`** a `.github/workflows/deploy-prod.yml:101` en el mateix commit que el tall del domini (o reanomenar el workflow si continua sent només staging).
8. **Formulari**: igualar límits (190 / 2.000), `is_string()`, treure `X-Mailer`, i deixar preparada la variable `envia_php_url` per a l'`action` absolut.
9. **Textos legals**: servidor (GitHub Pages vs Hetzner), cartografia (Stadia Maps, no CartoDB), frase de DNT, i el formulari + la IP al correu.
10. **`<meta name="referrer" content="strict-origin-when-cross-origin">`** a `layouts/_default/baseof.html` (l'única capçalera que es pot suplir mentre el web visqui a GitHub Pages).
11. Treure `.DS_Store` del repo local (3 fitxers) perquè no viatgin a la build.

---

## Què queda per al servidor (Hetzner / nginx / YunoHost)

Segons `.ai/PLA-MIGRACIO-SERVIDOR.md` (bloquejador 1: encara falta `sudo`) i `.ai/auditoria-servidor.md` (nginx, Debian 11, PHP CLI 7.4.33, PHP-FPM 8.2):

1. **Capçaleres al `location` del web nou** (el que GitHub Pages no pot donar). Esbós:
   ```nginx
   add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
   add_header X-Content-Type-Options "nosniff" always;
   add_header X-Frame-Options "DENY" always;
   add_header Referrer-Policy "strict-origin-when-cross-origin" always;
   add_header Permissions-Policy "geolocation=(), camera=(), microphone=(), interest-cohort=()" always;
   # CSP començant per 'unsafe-inline' (el web té 104 <script> en línia i 13 <style> en 400 pàgines mostrejades):
   add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' https://gc.zgo.at; connect-src 'self' https://guiesbarcelona.goatcounter.com https://tiles.stadiamaps.com; img-src 'self' data: https://tiles.stadiamaps.com https://guiesbarcelona.goatcounter.com; style-src 'self' 'unsafe-inline'; font-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'" always;
   ```
   (per a `/admin/`, afegir-hi `cdn.jsdelivr.net`, `unpkg.com`, `fonts.googleapis.com`, `fonts.gstatic.com`, `fonts.bunny.net`; idealment, treure abans aquests tercers — M10.)
2. **Bloqueig de fitxers ocults i d'execució de PHP**: `location ~ /\.` → `deny all` (el `.htaccess` d'`oauth/` no serveix en nginx), i permetre PHP només a `/contacte/envia.php`.
3. **Protecció de `/admin/`**: `auth_basic` (o el SSO de YunoHost) o no desplegar-lo.
4. **`limit_req`** per a `/contacte/envia.php` (I5) i `limit_req`/`limit_conn` generals.
5. **Comprovació real del formulari**: `php -l servidor/contacte/envia.php`, un POST de debò, i confirmar que el servidor té `mail()` operatiu (o passar a SMTP autenticat); el correu arriba a `info@elglobusvermell.org` i el SPF/DKIM del domini no es trenca.
6. **`rsync --exclude '.DS_Store' --exclude 'admin/'**` (si `/admin/` no s'ha de publicar) en el desplegament.
7. **Repàs de capçaleres després del tall** — el WordPress actual en té cinc que el web nou no porta (I6); cal no perdre-les.
8. (Recordatori de context, no és una acció d'aquesta auditoria: el WordPress de `/var/www/guiesbarcelona` **no es toca** fins a l'OK de Joan.)

---

## Què no hem pogut comprovar

1. **La sintaxi del PHP del formulari.** `php -l servidor/contacte/envia.php` **no s'ha pogut executar**: el PHP de la màquina (`/usr/local/bin/php`, Homebrew `php@7.3` 7.3.19) no arrenca:
   ```
   dyld[3928]: Library not loaded: /usr/local/opt/openldap/lib/libldap-2.4.2.dylib
     Referenced from: /usr/local/Cellar/php@7.3/7.3.19/bin/php
   ```
   No hi ha cap altre PHP instal·lat. **No s'ha validat ni executat** el fitxer; cal fer-ho al servidor (PHP CLI 7.4.33 segons l'auditoria del servidor; el fitxer usa `declare(strict_types=1)`, `const` i tipus `string`, o sigui ≥ 7.4).
2. **Que el formulari enviï correu de debò**: no hi ha hagut cap prova d'enviament ni de recepció, ni confirmació que `mail()` estigui operatiu al VPS.
3. **La configuració del repositori a GitHub**: protecció de branca, permís per defecte del `GITHUB_TOKEN`, rulesets, qui té accés i quins col·laboradors. Només s'ha verificat que el repo és **públic** i que `origin` és `git@github.com:112books/guiesbarcelona-elglobusvermell.git`.
4. **Els valors dels secrets d'Actions** (`SMTP_*`, `GOATCOUNTER_TOKEN`, `GOATCOUNTER_SITE`) — per definició no són llegibles; només s'ha comprovat que s'usen via `env:` i que el codi no els imprimeix.
5. **Els blobs de l'historial més grans de 300 KB** (imatges, PDFs) no s'han escanejat; l'escombrat de secrets cobreix els 10.116 blobs petits, que és on serien els textos.
6. **El comportament del servidor de GoatCounter** (anonimització d'IP, ubicació dels servidors a la UE): no verificable des d'aquí; la política del web ho afirma i no ho hem pogut contrastar.
7. **La versió de `leaflet-gesture-handling`**: el fitxer minificat (`static/vendor/leaflet/leaflet-gesture-handling.min.js`) no porta cap comentari de versió ni n'hi ha `package.json` al costat.
8. **Les capçaleres del web nou en producció**: `https://guiesbarcelona.elglobusvermell.org/` encara respon amb el WordPress (`server: nginx` + `x-sso-wat`, 4 `set-cookie`, `wp-includes`), o sigui que les capçaleres mesurades són les del WordPress i no les del web Hugo.
9. **No s'ha fet cap escaneig de vulnerabilitats ni de ports del VPS** (195.201.2.76): fora de l'abast d'aquesta auditoria i el servidor no es toca.
10. **El contingut de `static/admin/cms/config.yml` col·lecció per col·lecció** (19.407 bytes): s'han revisat el bloc `backend`/`media_folder`/`site_url` i les primeres 200 línies; no s'ha auditat cada camp ni cada widget.

---

## Annex — ordres executades (reproduïbles)

```bash
# 1. Estat i superfície del repo
git ls-files | wc -l                                  # 1955
git ls-files .ai | wc -l                              # 139
git ls-files | grep -iE '(\.env|secret|credential|token|password|id_rsa)'
curl -s https://api.github.com/repos/112books/guiesbarcelona-elglobusvermell   # private:false

# 2. Secrets (arbre de treball + historial)
grep de patrons (ghp_|gho_|github_pat_|AKIA|BEGIN PRIVATE KEY|sk-|xox|AIza)   # 1 coincidència benigna
git rev-list --objects --all | git cat-file --batch-check  → 10116 blobs <300KB → 0 coincidències

# 3. Build de producció
hugo --minify --environment production -d /tmp/audit-prod    # 1364 pàgines, 564 fitxers estàtics
find /tmp/audit-prod -type f | wc -l                          # 2826
find /tmp/audit-prod -name '*.md' -o -name '*.php'            # cap

# 4. Superfície pública a staging
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' \
  https://112books.github.io/guiesbarcelona-elglobusvermell/{admin/,admin/stats/analytics.json,\
  admin/revisio/tasques.json,admin/galeria/dades.json,admin/cms/config.yml,contacte/envia.php}

# 5. Capçaleres
curl -sI https://112books.github.io/guiesbarcelona-elglobusvermell/ | grep -iE 'strict-transport|x-frame|x-content|referrer|content-security|permissions-policy'
curl -sI https://guiesbarcelona.elglobusvermell.org/            # només consulta (WP)

# 6. SRI
curl -s https://gc.zgo.at/count.js | openssl dgst -sha384 -binary | openssl base64 -A
curl -s https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js | openssl dgst -sha384 -binary | openssl base64 -A

# 7. PHP
php -v ; php -l servidor/contacte/envia.php                   # dyld: Library not loaded … libldap-2.4.2.dylib
```
