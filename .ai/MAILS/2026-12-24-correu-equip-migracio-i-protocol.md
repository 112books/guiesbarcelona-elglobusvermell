**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Xavi Ruiz, Mar Balcells, Joan Vitoria
**Assumpte:** El web nou ja és a producció: què canvia per a vosaltres
**Data esborrany:** 2026-12-24
**Enviat:** pendent OK Joan

---

Hola,

El web nou ja és a l'adreça de sempre: **https://guiesbarcelona.elglobusvermell.org/**. El WordPress antic ja no hi és. Vaig al gra: primer què canvia per treballar, després on és cada cosa, i al final l'informe, el servidor i el calendari.

## El que canvia per treballar-hi (resum)

- **Per editar, res de nou.** Entreu a **https://guiesbarcelona.elglobusvermell.org/admin/**, trieu «Editor de continguts» i editeu com sempre. La guia és la mateixa: **https://guiesbarcelona.elglobusvermell.org/admin/guia/**.
- **Desar és publicar.** Quan deseu una fitxa, en uns **dos minuts** el canvi és al web. No hi ha cap botó de publicar ni cal avisar ningú.
- **El WordPress desapareix.** Si algú tenia desada l'adreça del panell antic (/wp-admin), ja no hi és: tot passa per /admin/.
- **El que no és contingut, millor que ho digueu.** Si voleu un canvi d'estil, de disseny o de disposició, escriviu-nos-ho: ho toquem nosaltres.

## On és cada cosa

Tot surt del mateix lloc: **https://guiesbarcelona.elglobusvermell.org/admin/**. Targetes que hi trobareu:

| Per a què | Enllaç directe |
|---|---|
| Editar fitxes, plànols, pàgines i arquitectes | https://guiesbarcelona.elglobusvermell.org/admin/cms/ |
| Guia de l'editor (pas a pas, amb captures) | https://guiesbarcelona.elglobusvermell.org/admin/guia/ |
| Tauler de revisió (tasques fetes i decisions obertes) | https://guiesbarcelona.elglobusvermell.org/admin/revisio/ |
| Estadístiques d'ús (visites, pàgines, dispositius) | https://guiesbarcelona.elglobusvermell.org/admin/estadistiques/ |
| Qui pot editar (gestió d'usuaris, es fa des de GitHub) | https://github.com/112books/guiesbarcelona-elglobusvermell/settings/access |
| Guia de gestió d'usuaris (com convidar algú, quin rol) | https://guiesbarcelona.elglobusvermell.org/admin/guia-usuaris/ |
| Guia per instal·lar el web al mòbil (es pot compartir) | https://guiesbarcelona.elglobusvermell.org/instal-la-al-mobil/ |

**Les estadístiques** ara es poden mirar per dia, setmana, mes, trimestre, any o tot el període, amb els títols de les pàgines i un resum que explica el que diuen les dades. Les dades són de GoatCounter, la nostra eina privada (sense galetes de publicitat).

## Què passa quan deseu una fitxa

1. Deseu l'editor. El canvi queda desat al repositori del web, que és a GitHub (el mateix que fem servir des de l'estiu).
2. Tot seguit, tot sol, el web es torna a construir i es publica. Tarda uns dos minuts.
3. Abans de publicar-se passa una comprovació automàtica d'accessibilitat. Si alguna cosa falla, el web es queda com estava: no es pot deixar mig web penjat.

El desplegament el fa una màquina (GitHub Actions), no una persona. No cal entrar mai al servidor ni tocar cap configuració de domini ni de correu.

## Què passa amb staging

La previsualització continua viva: **https://112books.github.io/guiesbarcelona-elglobusvermell/**.

- És el mateix web, amb el mateix contingut (la mateixa branca), però es construeix **sense indexar** i amb l'accés tancat als cercadors. Serveix per mirar les coses abans que ningú.
- El web públic ja és l'altre: https://guiesbarcelona.elglobusvermell.org/. Per compartir amb algú de fora, feu servir sempre aquest.
- Les pàgines d'administració les teniu als dos llocs; si teníeu desat el tauler de revisió de la previsualització, ara també el teniu a l'adreça pública.
- No heu de fer res per mantenir-ho: es desplega sol amb cada canvi.

## Resum de la migració

- El web s'ha instal·lat en una carpeta nova del servidor (/var/www/guiesbarcelona-hugo/). No s'hi ha tocat cap fitxer del WordPress.
- Del WordPress només se n'ha desactivat la configuració: és sencer allotjat al servidor.
- **Abans de tocar res** vam fer una còpia de seguretat del WordPress (fitxers i base de dades) i una segona còpia de la base de dades. Si mai calgués, es torna enrere en dos minuts.
- El formulari de contacte és nou i està provat: el missatge arriba a info@elglobusvermell.org i, per les redireccions, també a les bústies de Gmail.
- Les **901 adreces** del WordPress antic redirigeixen a l'adreça nova que els toca.
- Les fotos es redueixen soles en publicar (màxim 1.600 px d'ample i 400 KB): pugeu-les com les tingueu.
- El domini i el certificat de seguretat no s'han tocat.
- Comprovació abans de donar-ho per bo: 67 pàgines a l'atzar de les 1.055 que té el web, totes responen bé; el mapa amb els 653 punts; el 404; el formulari.

## El servidor: cal decidir-ho a la tornada

El servidor on viu el web és vell: Debian 11 (ja sense suport), PHP antic, 2 GB de memòria i sense espai d'intercanvi. Avui mateix n'hem vist el límit: ha hagut de matar un procés per falta de memòria (ho vam resoldre el mateix vespre). A més, en Jorge ens ha dit que ja no hi fa de sysadmin. Us proposarem un parell de camins amb números i terminis perquè decidiu: servidor nou actualitzat, o servir el web només d'allotjament estàtic. No és urgent per a aquesta setmana, però sí per al primer trimestre.

## La còpia del WordPress, per desar-lo

Us hem deixat els dos fitxers perquè els deseu vosaltres (l'enllaç és temporal i l'esborrarem d'aquí uns dies). Quan ens ho confirmeu, esborrem el WordPress del servidor; de moment no s'ha esborrat res.

- Base de dades (6 MB): https://guiesbarcelona.elglobusvermell.org/entrega-wp-7f3k9q2m/guiesbarcelona-wordpress-bbdd-20261223.sql.gz
- Fitxers (600 MB): https://guiesbarcelona.elglobusvermell.org/entrega-wp-7f3k9q2m/guiesbarcelona-wordpress-fitxers-20261223.tar.gz

## Properes passes

- **Ara:** si trobeu res estrany, escriviu-nos-ho i ho mirem. No cal que arregleu res per la vostra banda.
- **A la tornada (segona setmana de gener):** repàs amb lupa dels punts oberts, que ja són de detall, i decisió sobre el servidor. Ho teniu tot al tauler de revisió.
- **Amb això, tancar l'any i gaudir de les festes.** La feina feta aquests mesos és bona i el web ja hi és.

Gràcies i bones festes!

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Esborrany del 24/12. Pendent del teu OK.
- Correu nou (no és resposta a cap fil): tema nou, la posada en producció. Si vols respectar la regla del fil únic amb Xavi, es pot respondre al fil «Resum del que s'ha fet aquests dies...».
- Substitueix el correu del 23/12 (.ai/MAILS/2026-12-23-correu-equip-migracio-i-protocol.md): aquest és més digerible, amb les adreces al davant i una secció explícita de staging.
- Dades comprovades: tots els enllaços de la taula responen 200; staging és 200 amb noindex i robots.txt amb Disallow: /; el formulari envia; 901 redireccions; 1.055 URLs al web.
- Quan ho hagin descarregat: esborrar l'enllaç temporal /entrega-wp-7f3k9q2m/ (location a hugo.conf i carpeta /var/www/entrega-wordpress-20261223).
