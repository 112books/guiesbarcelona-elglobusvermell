**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Jorge Vitoria (Virtubio)
**Còpia:** Joan Vitoria
**Assumpte:** Re: Guies de Barcelona — producció imminent i web general
**Data esborrany:** 2026-12-23 (nit)
**Enviat:** 2026-12-23 (nit), amb còpia a Joan Vitoria

---

Hola, Jorge!

Perfecte, amb el que ens has deixat ja hem pogut fer el tall. **Gràcies per la pressa i per la resposta.**

**Guies de Barcelona: fet**

- La contrasenya de `tech` era a `joanlinux.txt`; hem entrat i el `sudo` funciona.
- El tall és fet: **guiesbarcelona.elglobusvermell.org ja serveix el web nou** (Hugo) des de `/var/www/guiesbarcelona-hugo/`. La configuració nginx del WordPress queda desactivada (no esborrada).
- Abans de tocar res vam fer la còpia de seguretat del WordPress (`pre-tall-guiesbarcelona-20261223`, 782 MB, amb els fitxers i la base de dades) i una segona còpia de la base de dades a part.
- El formulari de contacte nou està provat i envia: arriba a `info@elglobusvermell.org` i, per les redireccions, a les bústies de Gmail.
- No s'ha tocat ni el domini ni el DNS (ja apuntaven aquí).

**El servidor: el veiem com tu**

Tens tota la raó. Avui mateix ho hem vist en directe: el VPS va patir una caiguda de memòria (2 GB sense swap) i va matar MariaDB; vam haver d'aturar el PHP del WordPress per fer-hi lloc. Debian 11 ja no té suport i el PHP és antic. **Nosaltres ho veiem igual: això s'ha de tancar o canviar.**

De moment no t'ho demanarem res més: li explicarem a El Globus amb números i terminis (servidor nou, o servir el web només d'allotjament estàtic, i on va el correu) i ho decidiran ells. Quan ho tinguin decidit, si cal una mà teva, t'ho direm amb temps.

**Les teves respostes, apuntades**

- `web2026.elglobusvermell.org`: entesos, es pot esborrar. Ho proposarem a El Globus abans de tocar-ho.
- El document root d'`elglobusvermell.org` (el web corporatiu): ja ho hem vist, el serveix YunoHost/nginx amb l'app `wordpress__2`. Ens ho mirarem nosaltres quan fem el web nou.
- Les còpies: hem vist les dues (`elglobusvermell_wordpress`, de 12,4 GB, i `guiesbarcelona_wordpress`). Ens serveixen. La del web corporatiu la farem servir nosaltres quan comencem la renovació.
- El correu: entesos que tot està copiat a Gmail per les redireccions. No cal salvar res.

**Una cosa pràctica**, per si algun dia cal: hem deixat una clau d'SSH pròpia per als desplegaments automàtics (amb l'opció `restrict`, sense accés a res més que executa ordres) i hem donat accés a `tech` per rsync a la carpeta del web. Res que afecti el que tu gestionaves.

Gràcies per tot, Jorge. I gaudeix del viatge en bici!

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Resposta al correu d'en Jorge del 23/12 (que ens deixava la contrasenya de tech a joanlinux.txt).
- No demanar-li res més: ell ha dit explícitament que no vol fer més de sysadmin. El correu li ho reconeix i li diu que ho parlarem amb El Globus.
- Pendent de decidir amb El Globus (no amb Jorge): el futur del servidor, el correu i l'app web2026.
