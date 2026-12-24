---
títol: Handoff de la sessió del 23/12/2026 (nit)
data: 2026-12-23
autor: Joan (LinuxBCN) amb Claude Opus 4.7
estat: actiu
---

# Handoff — 23/12/2026, nit

## Què ha passat avui, en dues línies

El web nou és **a producció**: `guiesbarcelona.elglobusvermell.org` serveix Hugo des del VPS d'Hetzner des de les 22:04. El WordPress antic queda desactivat (no esborrat) i amb còpia de seguretat.

## Estat dels servidors i del correu

- **Producció:** `/var/www/guiesbarcelona-hugo/` (VPS 195.201.2.76, port SSH 21100, usuari `tech`). nginx: `/etc/nginx/conf.d/guiesbarcelona.elglobusvermell.org.d/hugo.conf` (nou) i `wordpress__3.conf.desactivat`.
- **Desplegament:** automàtic. Push a `main` → `Deploy → Web (GitHub Pages + servidor)`: build staging → GitHub Pages (previsualització) + build production → rsync al VPS. Secrets: `SSH_HOST`, `SSH_USER`, `SSH_PATH`, `SSH_PORT`, `SSH_KEY` (clau pròpia de desplegament, donada d'alta amb `restrict` a `tech`).
- **Formulari:** `/var/www/guiesbarcelona-hugo/contacte/envia.php` (PHP 8.2, pool `www`). Provat: el correu arriba a `info@elglobusvermell.org` i a les còpies de Gmail.
- **Còpies de seguretat:** `/home/yunohost.backup/archives/pre-tall-guiesbarcelona-20261223.tar` (782 MB, fitxers + db.sql) i `/root/backups-20261223/wordpress__3-20261223.sql.gz`.
- **Entrega a El Globus:** `/var/www/entrega-wordpress-20261223/` (base de dades 6 MB + fitxers 600 MB) servida amb token a `/entrega-wp-7f3k9q2m/` (location a `hugo.conf`). **PENDENT: esborrar-lo quan ho hagin descarregat.**
- **Memòria del servidor:** es va desactivar el pool de PHP-FPM `wordpress__3` (8 processos fixos, ~700 MB) i el rsync ara va sense `-z` i amb `--max-alloc=256M`, perquè el primer desplegament va provocar un OOM que va matar MariaDB.

## Decisiones pendents de resposta

1. **Xavi (correu de migració, ESBORRANY LLEST, PENDENT D'ENVIAR):** `.ai/MAILS/2026-12-23-correu-equip-migracio-i-protocol.md`. Inclou l'informe de migració, el protocol d'edició (CMS → GitHub → desplegament automàtic), el tancament de fase, el futur del servidor i l'enllaç de descàrrega del WordPress per desar.
2. **Mar:** resposta enviada (color, app mòbil, portades, carrusel, peu). Queden obertes dues preguntes: si vol treure la negreta de «LinuxBCN.com» i si vol la segona columna del peu arrambada a la dreta.
3. **Xavi (àudio a la Presentació):** preguntat al mateix correu de resposta a la Mar.
4. **Jorge:** resposta enviada.

## Pendent (afegit el 24/12)

- **Pregunta per a El Globus després de les festes (anotada al tauler, decisió oberta):** l'enllaç de l'adreça de les fitxes obre Google Maps (`maps.google.com`), tot i que la resta dels mapes del web no són de Google (Leaflet + OpenStreetMap + Stadia Maps). En Xavi va triar Google Maps el 28/8 i va trobar bé tenir dos botons, però ho volem confirmar amb el personal. També hi ha un bug: l'enllaç fa servir el text de l'adreça i es pot resoldre malament des de fora de Barcelona (s'hauria de fer servir `lat,long`).
- Fet el 24/12: fora la nota del setembre de /instal-la-al-mobil/ (deia que el web vivia a 112books.github.io); peu «Tornar al web» i pàgina indexable.
- Fet el 24/12: els retocs de la Mar (crèdits, presentació, mapa, plànols-guia, arquitectes, contacte) i el peu responsiu; estadístiques per any i amb títols.

## Pendent

- Enviar el correu de migració (queda per a quan ho hàgim acabat tot).
- Esborrar l'enllaç temporal del WordPress (`/entrega-wp-7f3k9q2m/`) i el WordPress del servidor, quan El Globus confirmi que ho ha desat.
- Decidir amb El Globus el futur del servidor (Debian 11 sense suport, 2 GB de RAM) i el correu. Proposta: servidor nou (opció recomanada) o només estàtic + formulari.
- Repassar amb lupa els punts oberts del tauler (9 decisions, 11 cognoms dubtosos, 119 noms orfe...).
- Article per a linuxbcn.com: **publicat** el 24/12 — «Guies de Barcelona: de WordPress a Hugo Server», en català (https://linuxbcn.com/ca/projectes/guies-barcelona/) i en anglès (https://linuxbcn.com/en/projectes/guies-barcelona/). L'esborrany és a `.ai/ARTICLES/2026-12-guies-de-barcelona-article.md`.

## Fitxers importants d'avui

- `.ai/PLA-MIGRACIO-SERVIDOR.md` (actualitzat: migració feta)
- `.ai/MAILS/2026-12-23-correu-equip-migracio-i-protocol.md` (per enviar)
- `.ai/MAILS/2026-12-23-correu-mar-respostes.md` (enviat)
- `.ai/MAILS/2026-12-23-correu-jorge-resposta.md` (enviat)
- `.ai/ARTICLES/2026-12-guies-de-barcelona-article.md`
