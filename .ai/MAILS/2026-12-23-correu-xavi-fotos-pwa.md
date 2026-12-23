**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Xavi Ruiz — xavirg@elglobusvermell.org
**Còpia:** Mar Balcells, Joan Vitoria
**Assumpte:** Fotos (sí, es redueixen soles), l'app al mòbil (es pot fer) i els colors
**Data esborrany:** 23/12/2026 · **Enviat:** 23/12/2026 (per Joan) · **Nota:** enviat com a **cadena nova** — amb tants correus i respostes creuades s'havien perdut · **Resposta:** pendent

---

Bon dia, Xavi!

**Els colors.** Perfecte, ho deixem a les mans de la Mar, en Joan Vitoria i la Laia. Quan em digueu quina de les tres vies preferiu, ho aplico en un moment.

**Les fotografies: sí, es redueixen soles.** És tal com ho vas entendre. Quan es publica el web, un script passa per totes les fotos i les ajusta: **amplada màxima de 1.600 píxels i pes màxim d'uns 400 KB**. Si una foto passa d'aquí, es rebaixa la qualitat i, si encara no n'hi ha prou, l'amplada, fins que hi cap. No cal que feu res: pugeu la foto com la tingueu.

Ho he comprovat amb les tres fotos més grosses que tenim ara mateix al web: una de 5,8 MB, una de 4,3 MB i una de 3,7 MB. Al web publicat pesen 390 KB, 380 KB i 361 KB. O sigui que podeu ser ben tranquils: la que envieu pesa el que pesi, el web la posarà a ratlla.

Només dues recomanacions per quan pengeu plànols nous: millor **JPG** (no PNG ni altres formats), i si podeu, que no passin gaire de 1600 píxels d'ample — no perquè no les sabéssim reduir, sinó perquè així la pujada és més ràpida i no calguessin retallar res.

**L'app al mòbil: sí, es pot fer.** El que descrius té nom: es diu **web instal·lable** (o PWA, *progressive web app*). No és una app de debò ni s'ha de passar per cap botiga: el navegador desa una icona a la pantalla d'inici i, quan s'obre, es veu a pantalla completa, sense les barres del navegador.

Ja tenim escrita la guia per fer-ho, pas a pas, per a iPhone, Android i ordinador: la pots veure aquí (i és el que es podria enllaçar des del web):

https://112books.github.io/guiesbarcelona-elglobusvermell/admin/instal-la-al-mobil/

Si t'interessa la part tècnica, ho explica bé la documentació d'aquesta funcionalitat:

- https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable
- https://web.dev/learn/pwa/installation

I què caldria fer, en concret, perquè surti amb la nostra icona i el nostre nom i no amb un tros de la pàgina: afegir un **fitxer de configuració de l'app** (es diu *manifest*) amb el nom, el color i les icones (192 i 512 píxels, fetes a partir del nostre logo), i una etiqueta per a l'iPhone. És poca feina. El que ja és més feina és que funcioni **sense connexió** (desar les pàgines al mòbil): això ho deixaria per a més endavant, perquè el web és molt gran i caldria decidir què es desa.

**On posaria l'enllaç.** La guia ara mateix viu dins de la part d'administració, que no és el seu lloc. El que faria seria: passar-la a una pàgina pública (per exemple `/instal-la-al-mobil/`, com la de Crèdits o la de Llicència) i posar-hi un enllaç discret, bé al peu de pàgina o bé a Crèdits. Com ho veus? Si et sembla bé, ho munto.

I una cosa que queda oberta: sobre les **portades** dels plànols-guia a la columna esquerra (sencera o retallada) ho deixem a les teves mans i les de la Mar i en Joan Vitoria, que heu de decidir com es resol el logo duplicat. De moment he deixat la retallada com estava, i les portades noves que ens ha passat en Joan Vitoria ja són posades.

Gràcies!

Joan (LinuxBCN)
