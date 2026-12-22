# Auditoria final del web — resum

**Guies de Barcelona d'El Globus Vermell** · 22 de desembre de 2026

---

## Què és aquest document

Abans de posar el web al seu domini definitiu, hem passat una auditoria completa a tot el que hi ha publicat. Aquest document és el **resum**; a continuació hi ha els **quatre informes sencers** (enllaços i redireccions, accessibilitat, seguretat i cercadors), amb les xifres i les comprovacions de cadascun.

L'hem feta mirant el web tal com es publicarà, no una maqueta: 1.018 pàgines, 659 fitxes, 13 plànols-guia i 274 arquitectes.

## El web, en xifres

- **1.018** pàgines reals i **906** redireccions de les adreces antigues del WordPress.
- **35.568** enllaços i recursos comprovats: **cap de trencat**.
- **0** redireccions que portin a un lloc que no existeixi.
- **15 de 15** pàgines de mostra passen la prova d'accessibilitat automàtica (WCAG 2.1 AA).
- **0** secrets o contrasenyes al codi del web.
- **1.011** adreces al mapa del lloc, i totes existeixen.

## Què està bé

- Les adreces antigues del WordPress tenen totes el seu destí: qui arribi des d'un cercador o des d'un enllaç vell, hi arriba.
- L'accessibilitat automàtica passa: totes les imatges porten text alternatiu, no hi ha enllaços genèrics del tipus «aquí», el formulari de contacte té les etiquetes i els avisos ben posats i el web es pot fer servir amb el teclat a la majoria de llocs.
- La seguretat de base està bé: no hi ha cap clau ni contrasenya al repositori, el formulari neteja el que s'hi envia, i no hi ha cap galeta ni cap recurs de tercers que no controlem.
- Els cercadors: cada pàgina diu a quin domini és, i les dades estructurades que hi ha són correctes.

## Què hem arreglat aquest mateix dia

- **Cada fitxa porta la seva pròpia descripció als cercadors.** Abans, 976 de les 1.007 pàgines en sortien amb la mateixa frase genèrica i la descripció que havíem escrit per a 293 fitxes no arribava mai a Google.
- **8 enllaços trencats** (quatre fitxes amb la web sense «https» i dos enllaços d'arquitecte mal escrits) i **4 adreces antigues d'arquitecte** que donaven error.
- **El mapa té títol**, la **pàgina 404** ja és en català i no s'indexa, i la pàgina de contacte té l'estructura corregida.
- **Una contrasenya** que havia quedat escrita en un document intern (no protegia res) s'ha retirat.
- **Les eines internes del web** (estadístiques, galeria de fotos, guies de treball) ja **no són públiques**: s'han tret de la part del web que veu tothom.

## Què queda pendent

**Una decisió vostra: el contrast de la paleta de colors.**

El text blanc sobre el color de cada plànol es llegeix bé en la majoria de colors, però en **9 dels 17** no arriba al mínim que demana la norma (4,5 a 1), i passa a les etiquetes de les fitxes i als botons del filtre del mapa quan estan actius. Com que els colors són la vostra paleta oficial, no els hem tocat. Proposem la solució, per ordre de preferència:

1. **Enfosquir una mica el fons només quan hi ha text a sobre** (recomanat). El color oficial queda igual al mapa, als pins i a les portades; només s'enfosqueix la fons de les etiquetes i dels botons activats, tant com calgui perquè el text blanc es llegeixi.
2. **Text fosc en els colors clars** (groc, taronja, verd clar) i text blanc a la resta.
3. **Ens doneu una versió una mica més fosca** d'aquests nou colors.

**Feina nostra, sense pressa i sense que hàgiu de fer res:** escriure les descripcions de les 671 pàgines que encara fan servir la frase genèrica, escurçar els títols, rebaixar el pes de les fotografies de les fitxes (algunes pesen 4 MB), posar enllaços interns a les fitxes que ara només surten al mapa i afegir-hi les dades estructurades que falten.

## Com es llegeix

1. **Auditoria de pre-llançament** — enllaços, redireccions, mapa del lloc i dades estructurades.
2. **Accessibilitat** — WCAG 2.1 AA: contrast, teclat, estructura de les pàgines.
3. **Seguretat** — secrets, formularis, capçaleres, privadesa.
4. **SEO** — títols, descripcions, dades estructurades, pes de les pàgines.

Cada informe diu què s'ha comprovat, amb quantes xifres, què hi ha de greu i com es podria resoldre. Al final de cadascun hi ha el que no s'ha pogut comprovar.
