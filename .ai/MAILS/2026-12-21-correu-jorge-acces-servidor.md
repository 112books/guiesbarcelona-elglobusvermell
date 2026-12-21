**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Jorge Vitoria Rubio — jorge@vitrubio.net
**Assumpte:** Accés al servidor per preparar el web nou de Guies de Barcelona (sudo com a tech)
**Data esborrany:** 2026-12-21

---

Bon dia, Jorge!

Et tornem a escriure perquè ara sí que tenim l'últim pas de la migració del web de Guies de Barcelona (el Hugo que substitueix el WordPress de `guiesbarcelona.elglobusvermell.org`) a tocar.

**El que ja tenim resolt**

- Entrem al servidor per SSH amb la nostra clau, com a usuari `tech`, al port 21100. Funciona perfectament.
- Hem comprovat que la nostra clau només obre la sessió de `tech` (amb root o amb qualsevol altre usuari no entra), que el servidor és Debian 11 amb PHP-FPM 8.2 i que el disc va al 74 %.
- El web nou és a punt: el generador produeix 1320 pàgines i 901 redireccions del WordPress antic, i el formulari de contacte ja té el seu propi `envia.php` (no el del WordPress).
- El pla complet és al nostre costat, i el WordPress de producció no es toca fins a l'últim moment.

**On ens encallem**

Quan volem fer res al servidor, `sudo` ens demana una contrasenya que no tenim:

```
tech@elglobusvermell.org's password:
```

Segons la informació que ens vas deixar, les credencials de YunoHost són dins `/root/yunohost-elglobus-tech-admin.md`, però per llegir-lo cal precisament `sudo`. És una mica peix que es mossega la cua: tenim la clau, però no la contrasenya.

I sense `sudo` no podem fer el que ens falta: ni crear un directori nou per al web, ni tocar la configuració de nginx (la del subdomini apunta al WordPress), ni executar `yunohost`, ni provar l'enviament de correu del formulari. El `tech` tampoc pot escriure a `/var/www`.

**Què ens aniria perfecte** (qualsevol d'aquestes tres coses, la que et sigui més còmoda)

1. Enviar-nos la contrasenya de `tech` (o la d'administració de YunoHost, si és una altra) per un canal segur, o
2. Afegir aquesta línia a `/etc/sudoers.d/linuxbcn` (o equivalent):
   ```
   tech ALL=(ALL) NOPASSWD:ALL
   ```
3. O crear-nos un usuari amb la nostra clau pública i permisos de `sudo`.

Si et va més bé donar-nos només l'accés al panell de YunoHost (l'usuari i la contrasenya d'administració que tens a la nota de `/root`), amb això també en tindríem prou per començar.

Amb això ja ens encarreguem nosaltres de tot: crearíem una carpeta nova per al web estàtic (per exemple `/var/www/guiesbarcelona-hugo/`), hi copiaríem els fitxers, deixaríem el `envia.php` al lloc que li toca i deixaríem el subdomini apuntant-hi, **sense tocar el WordPress** fins que en Joan doni el vistiplau definitiu del canvi de domini.

Si ho prefereixes, també pots fer-ho tu directament i et passem els quatre passos exactes; però com que és poca estona i preferim no fer-te perdre el temps, amb el `sudo` ens en sortim sols.

Gràcies per l'ajuda!

Joan (LinuxBCN)
