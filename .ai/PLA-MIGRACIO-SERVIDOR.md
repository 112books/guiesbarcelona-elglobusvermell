# Pla de migració al servidor definitiu

**Data:** 23/12/2026 (migració feta) · **Estat:** el web nou ja es serveix des del VPS d'Hetzner al domini de producció. El WordPress antic queda desactivat però sencer, amb còpia de seguretat. Falta retirar-lo del tot quan el web nou porti uns dies funcionant.

**Documents relacionats:**
- `.ai/TALL-DOMINI.md` — kit del tall del domini (setembre de 2026; escenari A)
- `.ai/informe-desplegament-produccio-2026-10.md` — viabilitat i credencials (octubre de 2026)
- `.ai/auditoria-servidor.md` — inventari del servidor Hetzner (IP, ruta, YunoHost, backups)
- `.ai/MAPATGE-URLS.md` — redireccions del WordPress

---

## 1. On som (23/12/2026, nit — migració feta)

| Element | Estat |
|---|---|
| Web nova | Hugo, **servida des del VPS d'Hetzner** a `https://guiesbarcelona.elglobusvermell.org/` (Escenari B) |
| Domini | `guiesbarcelona.elglobusvermell.org` → `195.201.2.76` (Hetzner) → **web nou** (Hugo) des del 23/12 a les 22:04 |
| Directori web | `/var/www/guiesbarcelona-hugo/` (fitxers del build de producció; 353 MB) |
| Configuració nginx | `/etc/nginx/conf.d/guiesbarcelona.elglobusvermell.org.d/hugo.conf` (nou) · `wordpress__3.conf.desactivat` (el del WordPress, desactivat sense esborrar) |
| **Accés SSH** | ✅ entra amb la clau `~/.ssh/linuxbcn` com a usuari `tech` (vegeu § 2) |
| **`sudo` / root** | ✅ **desbloquejat el 23/12**: Jorge va deixar la contrasenya de `tech` a `/home/tech/joanlinux.txt` (i `tech` és al grup `sudo`) |
| Desplegament automàtic | ✅ el workflow `Deploy → Web (GitHub Pages + servidor)` construeix amb `--environment production` i puja el web al servidor per `rsync`. GitHub Pages queda com a previsualització (`staging`, noindex) |
| Formulari de contacte | ✅ `/var/www/guiesbarcelona-hugo/contacte/envia.php` (PHP 8.2), provat: el correu arriba a `info@elglobusvermell.org` |
| WordPress antic | Desactivat, **sencer** a `/var/www/wordpress__3/`. No s'esborra fins que el web nou porti uns dies funcionant |
| Còpia de seguretat | `/home/yunohost.backup/archives/pre-tall-guiesbarcelona-20261223.tar` (782 MB: fitxers + `db.sql`) i `/root/backups-20261223/wordpress__3-20261223.sql.gz` (6 MB) |

> El gestor del formulari viu a `servidor/contacte/envia.php`, **fora de `static/`**, perquè Hugo no el publiqui: a GitHub Pages es serviria com a text i el seu codi és cosa del servidor. El dia del desplegament cal copiar-lo a `<document root>/contacte/envia.php`, que és exactament on apunta l'`action` del formulari.

---

## 2. Com entrem al servidor (comprovat el 21/12/2026)

```bash
ssh -i ~/.ssh/linuxbcn -p 21100 tech@195.201.2.76
```

- Port SSH **21100**, només amb clau (`PasswordAuthentication no`) i **`PermitRootLogin no`**: no s'hi pot entrar com a root per SSH. Posar un «usuari root» no és la via.
- `tech` (uid 55897) és als grups `sudo` i `admins` de YunoHost: amb la seva contrasenya es fa `sudo su -` i s'entra al panell de YunoHost. Amb `sudo` tindríem el control complet del servidor.
- Dades del servidor: Debian 11, PHP CLI 7.4.33, PHP-FPM 8.2 per a l'app del WordPress, disc al 74 % (9,6 GB lliures).
- **Què falta**, qualsevol de les tres coses serveix:
  1. la contrasenya de `tech` (per fer `sudo`);
  2. que Jorge posi `tech ALL=(ALL) NOPASSWD:ALL` a `/etc/sudoers.d/`;
  3. un usuari nou amb la nostra clau pública i `sudo`.
- Per desplegar-hi el web caldrà també poder escriure en un directori del servidor. Avui el subdomini apunta a `/var/www/wordpress__3/`, que és del WordPress de producció i **no es toca**: caldrà una ruta nova (una app de YunoHost o un `location` nou) quan es faci el tall.

### 2.1 Què hem investigat per evitar molestar Jorge (21/12/2026)

| Via | Resultat |
|---|---|
| Panell de YunoHost (`panel.elglobusvermell.org`) | És una aplicació web (SPA) sense **terminal web**. `tech` hi és administrador, però per entrar-hi cal la seva contrasenya |
| App de terminal web (`httpsh`, sobre `ttyd`) | Existeix al catàleg de YunoHost, però instal·lar-la requereix `sudo` o el panell: no ens desbloqueja res |
| Escriure a `/var/www/my_webapp/www/` (app `my_webapp` de `web2026.elglobusvermell.org`) | **No**: `tech` ni tan sols pot llistar `/var/www`. `/var/www` és de root amb ACL |
| Escriure a `/var/www/wordpress__3/` | No, i a més és el WordPress de producció: **no es toca** |
| `sudo` | Demana contrasenya (`sudo -n -l` també). `/etc/sudoers.d` no és llegible per `tech` |
| Credencials que va deixar Jorge | Són dins `/root/yunohost-elglobus-tech-admin.md` i `/root/2026-10-28-elglobus-users-info.txt`: per llegir-los cal `sudo`. Peix que es mossega la cua |
| Consola VNC de Hetzner | Al panell del compte Hetzner, que encara és titularitat de Jorge |

**Conclusió:** amb l'accés actual (clau SSH com a `tech`, sense `sudo`) **es pot inspeccionar el servidor, però no s'hi pot desplegar res ni tocar nginx ni YunoHost**. El tall no es pot fer sense una d'aquestes tres coses: la contrasenya de `tech`, una línia a `/etc/sudoers.d/` o un usuari nou amb `sudo`.

### 2.2 Fer-ho nosaltres amb el compte de Hetzner (rescat) — sense Jorge

El compte de Hetzner ja és d'El Globus Vermell (traspàs fet) i **tenim accés al projecte «web globus» de `console.hetzner.cloud`** (Joan Vitòria ens va convidar; confirmat per Joan el 21/12). A més, **la nostra clau ja és donada d'alta al projecte**: `joan@linuxbcn.com`, fingerprint MD5 `87:fd:58:6c:49:4e:ac:8e:7c:36:0a:ca:9f:ab:fb:7c` (comprovat amb `ssh-keygen -E md5 -lf ~/.ssh/linuxbcn.pub`), que és la mateixa que obre la sessió de `tech`. No cal demanar res a ningú: **Hetzner Cloud té mode rescat** i hi podem posar la nostra pròpia clau.

1. Entrar a `console.hetzner.cloud` → projecte **web globus** → servidor `195.201.2.76` (pla CPX11).
2. Pestanya **Rescue** → *Enable rescue*: imatge `linux64` i la clau `joan@linuxbcn.com` (87:fd:58:…). No cal afegir cap clau: ja hi és.
3. Prémer *Enable rescue & power cycle*. **Mentre el servidor és al sistema de rescat, el web i el correu són fora**: el tall de servei és d'un parell de minuts (dos reinicis). Fer-ho en una hora tranquil·la.
4. `ssh -i ~/.ssh/linuxbcn root@195.201.2.76` (el sistema de rescat escolta al port 22; el 21100 és del sistema real).
5. Muntar el disc del sistema (`lsblk`, normalment `mount /dev/sda1 /mnt`) i fer una de les dues coses:
   - afegir `/mnt/etc/sudoers.d/linuxbcn` amb `tech ALL=(ALL) NOPASSWD:ALL` i permisos `0440`; o
   - `chroot /mnt passwd tech` per posar-li contrasenya.
6. Desactivar el rescat i reiniciar normalment.
7. Comprovar: `ssh -i ~/.ssh/linuxbcn -p 21100 tech@195.201.2.76 'sudo -n whoami'` → `root`.

Amb això quedem desbloquejats del tot i el correu a Jorge no cal.

**No cal correu a Jorge:** amb el projecte «web globus» i la nostra clau d'alta, el rescat es fa sol. El correu esborrany queda només com a últim recurs:

**Darrera solució (només si no tenim el compte de Hetzner a mà):** esborrany del correu a Jorge a `.ai/MAILS/2026-12-21-correu-jorge-acces-servidor.md` (demana la contrasenya de `tech`, o sudo sense contrasenya, o un usuari amb la nostra clau).

---

## 3. Bloquejadors

| # | Què | Qui | Estat |
|---|---|---|---|
| 1 | `sudo` al servidor: **correu enviat a Jorge el 22/12** amb còpia a Joan Vitòria, amb dos plans (A: que ens ho desbloquegi ell; B: mode rescat de Hetzner, §2.2) | Jorge / LinuxBCN | 🟡 esperant resposta |
| 2 | Un directori del servidor per al web nou, diferent del WordPress de producció | LinuxBCN, amb `sudo` | 🔴 es fa quan tinguem root |
| 3 | Escollir escenari (A o B, vegeu § 4) i el moment del tall | Joan / Xavi | 🔴 pendent |
| 4 | DNS d'`elglobusvermell.org`: el panell de joker.com el té Joan (només cal si es tria l'escenari A) | Joan | 🟡 quan calgui |
| 5 | Confirmar que el servidor envia correu (`mail()` o SMTP) | LinuxBCN, quan hi hagi `sudo` | 🔴 pendent |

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

### 5.1 Test funcional del `mail()` després de desplegar `envia.php`

Un cop desplegat `envia.php` al servidor nou (usuari `tech`, port SSH 21100), comprovar que el formulari envia correus de veritat:

```bash
# Enviament de prova:
curl -X POST https://guiesbarcelona.elglobusvermell.org/contacte/envia.php \
  -d "nom=Test migració" \
  -d "email=linuxbcn@gmail.com" \
  -d "missatge=Prova mail() post-migració"

# Verificar que ha sortit del servidor:
ssh -p 21100 tech@<host-hetzner> 'sudo tail -50 /var/log/mail.log | grep elglobusvermell'

# Verificar que ha arribat: mirar bustia de linuxbcn@gmail.com.
```

Si el correu no arriba o el `mail.log` registra un error, revisar la configuració de Postfix/sendmail del servidor abans de considerar la migració del formulari acabada.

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