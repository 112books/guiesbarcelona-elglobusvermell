**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Mar Balcells
**Còpia:** Xavi Ruiz, Joan Vitoria
**Assumpte:** Re: colors, app al mòbil, portades, carrusel i peu
**Data esborrany:** 2026-12-23 (nit)
**Enviat:** 2026-12-23 (nit), amb còpia a l'equip (Xavi i Joan Vitoria)

---

Bona nit, Mar!

Gràcies per l'activitat intensa: tots tenim ganes de tancar-ho. Vaig punt per punt, amb el que ja està fet i el que et vull preguntar.

**1. Colors d'avantguarda i de 2010-2025**

Fet. Els he enfosquit als dos valors exactes que has dit: l'arquitectura d'avantguarda passa a (157, 175, 179) i el període 2010-2025 a (154, 164, 0). Com que el color surt d'un sol lloc (la paleta dels plànols), el canvi és a tot arreu alhora: pins del mapa, etiquetes dels filtres, fons de les targetes i el color de la pàgina del plànol.

**2. App al mòbil**

Fet. A la Presentació, just abans d'«Esperem que en gaudiu.», hi ha ara la frase que proposeu:

> Podeu afegir la web a la pantalla d'inici del mòbil i obrir-la amb un toc, com una app, sense descarregar res.

«pantalla d'inici del mòbil» és un enllaç a la guia pública, que ja és a https://guiesbarcelona.elglobusvermell.org/instal-la-al-mobil/. I l'última frase ja porta el pronom: «Esperem que en gaudiu.»

**3. Portades retallades**

Perfecte: es queda tal com està, amb la versió retallada.

**4. Carrusel de portades: imatges alineades per dalt**

Fet. Al carrusel de portades els items estan alineats per dalt, així que totes les imatges arrenquen exactament a la mateixa alçada, i si un títol és llarg, penja cap avall. Ho he comprovat al navegador: les portades comencen totes a la mateixa altura i fan la mateixa mida.

**5. Peu de pàgina: el «powered by LinuxBCN.com» més gran que la resta**

Ja està igualat. Ahir mateix es va posar tot el peu a la mateixa mida (13 px) i ho acabo de comprovar: el títol del projecte, la llicència, els crèdits, les pàgines legals i el powered by fan tots la mateixa mida. L'únic que queda diferent és el gruix de «LinuxBCN.com», que va en negreta perquè sigui el nom del qui ho fa. **Si la vols encara més igual, la trec del tot i es queda com la resta: digues-me-ho i és un segon.**

**6. Peu de pàgina: les dues columnes alineades amb «Contacte»**

Ho he mesurat al navegador, a quatre amplades de pantalla diferents (1024, 1280, 1440 i 1600 px). La tercera columna, la de l'Ajuntament i LinuxBCN, ja acaba exactament a la mateixa vertical que la dreta de la paraula «Contacte» del menú, a totes les amplades. La segona, la d'Arquitectura i Urbanisme, queda 35 px a l'esquerra d'aquesta vora, perquè les dues columnes no quedin enganxades l'una a l'altra. **Si el que vols és que aquesta segona també s'arrambi fins a la mateixa vertical, amb el text alineat a la dreta, t'ho canvio: digue'm-ho.**

**Una pregunta per a en Xavi: àudio a la Presentació**

En Xavi: a les fitxes d'edifici, als plànols-guia i a la pàgina «En paper» hi ha el botó de lectura en veu alta. A la **Presentació**, que és un dels textos més llargs del web, no hi és. Vols que l'hi posem? El lector ja està fet, així que és posar-lo i prou.

**Una última cosa:** aquest mateix vespre el web nou ha passat a producció, a la seva adreça de sempre. Ja no hi ha WordPress. Si veus res estrany aquests dies, escriu-m'ho i ho miro.

Gràcies!

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Esborrany de resposta a en Xavi/mar. Respon als 6 punts del seu mail «Bona nit...».
- Tot el que es diu està comprovat avui mateix a producció (no a staging): colors #9dafb3 i #9aa400 al build (commit 3a466923), frase de la presentació amb l'enllaç (commit 9cfdef6e), carrusel amb align-items:flex-start i totes les imatges al mateix top (commit ae9f7eb2), i el peu a 13 px.
- Pendent de la Mar: si vol treure la negreta de «LinuxBCN.com» i si vol la segona columna també arrambada a la dreta.
