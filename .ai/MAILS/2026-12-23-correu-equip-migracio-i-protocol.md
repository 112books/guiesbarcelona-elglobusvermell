**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Xavi Ruiz, Mar Balcells, Joan Vitoria
**Assumpte:** El web nou ja és a producció: informe de la migració i com treballarem a partir d'ara
**Data esborrany:** 2026-12-23 (nit)
**Enviat:** pendent OK Joan

---

Hola,

Avui a les 22:04 el web nou de Guies de Barcelona ha passat a servir-se a la seva adreça de sempre, **https://guiesbarcelona.elglobusvermell.org/**. El WordPress antic ja no és a producció. Us explico què s'ha fet, què canvia per a vosaltres i què hi ha pendent.

## 1. Informe de la migració

**Què hi ha ara mateix a l'aire**

- El web nou (Hugo), amb les 1.055 adreces del mapa del lloc: 654 fitxes d'edifici, 334 d'arquitectes, 13 plànols-guia, temes, Presentació, En paper, Crèdits, Llicència i les pàgines legals.
- El formulari de contacte, amb el gestor nou que vam auditar. Provat de debò: el missatge arriba a `info@elglobusvermell.org` i, per les redireccions que teniu, també a les bústies de Gmail.
- Les 901 adreces del WordPress antic redirigeixen a l'adreça nova que els correspon, i les que no tenen equivalent porten a la portada.
- El certificat de seguretat (https) és el mateix que ja hi havia i continua funcionant.
- El web és més lleuger: les fotos es redueixen soles en publicar (màxim 1.600 px d'ample i 400 KB) i a la web publicada no n'hi ha cap que passi d'aquests 400 KB.

**Com s'ha fet**

- El web viu al servidor d'Hetzner que ja teníeu (el mateix que servia el WordPress), en una carpeta nova: `/var/www/guiesbarcelona-hugo/`. No s'hi ha tocat cap fitxer del WordPress.
- Del WordPress antic només se n'ha desactivat la configuració del servidor. Els fitxers i la base de dades són allà mateix, sencers.
- **Abans de tocar res** vam fer una còpia de seguretat del WordPress (fitxers i base de dades, 782 MB), i una segona còpia de la base de dades a part. Si mai calgués, es torna enrere en dos minuts: es reactiva el WordPress i torna a estar com estava.
- El domini no s'ha tocat: ja apuntava a aquest servidor.

**Dues incidències que vam tenir i vam resoldre el mateix vespre** (ho explico perquè ho tingueu sabut, no perquè us hàgiu de preocupar):

1. El primer desplegament automàtic va fer caure el servidor uns instants per falta de memòria: aquest servidor té 2 GB de RAM i l'ordre que copiava els fitxers, comprimint-los, en demanava 250 MB. Vam aturar el WordPress que quedava actiu (ja no calia) i ho vam deixar espaiat; també he ajustat la manera de copiar perquè no pugui tornar a passar.
2. A conseqüència d'això, durant uns minuts l'aspecte del web es va veure descosit (els estils no carregaven en algunes pàgines). Es va arreglar de seguida i ara està bé: ho he comprovat pàgina a pàgina.

**Què he comprovat abans de donar-ho per bo**

- 67 pàgines a l'atzar de les 1.055 del mapa del lloc: totes responen bé.
- La portada, el mapa (653 punts), En paper, una fitxa d'edifici, una pàgina de plànol-guia, el 404 i el formulari: tot bé i sense errors.
- Els estils i les tipografies carreguen a tot arreu.

## 2. Com treballarem a partir d'ara

Això és l'important. **Canvia poc per a vosaltres, però convé que quedi clar.**

**Qui edita el contingut**

Les fitxes, els plànols-guia i les pàgines s'editen exactament com fins ara: des de l'editor, entrant a **https://guiesbarcelona.elglobusvermell.org/admin/** i triant «Editor de continguts». Fas servir el teu compte de GitHub amb el token personal, com ja tens configurat.

La guia pas a pas és aquí: **https://guiesbarcelona.elglobusvermell.org/admin/guia/**

**Què passa quan deseu una fitxa**

1. Deseu. L'editor desa el canvi al repositori del web, que és a GitHub (el mateix que ja fem servir des de l'estiu).
2. Tot seguit, sol, en uns **dos minuts**, el web es torna a construir i es publica sol a l'adreça de sempre.
3. No heu de prémer cap botó de «publicar» ni avisar ningú: desar és publicar.

**Qui fa el desplegament**

El desplegament el fa una màquina (GitHub Actions), no una persona. Cada canvi que es desa passa una comprovació d'accessibilitat automàtica i, si passa, es publica. Si alguna cosa fallés, el web es queda com estava: no hi ha manera de deixar mig web penjat.

**Què no heu de fer**

- No cal entrar mai al servidor d'Hetzner ni mirar cap carpeta: el contingut no viu allà, viu a GitHub.
- No cal tocar cap configuració de domini ni de correu.

**Si necessiteu un canvi que no és de contingut** (un estil, una disposició, una cosa que es veu malament), ho dius a LinuxBCN i ho fem nosaltres: el disseny viu al mateix repositori.

**Les adreces**

L'adreça del web no canvia. Les adreces de les fitxes són les mateixes que ja veies. Si algú ha desat una adreça del WordPress antic, també funciona.

## 3. Tancament d'aquesta primera fase

Amb això es tanca la primera fase del projecte (la del web, el mapa i els continguts). Us proposo fer-ho així:

- **Ara, abans de festes:** fem un repàs ràpid dels aspectes que podrien ser més visibles, i ens assegurem que no hi hagi cap error gros. Ja està fet el que tocava avui i no hi ha res trencat.
- **A la tornada, la segona setmana de gener:** repassem amb lupa el que queda obert, que ja és tot detall. Al tauler de revisió ho teniu tot: **https://guiesbarcelona.elglobusvermell.org/admin/revisio/**
- **El que queda obert, resumit:** (a) les decisions que us vam passar per correu — portada sencera o retallada, contrast de colors i on enllacem la guia de l'app al mòbil; (b) els cognoms de 39 arquitectes que es poden omplir sols i 11 que voldria que mirés en Xavi; (c) 119 noms d'arquitecte que surten a les fitxes escrits d'una manera que no casen amb cap fitxa (82 es poden resoldre sols); (d) unes poques fitxes amb algun camp buit.

## 4. El futur del servidor

Això sí que us ho vull plantejar amb claredat, perquè no és cosa de poc: **el servidor on viu el web és vell i s'ha de decidir què en fem.**

**Com està ara:** és un VPS d'Hetzner (pla CPX11) amb Debian 11, que ja ha quedat sense suport, la versió del PHP és antiga, gestionat per YunoHost, amb 2 GB de memòria i sense espai d'intercanvi. Avui mateix n'hem vist el límit: ha hagut de matar un procés per falta de memòria. A més, en Jorge ens ha dit clarament que ja no hi fa de sysadmin (i ho entenc: fa anys que el servidor és vostre i no de Virtubio).

**El que us propose.** Tres opcions, de la que recomanaria a la més senzilla:

1. **Servidor nou, net i actualitzat** (recomanada). Un VPS del mateix proveïdor amb Debian 13, 4 GB de memòria. El web hi passa tal com està, s'hi tarda una tarda, i no depèn de ningú que no siguem nosaltres. Cost: uns quants euros al mes, els mateixos que ara.
2. **Deixar-ho només a un allotjament estàtic.** El web és estàtic (no té base de dades), o sigui que es podria servir des de GitHub, com la previsualització. Només caldria un lloc petit per al formulari de contacte i el correu. Encara més barat i menys manteniment.
3. **Aprofitar el servidor actual.** No ho aconsellaria: és la causa dels dos ensurts d'avui, i no té suport de seguretat.

A més a més, hi ha el **correu**: ara viu al mateix servidor i tot arriba copiat a Gmail. Quan decidim què fem amb el servidor, s'ha de decidir també on va el correu.

**Què us demano:** que ho parlem a la tornada, un cop de telèfon o una trucada n'hi ha prou. Nosaltres us preparen un petit informe amb números i terminis perquè decidiu.

## 5. Repàs d'abans de festes

Fet i comprovat avui: el que heu de fer servir funciona i no hi ha res trencat. Us amb una recomanació: si us trobeu alguna cosa estranya aquests dies, no ho arregleu per la vostra banda, escriu-nos-ho i ho mirem tots dos.

I amb això **tancar l'any i passar les festes.** A la tornada ho repassem amb calma.

**Una cosa que necessitem de vosaltres abans d'esborrar el WordPress antic del servidor:** us hem deixat una còpia dels fitxers i de la base de dades perquè la deseu vosaltres. Són dos fitxers i els podeu descarregar aquí (l'enllaç és temporal i s'esborrarà d'aquí uns dies):

- Base de dades: https://guiesbarcelona.elglobusvermell.org/entrega-wp-7f3k9q2m/guiesbarcelona-wordpress-bbdd-20261223.sql.gz (6 MB)
- Fitxers: https://guiesbarcelona.elglobusvermell.org/entrega-wp-7f3k9q2m/guiesbarcelona-wordpress-fitxers-20261223.tar.gz (600 MB)

Quan ens confirmeu que els heu desat, esborrem el WordPress del servidor. (De moment no s'ha esborrat res.)

Gràcies per la feina i per l'any de feina que portem junts!

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Esborrany del 23/12/2026 (nit). Pendent del teu OK abans d'enviar.
- Correu nou (no és resposta a cap fil): és un tema nou, l'informe de la migració. Si vols respectar la regla del fil únic amb en Xavi, es pot enviar com a resposta al darrer correu del fil «Resum del que s'ha fet aquests dies...», però em sembla que aquí el tema és prou diferent i ho hem de poder anunciar com a cosa nova.
- Dades verificades avui: 1.055 URLs al sitemap; 67 comprovades a l'atzar, totes 200; 653 punts al mapa; formulari provat de debò (arriba a info@ i a les còpies de Gmail); /admin/estadistiques/ estrenat.
- Còpia del WordPress per a ells: fitxers a /var/www/entrega-wordpress-20261223 (600 MB) + base de dades (6 MB), servits per l'enllaç temporal amb token /entrega-wp-7f3k9q2m/ (location afegida a hugo.conf). **Quan ho hagin descarregat o passats uns dies: esborrar el location del nginx i la carpeta.**
- Complement antic: la còpia de seguretat de YunoHost continua sent a /home/yunohost.backup/archives/pre-tall-guiesbarcelona-20261223.tar.
