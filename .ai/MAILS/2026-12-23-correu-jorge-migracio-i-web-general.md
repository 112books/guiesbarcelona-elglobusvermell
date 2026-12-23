**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Jorge Vitoria Rubio — jorge@vitrubio.net
**Còpia:** Joan Vitòria (El Globus Vermell)
**Assumpte:** El Globus Vermell: resum del que necessitem per tancar la migració de Guies i preparar la del web general
**Data esborrany:** 2026-12-23
**Enviat:** 2026-12-23 (per Joan, amb còpia a Joan Vitòria)
**Estat:** enviat — pendent de resposta

---

Bon dia, Jorge!

Et concretem en un sol correu tot el que necessitem de la teva banda, tant per acabar la migració de Guies de Barcelona com per començar a preparar la del web general d'El Globus Vermell. Vaig amb còpia a en Joan.

**1. Guies de Barcelona — producció imminent**

Reprenc el correu del 22/12. Ens falta només una cosa per poder fer el tall: poder executar `sudo` com a `tech`. Qualsevol d'aquestes quatre vies ens serveix (en ordre de comoditat per nosaltres):

1. Afegir `tech ALL=(ALL) NOPASSWD:ALL` a `/etc/sudoers.d/linuxbcn` (permisos `0440`).
2. Enviar-nos la contrasenya de `tech` per un canal segur.
3. Crear-nos un usuari nou amb la nostra clau pública (`joan@linuxbcn.com`, fingerprint MD5 `87:fd:58:6c:49:4e:ac:8e:7c:36:0a:ca:9f:ab:fb:7c`) i permisos de `sudo`.
4. Donar-nos les credencials d'administrador del panell de YunoHost (`panel.elglobusvermell.org`).

Si cap d'aquestes no et va bé, t'ho vam plantejar al correu del 22/12 i també podem tirar del mode rescat de Hetzner (el compte ja és d'El Globus Vermell i la nostra clau ja hi és donada d'alta): ho fem nosaltres en una franja tranquil·la i t'avisem abans. Només ens cal el teu «OK, endavant».

Un cop desbloquejats, la resta la fem nosaltres sense molestar-te més:

- Crearem un directori propi per al Hugo (p. ex. `/var/www/guiesbarcelona-hugo/`), **sense tocar en cap moment el WordPress de producció** (`/var/www/wordpress__3/`).
- Afegirem un bloc `location` per al subdomini a nginx apuntant al directori nou.
- Hi deixarem el gestor PHP del formulari de contacte (`/contacte/envia.php`), auditat per nosaltres i amb el seu fitxer de configuració.
- Farem una prova real d'enviament del formulari i de redireccions del WordPress antic (901 redireccions comprovades al build).

**2. Web general — `elglobusvermell.org`**

En paral·lel ja s'està preparant la renovació del web corporatiu d'El Globus Vermell (projecte a part, també Hugo). No corre pressa, però per planificar bé la migració ens aniria molt bé saber:

- En quin estat està ara `web2026.elglobusvermell.org` (app `my_webapp` de YunoHost) i si té alguna configuració o automatisme especial (crons, backups, redireccions, vhosts, correu transaccional, etc.).
- Si el web nou se servirà també des d'aquest mateix VPS (Hetzner CPX11 + volum) o si cal preveure un servidor nou.
- Quin és avui el document root del web viu d'`elglobusvermell.org` (el domini sense subdomini) i qui el serveix: YunoHost? nginx propi?
- Si hi ha una còpia recent del contingut del WordPress corporatiu (export o dump) que ens convingui reutilitzar, o si ho mirem nosaltres directament del servidor un cop tinguem `sudo`.

**Què et demanem**

Per tancar Guies: que ens diguis per quina de les vies del punt 1 anem (o que ens donis l'OK per fer-ho pel mode rescat).

Per al web general: una resposta breu al punt 2 quan tinguis cinc minuts; no corre pressa, però com més aviat tinguem la foto, millor podem planificar.

Gràcies per tot!

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Esborrany del 23/12/2026. Pendent del teu OK abans d'enviar.
- Si vols que separem el correu en dos (un per Guies i un per web general), avisa.
- Context tècnic complet del punt 1: `.ai/PLA-MIGRACIO-SERVIDOR.md` (§2.1 i §2.2).
- Context del punt 2: el projecte del web nou corporatiu viu al repo `elglobusvermell-web`.
