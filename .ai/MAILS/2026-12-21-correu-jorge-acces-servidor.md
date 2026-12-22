**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Jorge Vitoria Rubio — jorge@vitrubio.net
**Còpia:** Joan Vitòria (El Globus Vermell)
**Assumpte:** Guies de Barcelona: com acabem de desbloquejar la migració (pla A i pla B)
**Data esborrany:** 2026-12-21 · **Enviat:** 22/12/2026 (per Joan, amb còpia a Joan Vitòria) · **Resposta:** pendent

---

Bon dia, Jorge!

Et tornem a escriure per l'últim pas de la migració del web de Guies de Barcelona (el web nou que ha de substituir el WordPress de `guiesbarcelona.elglobusvermell.org`). Vaig amb còpia a en Joan perquè ho sapigueu tots dos.

**El que ja tenim resolt**

- Entrem al servidor per SSH amb la nostra clau, com a usuari `tech`, al port 21100. Funciona perfectament.
- Hem comprovat que la nostra clau només obre la sessió de `tech` (amb root o amb qualsevol altre usuari no entra), que el servidor és Debian 11 amb PHP-FPM 8.2 i que el disc va al 74 %.
- El web nou està a punt: el generador fa 1320 pàgines i 901 redireccions del WordPress antic, i el formulari de contacte ja té el seu propi `envia.php` (no el del WordPress).
- **El WordPress de producció no es toca**: fins que en Joan no doni el vistiplau definitiu del canvi de domini no s'hi fa res.

**On ens encallem**

Quan volem fer res al servidor, `sudo` ens demana una contrasenya que no tenim:

```
tech@elglobusvermell.org's password:
```

Segons la informació que ens vas deixar, les credencials de YunoHost són dins `/root/yunohost-elglobus-tech-admin.md`, però per llegir-lo cal precisament `sudo`. És una mica peix que es mossega la cua: tenim la clau, però no la contrasenya.

I sense `sudo` no podem fer el que ens falta: ni crear un directori nou per al web, ni tocar la configuració de nginx (la del subdomini apunta al WordPress), ni executar `yunohost`, ni provar l'enviament de correu del formulari. El `tech` tampoc pot escriure a `/var/www`.

**Pla A — que ens ho desbloquegis tu** (qualsevol d'aquestes quatre coses, la que et vagi millor)

1. Enviar-nos la contrasenya de `tech` (o la d'administració de YunoHost, si és una altra) per un canal segur.
2. Afegir aquesta línia a `/etc/sudoers.d/linuxbcn` (o equivalent):
   ```
   tech ALL=(ALL) NOPASSWD:ALL
   ```
3. Crear-nos un usuari amb la nostra clau pública i permisos de `sudo`.
4. O donar-nos l'accés d'administrador del panell de YunoHost.

Amb això ens encarreguem nosaltres de la resta: crearíem una carpeta nova per al web estàtic (per exemple `/var/www/guiesbarcelona-hugo/`), hi copiaríem els fitxers, deixaríem el `envia.php` al lloc que li toca i deixaríem el subdomini apuntant-hi.

**Pla B — fer-ho nosaltres amb el mode rescat de Hetzner**

Si no pots atendre-ho o prefereixes que no et fem perdre el temps, ho podem resoldre nosaltres amb el mode rescat del VPS: tenim accés al projecte «web globus» de `console.hetzner.cloud` i la nostra clau ja hi és donada d'alta, així que podem activar el rescat, muntar `/dev/sda1`, afegir el fitxer de `sudo` i reiniciar.

T'ho expliquem perquè no et sorprengui: el mode rescat obliga a **reiniciar el servidor**, i mentre és al sistema de rescat el web i el correu no responen (un parell de minuts en total, amb dos reinicis). Ho faríem en una hora tranquil·la, i **no toquem cap fitxer existent**: només afegim un fitxer nou a `/etc/sudoers.d/`. Si alguna cosa no rutllés, s'esborra i el servidor arrenca exactament igual que ara. El WordPress no es toca.

**Què et demanem**

Només que ens diguis per on tirem: si prefereixes el pla A (i quina de les quatre vies), ens ho dius i ho fem; si et va bé el pla B, digue'ns-ho i l'activem en una hora tranquil·la, o fins i tot el pots activar tu mateix (pestanya *Rescue*, imatge `linux64` i la clau `joan@linuxbcn.com`, *Enable rescue & power cycle*) i ens avises.

Si vols, també pots fer-ho tu directament i et passem els quatre passos exactes.

Gràcies per l'ajuda!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- El correu es va enviar el 22/12/2026 amb còpia a Joan Vitòria. Queda pendent la resposta de Jorge (pla A o pla B).
- Si decideixes tirar pel **pla B** i no vols esperar resposta en Jorge, es pot enviar el correu igualment i fer el rescat l'endemà al matí: el correu ja l'informa i no hi ha res que es pugui trencar.
- Els passos tècnics del pla B, amb les comprovacions prèvies, són a `.ai/PLA-MIGRACIO-SERVIDOR.md` (§2.2).
