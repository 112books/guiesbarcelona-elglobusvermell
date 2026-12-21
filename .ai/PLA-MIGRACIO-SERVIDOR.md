# Pla de migració al servidor definitiu

**Data:** 21/12/2026 · **Estat:** preparat fins on es pot sense credencials; a l'espera de l'accés al servidor i de decidir l'escenari.

**Documents relacionats:**
- `.ai/TALL-DOMINI.md` — kit del tall del domini (setembre de 2026; escenari A)
- `.ai/informe-desplegament-produccio-2026-10.md` — viabilitat i credencials (octubre de 2026)
- `.ai/auditoria-servidor.md` — inventari del servidor Hetzner (IP, ruta, YunoHost, backups)
- `.ai/MAPATGE-URLS.md` — redireccions del WordPress

---

## 1. On som (21/12/2026)

| Element | Estat |
|---|---|
| Web nova | Hugo, desplegada automàticament a **GitHub Pages** amb l'entorn `staging` (noindex) |
| Domini | `guiesbarcelona.elglobusvermell.org` → `195.201.2.76` (Hetzner) → **WordPress antic** encara en producció |
| Servidor | VPS Hetzner (CPX11 + volum 40 GB + backup), Debian amb YunoHost, gestionat per Virtubio.net (Jorge) |
| Build de producció | `hugo --minify --environment production` → **1320 pàgines, 901 aliases, 989 URLs al sitemap**, sense errors |
| Formulari de contacte | `servidor/contacte/envia.php` **nou** (substitueix el del WordPress, que no s'havia auditat mai) |

> El fitxer viu a `servidor/contacte/envia.php`, **fora de `static/`**, perque Hugo no el publiqui: a GitHub Pages es serviria com a text i el seu codi es cosa del servidor. El dia del desplegament cal copiar-lo a `<document root>/contacte/envia.php`, que es exactament on apunta l'action del formulari.

| Credencials del servidor | 🔴 **pendents de Jorge** (host, usuari, ruta del document root i clau pública instal·lada) |

---

## 2. Què ja està llest i verificat (21/12/2026, build de producció en local)

- [x] Canonicals, `og:url` i `sitemap.xml` apunten a `https://guiesbarcelona.elglobusvermell.org/` (comprovat al build de producció)
- [x] `robots.txt` de producció: `Allow: /`, `Disallow: /admin/`, 13 bots d'IA permesos i la línia `Sitemap:`
- [x] Meta robots: **indexable** a producció; el `noindex` només surt a staging
- [x] 671 URLs del WordPress amb redirecció (aliases) + `/elements/` → `/mapa/`
- [x] `404.html` amb cercador, `llms.txt`, `img/og-default.jpg`
- [x] Formulari de contacte: nou `envia.php` (validació al servidor, trampa per a robots, sense injecció de capçaleres) i avís de resultat accessible a la pàgina (`?enviat=1` / `?error=validacio` / `?error=enviament`)
- [x] Tauler de revisió, CMS, galeria i estadístiques continuen a `/admin/`
- [x] El desplegament automàtic a staging funciona i pa11y-ci passa a cada push

⚠️ **Pendent de provar:** `envia.php` **no s'ha pogut passar per l'intèrpret** (el PHP local de la màquina de Joan està trencat: `php@7.3` no arrenca per una llibreria d'OpenLDAP). Abans de fer-lo servir cal `php -l`, un POST de debò i comprovar que el correu arriba.

---

## 3. Bloquejadors (tot depèn de tercers)

| # | Què | Qui | Estat |
|---|---|---|---|
| 1 | Host, usuari SSH i ruta del document root del subdomini | Jorge | 🔴 pendent |
| 2 | Instal·lar la clau pública de LinuxBCN (`~/.ssh/linuxbcn.pub`) al servidor | Jorge | 🔴 pendent |
| 3 | Escollir escenari (A o B, vegeu § 4) i el moment del tall | Joan / Xavi | 🔴 pendent |
| 4 | Control del DNS d'`elglobusvermell.org` (només si es tria l'escenari A) | Jorge | 🔴 pendent |
| 5 | Confirmar que el servidor pot enviar correu (`mail()` o SMTP) | LinuxBCN, quan hi hagi accés | 🔴 pendent |

---

## 4. Els dos escenaris

### Escenari A — El web es queda a GitHub Pages i el DNS apunta allà (kit `.ai/TALL-DOMINI.md`)

- Custom domain a GitHub Pages + `CNAME guiesbarcelona → 112books.github.io` (ho fa Jorge).
- `deploy-prod.yml`: `--environment staging` → `production` (una línia).
- El formulari necessita el PHP al servidor: l'`action` s'ha de fer absolut
  (`config/production/hugo.toml` → `envia_php_url` + `layouts/contacte/list.html`, ja previst a l'informe d'octubre).
- Avantatge: CDN i TLS els posa GitHub. Inconvenient: el formulari depèn del servidor de Jorge i el PHP queda en un altre lloc.

### Escenari B — El web es serveix des del VPS Hetzner (recomanat a l'informe d'octubre)

- `hugo --minify --environment production` + `rsync -avz --delete public/ usuari@host:/ruta/`.
- El formulari funciona sense tocar res: `/contacte/envia.php` viu al mateix document root.
- El DNS ja apunta al servidor: **no cal canviar-lo**.
- `deploy-prod.yml`: canviar el pas de build a `production` i el `actions/deploy-pages` per un `rsync` amb secrets (`SSH_HOST`, `SSH_USER`, `SSH_PATH`, `SSH_KEY`).
- Avantatge: tot en un lloc. Inconvenient: es perd la CDN de GitHub Pages.

**Atenció:** la pàgina de crèdits ja diu «Servidor: un servidor virtual (VPS) de Hetzner, amb Debian i YunoHost, gestionat per Virtubio.net». Si s'acaba triant l'escenari A (web a GitHub Pages), caldrà ajustar aquesta línia perquè sigui certa.

---

## 5. Ordre de treball recomanat

1. **Jorge:** credencials (punt 1 i 2 dels bloquejadors). Amb això es desbloqueja tot.
2. **LinuxBCN:** provar l'accés SSH i confirmar la ruta del document root.
3. **LinuxBCN:** `php -l servidor/contacte/envia.php` i prova d'enviament real al servidor.
4. **LinuxBCN:** `hugo --minify --environment production` i pujar-ho a un directori de proves (o al document root, si el DNS encara apunta al WordPress el web no es veu, però no s'ha de trepitjar el WordPress: cal una ruta o un subdomini de proves).
5. **Comprovacions en aquell entorn:** portada, mapa amb filtres i col·leccions, una fitxa, un plànol, una pàgina de tema, el 404, el formulari (que el correu arribi), `robots.txt`, `sitemap.xml` i canonicals.
6. **Joan:** OK explícit. Només llavors es fa el tall (canviar el workflow a `production` i, si és escenari A, el DNS).
7. **Retirar el WordPress** només quan el web nou porti dies funcionant, i amb l'OK de Joan.

---

## 6. Després del tall

- [ ] Google Search Console: verificar el domini, enviar `sitemap.xml`, demanar indexació
- [ ] Bing Webmaster Tools + IndexNow
- [ ] Vigilar els 404 d'URLs antigues del WordPress durant uns dies
- [ ] Capçaleres de seguretat (`.htaccess` o `nginx.conf`): CSP, HSTS, X-Frame-Options
- [ ] Restringir `/admin/` i `/admin/stats/analytics.json` al servidor (avui són públics: el `robots.txt` només demana que no s'indexin)
- [ ] OAuth proxy del CMS (sense PAT) — Fase 1 del `.ai/CMS-PLAN.md`
- [ ] `hreflang` quan s'activin anglès i castellà

---

## 7. Rollback

- **Escenari A:** tornar el DNS a `195.201.2.76` (el WordPress segueix viu) i revertir la línia del workflow a `staging`.
- **Escenari B:** els fitxers del WordPress no es toquen fins al pas 7; si cal, es torna a apuntar el directori al WordPress. El contingut del web nou és sempre al repo.

---

## 8. Fitxers del repo que hi intervenen

| Fitxer | Per a què |
|---|---|
| `.github/workflows/deploy-prod.yml` | Build (`staging` → `production`) i destinació del desplegament |
| `config/production/hugo.toml` | `baseURL` de producció (ja correcte) |
| `servidor/contacte/envia.php` | Nou gestor del formulari de contacte |
| `themes/guiesbcn-elglobusvermell/layouts/contacte/list.html` | Formulari i avís de resultat |
| `themes/guiesbcn-elglobusvermell/assets/css/main.css` | Estils de l'avís (`.form-avis`) |
| `layouts/robots.txt` | `robots.txt` per entorn |
