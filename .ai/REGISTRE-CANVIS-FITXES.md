# Registre de canvis de fitxes i punts dels mapes

**Regla de governança (aprovada per Joan, 31 ago 2026):** cap creació, esborrat o modificació
de fitxes o punts dels mapes sense **aprovació expressa de Joan** i entrada a aquest registre.
El web actual (Hugo) és la **font de veritat** de les dades; el WordPress antic i els plànols
en paper són referència històrica i mai no "corregeixen" el web sense aprovació.

Cada entrada del registre porta: data, canvi exacte (fitxa i camp), font de dades i
referència de l'aprovació. Davant dubte: **es pregunta primer, no es fa**.

---

## Base de seguretat — recompte (31 ago 2026, abans dels canvis d'avui)

- **Total fitxes:** 658 (657 elements + `_index`)
- **Fitxes amb foto:** 326
- **Recompte per publicació (plànol):**

| Publicació | Fitxes |
|---|---|
| 09-25 | 59 |
| 50-75 | 86 |
| 76-08 | 73 |
| barceloneta | 62 |
| biblioteques | 50 |
| gatcpac | 44 |
| interiors-illa | 79 |
| marina | 20 |
| masies | 88 |
| mercats | 42 |
| poblenou | 77 |
| new-babylon / tapies | 0 (cap fitxa els té com a publicació) |

**Fitxes amb `publicacions` buit (invisibles a tots els plànols):**
`casa-unifamiliar`, `edifici-dhabitatges-carrer-navas`, `jardins-ada-byron`,
`pavello-de-la-republica-de-1937-replica`, `placa-dolors-piera-isabel-vila`.

*(Verificat 1 set amb el control diari de números: totes cinc tenen ja `publicacions` assignades
— gatcpac/interiors-illa; el pendent que queda són els duplicats de migració, a la taula de pendents.)*

---

## Registre de canvis

| # | Data | Canvi | Font de dades | Aprovació |
|---|---|---|---|---|
| 1 | 2026-08-31 | Creada `content/ca/elements/casa-roca-barallat.md` — Casa Roca Barallat, Via Augusta 12, Carles Martínez Sánchez, 1935; coords 41.3967221 / 2.1551607 (Nominatim, validat: Via Augusta 61 OSM coincideix amb fitxa Rodriguez Arias a ~3 m); `publicacions: [gatcpac]` (ítem #39 reedició 2026) | PDF reedició 2026 *Arquitectura d'avantguarda* + Nominatim OSM | Joan, 31 ago: "Arregla doncs les fitxes que comenta en XAVI" (Xavi la cita com a pendent de crear) |
| 2 | 2026-08-31 | Afegida `- gatcpac` a `publicacions` de `fundacio-joan-miro.md` (ítem #43 avantguarda, present a les edicions 2016 #46 i 2026 #43) | PDF edicions 2016 i 2026 | Joan, mateixa instrucció |
| 3 | 2026-08-31 | Afegida `- gatcpac` a `publicacions` de `les-escales-park.md` (ítem #42 avantguarda, present a les edicions 2016 #47 i 2026 #42) | PDF edicions 2016 i 2026 | Joan, mateixa instrucció |
| 4 | 2026-08-31 | Creada `content/ca/elements/casa-lluis-jara-urbano.md` — Casa Lluís Jara Urbano, C. de Balmes 371, Josep Soteras Mauri, 1935 (reedició 2026; l'edició 2016 deia 1936); coords 41.4045422 / 2.1403092 (Nominatim, validat: Balmes 166 OSM coincideix amb fitxa existent a ~12 m); `publicacions: [gatcpac]` (ítem #38 de les dues edicions) | PDF reedició 2026 *Arquitectura d'avantguarda* + Nominatim OSM | Joan, 31 ago vespre: "Sí, crea-la" (questionari de decisions) |
| 5 | 2026-08-31 | **Paquet mercats** segons la llista definitiva d'Xavi: (a) `zona` → "Nous barris" a **11 fitxes** (Guinardó, Carmel, Vall d'Hebron–Teixonera, Estrella, Lesseps, Felip II, Provençals, Sant Martí, Besòs, La Marina ×2) via `scripts/mercats-zones-ordre.py`; (b) camp **`ordre`** (posició al PDF dins de cada zona) a les 42 fitxes de mercats — La Marina duplicada ordre 9 totes dues, Encants–Fira de Bellcaire ordre 4 (reserva 2-3 pels de Sant Antoni), Sant Gervasi ordre 3 (dubte pendent); (c) creada `content/ca/elements/flors-de-la-rambla.md` — **sense lat/long** (surts al llistat, sense punt al mapa, tal com demanava Xavi), descripció textual del plànol; (d) reordenades sub-zones: Sant Martí de Provençals abans d'Horta (`_index.md` + `ORDRE_ZONES_MERCATS` + `SUB_ZONES_ANTICS_MUNICIPIS`); (e) `mapa.js`: ordenació dins de zona pel camp `ordre` (desempat alfabètic) + `term.html` passa el camp | Mail Xavi 31 ago vespre (`docs/2026-08-31-mail-xavi-3-mercats-zones.md`), llista amb ordre del PDF | Joan, 31 ago vespre: "Sí, aplica'l ara" + "Fitxa sense punt" (questionari de decisions) |
| 6 | 2026-09-01 | **Fotos de 33 fitxes de biblioteques enllaçades**: tenien la imatge al disc (`static/img/elements/<slug>.jpg`) però no el camp `foto:` (forat de migració: les pàgines es veien sense foto; 38 de 46 en mancaven, 33 amb imatge coincident). Afegit `foto: /img/elements/<slug>.jpg` després de `draft:`; també normalitzada la barra inicial de `foto:` a 150 fitxes (cosmètic: `single.html` ja la resolia amb `TrimPrefix`+`relURL`). Ara 359 fitxes tenen foto (41 de 46 biblioteques) | Detecció pròpia 1 set durant el treball d'imatges: dry-run + diff de build (34 pàgines canviades: les 33 + la portada, que mostra fitxes amb foto) | Joan, 1 set: "Sí, enllaça-les totes" (decisió per escrit) |
| 7 | 2026-10-22 | **Artistes i «Autoria» a 19 fitxes d'art públic** (petició de Xavi del 21/10). (a) Afegit `intervencions: [{tipus: Autoria, autors: <artista>, any: <any>}]` a les 19 fitxes que tenien «Autoria: X. any» només dins `descripcio`; (b) afegit `arquitectes: [<artista>]` a 18 d'elles (no a `mitgera-dels-objectes`: «Alumnes de Ciutat Vella» no és una persona); (c) creades 16 pàgines a `content/ca/arquitectes/`: 15 amb `tipus: artista` (Alfredo Lanz, Antoni Llena, Francesc Abad, Frederic Amat, Jannis Kounellis, Joan Gardy Artigas, Josep Maria Subirachs, Juan Muñoz, Julio Maragall, Lothar Baumgarten, Mario Merz, Pete Sans, Rafael Solanich, Rebecca Horn, Salvador Aulèstia) i Frank Gehry com a `individual`. Bofill: es fa servir la pàgina existent «Ricardo Bofill Levi» (la descripció diu «Ricard»; no s'ha canviat cap nom). **No s'ha esborrat res**: el text «Autoria: …» de cada descripció es manté. No canvia cap punt del mapa (ni coordenades, ni `publicacions`). | `descripcio` de cada fitxa («Autoria: X. any») | Joan, 22/10: «Tot: CMS + plantilles + 19 fitxes» |

| 8 | 2026-10-22 | **Restablert el camp `tipus` a 18 fitxes d'arquitecte** (`adolf-florensa`, `albert-de-pineda-álvarez`, `albert-viaplana-i-veà`, `alfonso-de-luna`, `alfonso-milà`, `amadeu-llopart`). Les edicions fetes al CMS el 22/10 el desaven buit (`tipus: ''`) i la fitxa quedava fora del seu grup a la pàgina d'Arquitectes. Comprovat a la història de git que les sis eren `individual`; restablert **només** aquest camp (la resta de l'edició d'Xavi es manté intacta). Causa probable: el desplegable «Tipus» es va canviar el 22/10 (s'hi va afegir «Artista») i el navegador dels editors anava amb la memòria cau antiga; s'ha pujat `CMS_CACHE_VERSION`, el camp s'ha fet obligatori (`required: true`, per defecte `individual`) i s'hi ha afegit una pista. Com que Xavi seguia editant mentre ho arreglàvem, la restauració s'ha fet dues vegades (6 + 12 fitxes); totes eren `individual`. | `git log` dels fitxers + `static/admin/cms/config.yml` | Joan, 22/10 («sí, clar») |
| 9 | 2026-10-26 | **Arquitectes orfes (llista d'en Xavi del 26/10)**: creades **55 pàgines noves** d'arquitecte (51 individuals i 4 estudis: Clotet, Paricio & Associats; E. i J. Rey Fàbregas; Prince Smith & Son; Lussi + Partner AG), amb el nom canònic que indica Xavi i la carpeta igual al seu `urlize` perquè els enllaços hi arribin. Aplicats **32 mapatges** de variants a les fitxes (34 substitucions en 30 fitxes), p. ex. «Ricard de Churruca» (5 fitxes) → Ricard de Churruca Dotres, «OAB (Carlos Ferrater)» (2) → OAB (Office of Architecture in Barcelona), «Josep Masdeu» (2) → Josep Masdéu i Puigdemasa. **Exclosos a l'espera de confirmació**: «Mariano Romano Rius (?)» → Mariano Romaní Rius i «Franc Llonch» → Anna Llonch Sentis. No s'ha esborrat res (la pàgina «Partner AG» es manté). Pla: `docs/2026-10-26-pla-arquitectes-orfes.md`. | Correu d'en Xavi (26/10) + `content/ca/arquitectes` i `content/ca/elements` | Joan, 26/10 («fem els canvis que veiem segurs») |
| 16 | 2026-10-27 | **Treta l'etiqueta `tipus: individual` de 52 fitxes d'arquitecte.** El 23/10 (commit `a1933f0d`) es va decidir no fer servir mai l'etiqueta «Individual» i es va treure de 150 fitxes. El 26/10, en crear les 55 pàgines noves (registre #9 del 26/10) i en restaurar unes fitxes que el CMS havia deixat amb el camp buit, es va reintroduir `individual` en 52 fitxes. Tret de nou: el camp queda buit (sense etiqueta) i només es mantenen 52 `estudi` i 16 `artista`. No s'ha tocat cap altra dada. | `grep` de `tipus` a `content/ca/arquitectes` + registre #9 del 23/10 | Joan (decisió del 23/10, «no farem servir l'etiqueta individual») |
| 9 | 2026-10-23 | **Tret `tipus: individual` de 150 fitxes d'arquitecte** (petició d'Xavi del 23/10: «no farem servir l'etiqueta individual»). Eliminada només la línia `tipus: individual` del frontmatter; es mantenen les 47 `estudi` i les 15 `artista`. El camp «Tipus» del CMS torna a ser opcional, amb l'opció **«Cap (sense etiqueta)»** (`value: ""`) i sense «Individual» a la llista. `layouts/arquitectes/terms.html` només pinta l'etiqueta per a «Estudi» i «Artista». Verificat al build de staging: 0 etiquetes «Individual», 47 «Estudi», 15 «Artista». No s'ha esborrat cap fitxa ni cap altra dada. | `content/ca/arquitectes/*/_index.md` + `static/admin/cms/config.yml` | Xavi, 23/10 (mail) + Joan, 23/10 («seguim») |
| 10 | 2026-10-23 | **Fotos de biblioteques i tres fitxes noves** (carpeta rebuda de Xavi el 23/10). (a) Creades `biblioteca-esquerra-de-leixample-agusti-centelles`, `biblioteca-fort-pienc-ana-maria-moix` i `biblioteca-camp-de-larpa-caterina-albert` (ítems 5, 6 i 39 del llistat nou) amb foto, adreça, arquitecte i any; (b) tret `- biblioteques` de `edifici-collage-centre-cultural-teresa-pamies`, `illa-dequipaments-alchemika` i `illa-dequipaments-fort-pienc` i moguts els àlies `/biblioteques/...` a les fitxes noves (evita ítems duplicats i àlies en conflicte); (c) 27 fotos aplicades (21 reemplaçades + 6 noves), amb `fotos_addicionals` a Joan Miró (3) i Dipòsit de les Aigües (2); (d) `data/imatges_dims.json` regenerat (428 imatges). Les 27 fotos s'han comprimit a ≤1.600 px i ≤400 KB abans de pujar-les. Cap fitxa esborrada. | Carpeta `Fotografies de les biblioteques` (PDF «Les biblioteques de Barcelona · LLISTAT» del 23/10) | Joan, 23/10 («seguim»); Xavi va dir que enviaria totes les fotos |

| 11 | 2026-10-23 | **Marxa enrere de les tres fitxes de biblioteca (correcció del #10) i autocompletat d'arquitectes al CMS.** Les tres fitxes creades al #10 eren el mateix edifici que tres fitxes que ja existien i sortien dues vegades al plànol. Eliminades, restaurats els àlies `/biblioteques/...` a `edifici-collage-centre-cultural-teresa-pamies`, `illa-dequipaments-alchemika` i `illa-dequipaments-fort-pienc`, i tornada la inclusió `- biblioteques` a les tres (el plànol queda amb **51 fitxes**, 681 àlies al build). Al CMS, el camp «Arquitectes» passa de llista lliure a `relation` amb autocompletat sobre la col·lecció d'arquitectes (desa el títol, compatible amb el que ja estava desat); `CMS_CACHE_VERSION` → `2026-10-23-2`. | Revisió del plànol (38 àlies `/biblioteques/` en conflicte) i mail de Joan a Xavi | Joan, 23/10 tarda |
| 12 | 2026-10-23 | **Segona tongada de `tipus: individual`: 50 fitxes.** El CMS escrivia el camp a cada desada mentre el navegador de l'editor anava amb la configuració antiga: 43 fitxes als primers minuts de la tarda i 7 més en desades de 15:58–16:03, ja amb la configuració nova desplegada (el select conserva el valor que troba al fitxer). Tretes totes dues vegades i `CMS_CACHE_VERSION` → `2026-10-23-3` perquè l'editor es netegi sol en obrir-se. **Resultat: 0 fitxes amb `tipus: individual`**, 48 `estudi` i 16 `artista`. | `grep -rl '^tipus: individual' content/ca/arquitectes` + `git log` de les desades de Xavi | Joan, 23/10 tarda |
| 13 | 2026-10-23 | **B3 — adreça repetida fora de 37 descripcions.** La fitxa ja mostra l'adreça en un camp propi, però moltes descripcions la tornaven a començar («C. Comte d'Urgell, 145-147 ...»). Tret el prefix només als casos inequívocs (el text comença exactament per l'adreça guardada i continua amb una frase, no amb una segona adreça ni amb guions o barres), aplicat amb el criteri de `scripts/normalitza-adreces.py`. **No s'ha esborrat cap text**: només el prefix duplicat. Queden **48 casos** per fer a mà (dues o tres adreces seguides, descripcions que només són l'adreça, fitxes sense camp d'adreça), a `.ai/informe-adreces-descripcio-2026-10-13.md`. | `scripts/normalitza-adreces.py` + informe del 13/10 | Xavi, 21/10: «Endavant!» |
| 14 | 2026-10-23 | **B2 — informació encallada dins «projecte» (75 fitxes).** (a) Treta l'etiqueta «Categoria: …» del WordPress de **66 textos** de descripció (al principi del text o dins seu); (b) camp `tipologia` omplert a **64 fitxes** que el tenien buit (Fàbrica, Fàbrica amb xemeneia, Recinte industrial, Altres edificis, Xemeneia); (c) **11 intervencions** amb l'autor dins del camp `any` separades en `autors` + `any` («Josep Graner i Prat. 1910, aprox.» → autor i any), només quan l'any era inequívoc (les de diverses fases o amb «?» queden a l'informe); (d) `layouts/elements/single.html`: la fila «Projecte» s'amaga quan el text és el mateix que el d'una intervenció (es pintava dues vegades); el camp es conserva al fitxer. **No s'ha esborrat cap text**: cada dada s'ha mogut al camp que li toca. Queden **45 casos** per revisar a ull i **46** de text tallat a la migració, a `.ai/informe-neteja-projecte-2026-10-14.md`. | `scripts/proposa-neteja-projecte.py` + informe del 14/10 | Xavi, 21/10: «Endavant! Igualment després nosaltres haurem de fer una bona repassada i correccions finals» |
| 15 | 2026-10-23 | **Fotos: dues orfes col·locades i la de l'Edifici d'oficines Llull 122 recuperada.** Les fotos importades per a les fitxes de biblioteca del #10 (ara eliminades) no es perden: la de la Fort Pienc passa a ser la foto principal d'`illa-dequipaments-fort-pienc` (era l'única fitxa del plànol de Biblioteques sense imatge) i la de l'Esquerra de l'Eixample, la segona foto (carrusel) d'`edifici-collage-centre-cultural-teresa-pamies`. A més, `edifici-doficines-llull-122` apuntava a una imatge que no era al disc (sortia trencada): recuperada de `originals/Fotos-web-app/2010-2025/64_oficines llull.jpg` i reduïda a 1.296 px. `data/imatges_dims.json` regenerat (429 imatges). **Cap fitxa queda amb una imatge trencada.** | Carpeta `Fotografies de les biblioteques` + `originals/` | Joan, 23/10: «endavant amb les fotos» |

| 18 | 2026-11-09 | **Autors de les intervencions: de text a llista (297 fitxes, 309 valors).** El camp `intervencions[].autors` és una relació múltiple a l'editor, però 309 intervencions el tenien com un text («A + B + C») i per això en Xavi no les podia editar (mail 6/11). S'han separat pels mateixos separadors que fa servir la plantilla (« + », « – », coma i barra **amb espais**, mai «+» enganxat ni « i », que formen part dels noms: «Peris+Toral», «Roldán+Berengué», «Josep Font i Gumà»), s'han tret duplicats i els camps buits han passat a llista buida. **Cap paraula perduda**: verificat fitxer a fitxer que la resta de camps és idèntica i que la llista resultant és exactament la separació del text antic. **Build idèntic**: les 661 pàgines d'element surten byte a byte igual abans i després (les 4 pàgines d'arquitecte que canvien són el bug no determinista de Hugo amb termes amb «&», que ja passava abans). Còpia prèvia a `/tmp/elements-backup-20261109-1334` i branca `backup/autors-abans-20261109-1334`; script `scripts/normalitza-autors.py` (re-executable, amb `--dry`). | 297 fitxes de `content/ca/elements` | Joan, 9/11/2026 |
| 19 | 2026-11-16 | **A&EB: dues pàgines d'arquitecte amb el mateix nom.** La fitxa curada era a `content/ca/arquitectes/aeb/`, però la taxonomia genera el terme amb el caràcter literal (`a&eb`): en sortien dues entrades al llistat, «A&EB (1 edifici)» i «A&EB Estudi (0 edificis)», i la fitxa no mostrava l'edifici (Set Vides). (a) `git mv` de la carpeta a `a&eb` (l'adreça que genera la taxonomia) amb `aliases` a `/arquitectes/aeb/`; (b) la llista d'arquitectes (`layouts/arquitectes/terms.html`) ara descarta les entrades duplicades per adreça i conserva el «tipus» (estudi/artista): això ha resolt també les quatre duplicades del mateix origen (Arriola & Fiol Arquitectes, OAB (Office of Architecture in Barcelona), Prince Smith & Son i SV60 Cordón & Liñán Arquitectos). **Cap fitxa d'element tocada; cap punt del mapa alterat.** Verificat amb build: 297 entrades al llistat, cap adreça repetida. | Build local (llistat d'arquitectes i recompte d'entrades) | Joan, 16/11 («Tenim dos arquitectes repetits») |

| 20 | 2026-11-18 | **Textos tallats a la migració: 3 fitxes completades amb la còpia del WordPress.** `biblioteca-francesca-bonnemaison`, `biblioteca-horta-can-mariner` i `biblioteca-montbau-albert-perez-baro` tenien `edifici_original` tallat («Casa senyorial. s.», «Masia de Can Mariner. s.», «Escola Enric Borràs. Anys 60 del s.»): l'importador va tallar la línia al canvi d'etiqueta `<span>` del WordPress i el tros que faltava («xvi-xvii», «xi», «xx») havia quedat encastat dins la descripció d'una intervenció de la mateixa fitxa. S'ha **mou** el fragment al camp que li toca: no s'esborra cap text, només canvia de camp dins la mateixa fitxa. Comprovat amb un escaneig automàtic contra el dump `wp_full-20260729.sql` (676 pàgines): no hi ha cap altre truncament a `descripcio`, `edifici_original`, `any` ni `autors`. | Dump `wp_full-20260729.sql` | Joan, 18/11/2026 («fes-ho ara») |
| 17 | 2026-11-05 | **Pàgines d'arquitecte duplicades (92) unificades a la URL que fa servir el web.** Cada fitxa d'arquitecte era en una carpeta (p. ex. `baas`, `carme-ribas`) diferent de la URL que Hugo genera a partir del nom (`baas-arquitectura`, `carme-ribas-i-seix`), i les fitxes d'element enllaçaven a aquesta segona, una pàgina buida sense COAC ni descripció (cas BAAS Arquitectura del mail de Xavi del 5/11). (a) **89 carpetes mogudes** (`git mv`) a la URL de Hugo, amb `aliases` a l'antiga perquè cap enllaç es trenqui; (b) **2 fusions** de fitxes d'arquitecte amb el mateix títol: `josep-soteras-i-mauri` → `josep-maria-soteras-i-mauri` i `lorenzo-garcía-barbón` → `llorenç-garcía-barbón-fernández-de-henestrosa`; s'hi han copiat els camps que la destinació tenia buits (cognom, COAC, Viquipèdia): no es perd cap dada, i la URL antiga redirigeix. **Cap fitxa d'element tocada; cap punt del mapa alterat.** Verificat amb build: 302 pàgines d'arquitecte, 0 duplicades. Llista completa a la història del commit. | Build local (pàgines amb el mateix `<h1>`) | Joan, 5/11 («fem els canvis Prioritat 1») |

**Estat després dels canvis 1-5:** total 660 fitxes (correcció 1 set: el 661 comptava el `_index` de la secció); gatcpac 48 elements; mercats 43 (42 amb punt + Flors de la Rambla sense).

### Canvis de visualització aprovats (no toquen dades de fitxes)

| Data | Canvi | Aprovació |
|---|---|---|
| 2026-08-31 | `main.css`: fotos de fitxa (sola i carrusel) amb **proporció natural** — tret l'`aspect-ratio: 1/1` i l'`object-fit: cover` que retallaven les fotos noves (~127:110 els últims 5 plànols). Bug denunciat per Xavi (mail 2 del 31 ago, punt 5) | Joan, 31 ago vespre: "Fotos que retallen" (questionari) |
| 2026-08-31 | `single.html`: **bug de l'enllaç extern de l'adreça** — abans `https://maps.google.com/?q=` + text de l'adreça (des de fora de BCN obria llocs equivocats: "Praga 5" → Praga; detectat per Laia Borau, mail del 28 ago); ara enllaça per `lat,long` quan existeixen (fallback: text + "barcelona"). La plataforma (Google/OSM/doble) segueix pendent de l'enquesta | Joan, 31 ago nit: "Arregla'l ara" (questionari) |

Nota "Nous barris" (31 ago): verificat que totes les etiquetes de zona dels mercats ja fan
servir "Nous barris" (camp `zona` + `ORDRE_ZONES_MERCATS`). "Nou Barris" (nom oficial de
districte) només apareix a l'agrupació per districte de masies/biblioteques, que es manté.

### Millores SEO/GEO/AEO implementades — només metadades, sense tocar disseny ni contingut (1 set 2026)

Aprovació de Joan (1 set 2026): «Es molt important que no es toqui el disseny i que s'arregli
al màxim» + «Prefereixo lliurar-lo ja més decent i en positiu, explicant el que hi ha
implementat». **Cap fitxa creada ni esborrada: els 660 elements queden exactament iguals**;
els canvis són metadades d'indexació (front matter `aliases`/`description`/`foto` i plantilles
de capçalera). Informe complet de l'auditoria: `.ai/informe-seo-geo-aeo-2026-09-01.pdf`.

| # | Implementat | Detall |
|---|---|---|
| 1 | Dada estructurada JSON-LD corregida | Tota la dada era invàlida (l'auto-escaping de Go escapava les cometes del `jsonify` dins `<script>`); afegit `safeJS` arreu — l'idioma que el tema ja usa a `term.html`. Verificat als builds: `WebSite` (portada) i `LandmarksOrHistoricalBuildings` (fitxes) ara vàlids |
| 2 | Schema Person/Organization per als 274 arquitectes de la taxonomia | Amb `sameAs` enllaçant l'Arxiu COAC, Viquipèdia i web oficial quan la fitxa en té; els estudis surten com a `Organization` |
| 3 | Redireccions de les 671 URLs del WordPress antic | Via `aliases` de Hugo a 660 fitxes (649 elements + 11 publicacions); 44 renoms verificats un per un contra els títols del WP i les fitxes Hugo, i les 11 pàgines `/text/` del WP apunten a les publicacions. Script idempotent `scripts/aliases-wordpress.py`; plantilla `alias.html` catalana (meta-refresh + canonical + noindex) |
| 4 | `robots.txt` de producció completat | `Sitemap:` + `Disallow: /admin/`. L'staging queda exactament com era (bloqueja tot, per disseny) |
| 5 | `llms.txt` nou | Resum del web en Markdown per als motors d'IA (estàndard llmstxt.org), amb el llistat de les 13 publicacions i notes de llicència i fonts |
| 6 | `404.html` propi | Amb el layout del tema (classes existents, cap disseny nou) i enllaços a portada, mapa, publicacions, arquitectes i contacte |
| 7 | Meta descriptions específiques | Les 13 publicacions (derivades del títol i any d'edició) + hubs: `arquitectes` i `accessibilitat` (noves), `presentacio` (millorada), i `publicacions/_index.md` nou amb títol «Publicacions» (abans el títol sortia «publicacions» en minúscula) |
| 8 | `og:image` a tot el web a producció | Logo del web com a imatge per defecte (`defaultOgImage`) + portada de cada plànol a la seva pàgina de publicació (13/13, la de mercats inclosa) |
| 9 | Títol de la pàgina del mapa | «Mapa» (l'anterior, amb el sufix del template, generava «Guies Barcelona — El Globus Vermell — Guies de Barcelona de El Globus Vermell») |
| 10 | `lastmod` a les 964 URLs del sitemap | `enableGitInfo = true` a la config (el workflow ja fa `fetch-depth: 0`, cap canvi més necessari) |
| 11 | `head.html`: títol net al 404 | Sense el separador buit « — » quan la pàgina no porta títol |

Verificació (builds locals staging + producció, 1 set): JSON-LD net als dos entorns, robots.txt
correcte per entorn, 671 pàgines d'alias generades amb canonical, sitemap amb 964 URLs (els
aliases no hi entren) i lastmod a totes, og:image present a producció, títols nous de mapa i
publicacions. Res canvia visualment: els dos builds només diferien a `<head>` i als fitxers nous.
Correccions derivades de la verificació de números (1 set vespre): el recompte real és **660 fitxes**
(i 661 pàgines `.md` comptant el `_index` de la secció) i **274 arquitectes** (les xifres 661/277
de l'informe original venien de comptar URLs del sitemap; PDF regenerat amb els números exactes);
identificades **3 fitxes curades d'arquitecte òrfenes** (vegeu pendents).

### Seguretat — validació de paràmetres d'URL i HTML en cru (1 set 2026)

Aprovació: prioritat 2 de Joan (1 set): «1) Rendiment, 2) Seguretat». Cap canvi visual ni cap dada
de fitxes: només validació de JavaScript i configuració de renderitzat.

| # | Canvi | Detall |
|---|---|---|
| 1 | Whitelist del paràmetre `?tema=` (`mapa.js`) | Abans el valor de la URL es ficava directament com a classe (`tema-<valor>`): un valor amb caràcters invàlids feia llançar a `classList.add` una excepció i **el mapa no arribava a inicialitzar-se** (i generava classes arbitràries indexables). Ara només s'accepten `a`/`b`/`c` (els tres temes de tiles reals); qualsevol altre valor cau a `a` |
| 2 | `unsafe = false` a Goldmark (`hugo.toml`) + shortcode `badges-accesibilitat` | L'única pàgina amb HTML en cru al contingut era la d'accessibilitat (badges de normatives, escrits per nosaltres); el bloc passa al shortcode `shortcodes/badges-accesibilitat.html` i el Markdown ja no pot injectar HTML arbitrari (rellevant amb l'entrada del CMS per a l'equip). Verificat amb diff de build complet: **1.645 pàgines idèntiques** llevat del fingerprint del `mapa.min.js` (canvia per la validació nova) i un salt de línia a l'accessibilitat |
| 3 | Revisats `?pub=` i `?color=` — ja eren segurs | `mapa.js:508` valida amb `hasOwnProperty` contra les publicacions reals; `fitxa.js:5` valida el color amb regex hex. Cap canvi necessari |
| 4 | `envia.php` — no actuable aquí | El fitxer no existeix al repo Hugo: és del WordPress de producció (Hetzner). Auditar-lo o substituir-lo (formulari de contacte) toca al dia de la migració |

### Rendiment — imatges i càrrega (1 set 2026)

Aprovació: prioritat 1 de Joan (1 set). Els punts 3-4 no canvien res visualment: només reserven
l'espai de la foto abans que carregui (menys salts de pàgina) i en priorititzen la descàrrega.

| # | Canvi | Detall |
|---|---|---|
| 1 | 390 imatges optimitzades in situ | Decisió de Joan: **JPG redimensionat** (màx 1.600px, qualitat 85, EXIF tret amb auto-orient) i no WebP, perquè WhatsApp/Telegram no llegeixen WebP com a `og:image` i les miniatures necessàries es mengen l'estalvi. **837→144 MB (−83%)**: elements 818→134 (353 de 358; 5 ja optimitzades es mantenen) i publicacions 19→10 (37 de 50). Mateixos noms i URLs, cap canvi de plantilla; originals recuperables a la història de git. Commit `42337ff` |
| 2 | 33 fotos de biblioteques enllaçades | Forat de migració detectat durant aquesta feina — vegeu l'entrada **#6** del registre de canvis |
| 3 | `width`/`height` als `<img>` de fitxa | Manifest `data/imatges_dims.json` (408 imatges) generat amb `scripts/genera-dims-imatges.py` (re-executable); `single.html` el consulta per a la foto única i el carrusel — evita salts de pàgina en carregar (CLS) |
| 4 | Foto única `loading="eager"` + `fetchpriority="high"` | Abans era `lazy` (penalitzava el LCP, la foto és l'element principal de la fitxa); la primera diapositiva del carrusel, que ja era `eager`, ara també porta `fetchpriority`. Verificat amb diff de build: l'únic que canvien són atributs d'`<img>` i `lastmod` |
| 5 | Leaflet verificat — cap canvi | `leaflet.js` ja és la dist minificada oficial 1.9.4: 147 KB en disc però **42 KB gzipades** en línia (GitHub Pages serveix gzip); el pendent venia de confondre la mida en cru amb la transferida |

---

## Pendents d'aprovació (NO executar sense confirmació expressa de Joan)

| Fitxa / canvi proposat | Motiu | Estat |
|---|---|---|
| `Pere López Íñigo`: dues grafies a les fitxes d'element («Pere López i Íñigo», 6 edificis, i «Pere López Íñigo», 1 edifici) → dues pàgines d'arquitecte | Trobat 16/11 revisant els duplicats del llistat | 🔴 esperant decisió de Xavi (quina de les dues és la bona) |
| ~~Crear `casa-lluis-jara-urbano.md`~~ | ✅ FET 31 ago vespre (aprovat per Joan, entrada #4 del registre) | ✅ |
| ~~Paquet mercats~~ (mail Xavi 31 ao vespre) | ✅ FET 31 ago vespre (aprovat per Joan, entrada #5 del registre): 11 canvis de zona, camp `ordre` a 42 fitxes, sub-zones reordenades | ✅ |
| Crear fitxes **Encants de Sant Antoni** i **Dominical de Sant Antoni** (mercats no alimentaris): Xavi diu que han de tenir fitxa però no existeixen; falten dades (adreça, any, coords) | Mail 31 ao vespre: "només tres dels quatre tindran fitxa" | 🔴 esperant dades de Xavi + aprovació Joan (ordre 2 i 3 reservats) |
| ~~Flors de la Rambla: dades sense punt al mapa~~ | ✅ FET 31 ago vespre: fitxa sense lat/long (entrada #5); surt al llistat de "Mercats no alimentaris", sense punt al mapa | ✅ |
| Duplicat `mercat-de-la-marina` + `placa-i-mercat-de-la-marina` (ara tots dos a "Nous barris", ordre 9 totes dues; Xavi només llista "La Marina" un cop) | Detectat 31 ao amb la llista de Xavi | 🔴 esperant decisió (preguntat al mail de resposta) |
| `mercat-de-sant-gervasi` no surt a la llista d'Xavi (sub-zona Sant Gervasi: només Galvany i Tres Torres) | Possible oblid d'Xavi | 🔴 preguntar a Xavi (al mail de resposta) |
| ~~5 fitxes amb `publicacions` buit~~ (llista amunt) | ✅ Resolt (verificat 1 set): totes cinc tenen `publicacions` assignades; el pendent que queda són els **duplicats de migració** (files de sota) | ✅ |
| Duplicats visibles: `edifici-dhabitatges-carrer-navas-238` + `-240` (el paper 2026 les fusiona en #7 Casa Nativitat Vedruna) i `casa-unifamiliar-placa-mons` vs `casa-unifamiliar` (#11 Casa Lluís Barangé) | Artefactes de migració | 🔴 esperant decisió |
| `pavello-de-la-republica-biblioteca-crai-ub.md` (visible, frontmatter malmès) vs `pavello-de-la-republica-de-1937-replica.md` (correcta però sense publicacions) | Duplicat de migració; el mapa mostra la malmesa | 🔴 esperant decisió |
| 4 fitxes d'ítems retirats del paper 2026 (`botiga-cottet`, `reforma-dun-atic`, `reforma-de-laula-de-quimica-a-la-ub`, `adaptacio-dun-convent-per-a-escola-del-cenu`) | Ja no són al plànol en paper però el web les manté (obra GATCPAC real) | 🔴 esperant criteri de Xavi (proposta: mantenir-les) |
| 3 fitxes curades d'arquitecte **òrfenes**: `albert-viaplana`, `toyo-ito`, `oab-(carlos-ferrater)` — el títol no coincideix amb el nom que usen les fitxes («Albert Viaplana i Veà», «Toyo Ito Associates», «OAB (Carlos Ferrater)») → queden sense cap edifici que les enllaci i generen pàgines de terme duplicades | Trobat 1 set amb la verificació diària de números (276 pàgines de terme al sitemap vs 274 arquitectes) | 🔴 esperant criteri de Xavi (relacionat amb els 73 arquitectes a separar) |
| 5 fitxes de biblioteques **sense cap imatge** al disc: `bon-pastor-josefina-castellvi`, `canyelles-maria-angels-rivas`, `de-lateneu-barcelones`, `les-roquetes-rafa-juncadella`, `vallcarca-i-els-penitents-maria-antonieta-cot` | La foto no existeix al repo (no és un problema d'enllaç, com les 33 anteriors) | 🔴 pendent per a l'equip (cal aportar les fotos) |


### 2026-11-17 15:42 — renom de fitxa «Jardins de Sofia Barat» → «Jardins de Sofia Barat (prova)»

- **Autor del desament:** LinuxBCN (commit `ea94908`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/jardins-de-sofia-barat/` → `/elements/jardins-de-sofia-barat-prova/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-17 15:48 — renom de fitxa «Jardins de Sofia Barat (prova)» → «Jardins de Sofia Barat»

- **Autor del desament:** LinuxBCN (commit `dbadf69`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/jardins-de-sofia-barat-prova/` → `/elements/jardins-de-sofia-barat/`
- **Redireccions retirades:** `/elements/jardins-de-sofia-barat/` (ara és l'adreça de la pàgina; única excepció a «no s'esborra res»)
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 11:56 — refús de renom de fitxa «Edifici d’habitatges, avinguda Pedralbes» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `26ffcb9`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, avinguda Pedralbes»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:01 — renom de fitxa «Edifici d’habitatges Barceloneta» → «Casa de la Marina»

- **Autor del desament:** xaviglobus (commit `663e97c`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-barceloneta/` → `/elements/casa-de-la-marina/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:02 — refús de renom de fitxa «Edifici d’habitatges, carrer Vallmajor» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `92ab351`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Vallmajor»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:04 — refús de renom de fitxa «Edifici d’habitatges, carrer Tavern» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `5e8db73`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Tavern»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:15 — renom de fitxa «Edifici d’oficines i habitatges, carrer Roselló» → «Edifici d’oficines i habitatges»

- **Autor del desament:** xaviglobus (commit `b74a73b`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-doficines-i-habitatges-carrer-rosello/` → `/elements/edifici-doficines-i-habitatges/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:19 — refús de renom de fitxa «Edifici d’habitatges, carrer Mallorca» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `7a5e9e4`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Mallorca»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:26 — refús de renom de fitxa «Edifici d’habitatges, carrer Sant Antoni i Maria Claret» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `3129ed5`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Sant Antoni i Maria Claret»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:30 — refús de renom de fitxa «Edifici d’habitatges, carrer Roger de Flor» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `07c80d9`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Roger de Flor»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:31 — refús de renom de fitxa «Edifici d’habitatges, carrer Freixa» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `9482e1c`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Freixa»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:33 — refús de renom de fitxa «Edifici d’habitatges, carrer Compte Borrell» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `0565c71`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Compte Borrell»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:34 — refús de renom de fitxa «Edifici d’habitatges, carrer Pallars» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `d7bf246`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Pallars»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 12:51 — refús de renom de fitxa «Edifici d’habitatges, carrer Bach 7» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `f19cab9`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Bach 7»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:01 — renom de fitxa «Escola Tècnica Superior d’Arquitectura de Barcelona» → «Escola Tècnica Superior d’Arquitectura de Barcelona (ETSAB)»

- **Autor del desament:** xaviglobus (commit `3b4eb89`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/escola-tecnica-superior-darquitectura-de-barcelona/` → `/elements/escola-tecnica-superior-darquitectura-de-barcelona-etsab/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:04 — refús de renom de fitxa «Edifici d’habitatges, carrer Bach 28» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `6d4694b`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Bach 28»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:10 — renom de fitxa «Escola Tècnica Superior d’Enginyeria Industrial de Barcelona» → «Escola Tècnica Superior d’Enginyeria Industrial de Barcelona (ETSEIB)»

- **Autor del desament:** xaviglobus (commit `9682a3e`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/escola-tecnica-superior-denginyeria-industrial-de-barcelona/` → `/elements/escola-tecnica-superior-denginyeria-industrial-de-barcelona-etseib/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:11 — renom de fitxa «Edifici d’oficines Hispano Olivetti (ara hotel)» → «Edifici d’oficines Hispano Olivetti»

- **Autor del desament:** xaviglobus (commit `4ae5c8a`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-doficines-hispano-olivetti-ara-hotel/` → `/elements/edifici-doficines-hispano-olivetti/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:13 — refús de renom de fitxa «Edifici d’habitatges, carrer Nicaragua» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `c3e2ab3`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Nicaragua»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:16 — renom de fitxa «Polígon Montbau» → «Polígon Montbau (Fases 1 i 2)»

- **Autor del desament:** xaviglobus (commit `3e0a1f5`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/poligon-montbau/` → `/elements/poligon-montbau-fases-1-i-2/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:17 — refús de renom de fitxa «Edifici d’habitatges. avinguda Meridiana 312» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `aad5a61`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges. avinguda Meridiana 312»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:18 — refús de renom de fitxa «Edifici d’habitatges, avinguda Meridiana 302» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `814e7c8`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, avinguda Meridiana 302»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:20 — refús de renom de fitxa «Edifici d’habitatges, carrer Roselló» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `fd4c0dd`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Roselló»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:25 — refús de renom de fitxa «Edifici d’habitatges, carrer Roselló» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `435fa23`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Roselló»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:26 — refús de renom de fitxa «Edifici d’habitatges, carrer Encarnació» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `7a306a4`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Encarnació»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:28 — renom de fitxa «Conjunt residencial Diagonal» → «Conjunt residencial»

- **Autor del desament:** xaviglobus (commit `22c148f`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/conjunt-residencial-diagonal/` → `/elements/conjunt-residencial/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:31 — refús de renom de fitxa «Edifici d’habitatges, carrer Muntaner» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `de74143`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Muntaner»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:39 — refús de renom de fitxa «Edifici d’habitatges, carrer Juan de Garay» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `160b338`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Juan de Garay»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:39 — refús de renom de fitxa «Edifici d’habitatges, carrer Calatrava» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `8a2cbe0`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Calatrava»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:43 — renom de fitxa «Edifici d’oficines Banca Catalana (ara hotel)» → «Edifici d’oficines Banca Catalana»

- **Autor del desament:** xaviglobus (commit `e2fc005`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-doficines-banca-catalana-ara-hotel/` → `/elements/edifici-doficines-banca-catalana/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:45 — renom de fitxa «Habitatges unifamiliars agrupats Ceràmica» → «Polígon Montbau (Fase 3 - Habitatges unifamiliars agrupats)»

- **Autor del desament:** xaviglobus (commit `c17c732`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/habitatges-unifamiliars-agrupats-ceramica/` → `/elements/poligon-montbau-fase-3-habitatges-unifamiliars-agrupats/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:48 — renom de fitxa «Torre Banco Atlántico (ara Banc Sabadell)» → «Torre Banco Atlántico»

- **Autor del desament:** xaviglobus (commit `a445945`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/torre-banco-atlantico-ara-banc-sabadell/` → `/elements/torre-banco-atlantico/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 13:51 — refús de renom de fitxa «Edifici d’habitatges, via Augusta» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `079d5aa`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, via Augusta»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 14:04 — refús de renom de fitxa «Conjunt residencial Gran Via» → «Conjunt residencial»

- **Autor del desament:** xaviglobus (commit `a8eb895`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/conjunt-residencial/ (content/ca/elements/conjunt-residencial.md)); s'ha revertit el títol a «Conjunt residencial Gran Via»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 14:07 — refús de renom de fitxa «Edifici d’oficines, ronda Universitat» → «Edifici d’oficines»

- **Autor del desament:** xaviglobus (commit `5ccc621`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-doficines/ (content/ca/elements/edifici-doficines.md)); s'ha revertit el títol a «Edifici d’oficines, ronda Universitat»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-11-19 15:01 — refús de renom de fitxa «Edifici d’habitatges, carrer Monterols» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `9bcd8da`)
- **Tipus:** fitxa
- **Resultat:** refusat (ja existeix una fitxa amb l'adreça /elements/edifici-dhabitatges/ (content/ca/elements/edifici-dhabitatges.md)); s'ha revertit el títol a «Edifici d’habitatges, carrer Monterols»
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada

### 2026-11-19 — normalització de 5 noms d'arquitecte (variants sense fitxa)

- **Autor:** LinuxBCN
- **Tipus:** fitxes — 10 fitxes, camps `arquitectes` i `intervencions[].autors`
- **Canvi:** els noms següents no tenien fitxa (sortien com a «fantasma» a l'editor i no es podien treure) i s'han substituït per la forma que sí que en té:
  - «Pere López i Íñigo» → «Pere López Íñigo» (6 fitxes: conjunt-residencial, conjunt-residencial-gran-via, cunill-orfebres, facultat-de-ciencies-economiques, facultat-de-dret, institucio-cultural-cic)
  - «César Ortiz Echagüe» → «César Ortiz-Echagüe Rubio» (menjadors-de-la-seat)
  - «Enric Rello Roque» → «Enric Rello Roqué» (edifici-doficines-ronda-universitat)
  - «Francisco J. Barba Corsini» → «Francisco Juan Barba Corsini» (edifici-dhabitatges-carrer-tavern, edifici-dhabitatges-mitre)
  - «Josep M. Rovira Gimeno» → «Josep Maria Rovira i Gimeno» (edifici-doficines-ronda-universitat)
- **Duplicats:** on el nom bo ja hi era, les dues línies s'han fusionat en una (7 línies en total). No s'ha esborrat cap text ni cap camp.
- **No tocat:** «Xavier Subías i Fages» es queda com és — no té cap forma equivalent amb fitxa (és de la llista dels 92 pendents).
- **Font de dades:** els títols de la col·lecció `content/ca/arquitectes/` del propi web.
- **Aprovació:** Joan, 19/11/2026 (punt «arquitectes fantasma» del correu d'en Xavi del 19/11).
- **Commit:** el d'aquests canvis a la branca `main`.


### 2026-12-02 18:09 — renom de fitxa «Edifici d’habitatges, carrer Monterols» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `50ba140`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-monterols/` → `/elements/edifici-dhabitatges-monterols-6-8/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:09 — renom de fitxa «Edifici d’oficines, ronda Universitat» → «Edifici d’oficines»

- **Autor del desament:** xaviglobus (commit `ebbd195`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-doficines-ronda-universitat/` → `/elements/edifici-doficines-ronda-universitat-9/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:11 — renom de fitxa «Edifici d’habitatges, carrer Juan de Garay» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `39f0a87`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-juan-de-garay/` → `/elements/edifici-dhabitatges-juan-de-garay-35-ptge-dartemis/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:11 — renom de fitxa «Edifici d’habitatges, carrer Muntaner» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `a2497af`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-muntaner/` → `/elements/edifici-dhabitatges-muntaner-271-273-avenir-35-37/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:11 — renom de fitxa «Edifici d’habitatges, carrer Encarnació» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `4613b58`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-encarnacio/` → `/elements/edifici-dhabitatges-encarnacio-140/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:12 — renom de fitxa «Edifici d’habitatges, carrer Bach 7» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `34c049d`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-bach-7/` → `/elements/edifici-dhabitatges-bach-7/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:14 — renom de fitxa «Edifici d’habitatges, carrer Roger de Flor» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `7d43050`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-roger-de-flor/` → `/elements/edifici-dhabitatges-roger-de-flor-215/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:14 — renom de fitxa «Edifici d’habitatges, carrer Sant Antoni i Maria Claret» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `10fe3aa`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-sant-antoni-i-maria-claret/` → `/elements/edifici-dhabitatges-sant-antoni-maria-claret-318-332/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:14 — renom de fitxa «Edifici d’habitatges, carrer Mallorca» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `decca73`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-mallorca/` → `/elements/edifici-dhabitatges-mallorca-213-enric-granados-42/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-02 18:15 — renom de fitxa «Edifici d’habitatges, avinguda Pedralbes» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `370155d`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-avinguda-pedralbes/` → `/elements/edifici-dhabitatges-avinguda-pedralbes-63/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-03 20:18 — renom de fitxa «Edifici d’habitatges, carrer Compte Borrell» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `69c597e`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-compte-borrell/` → `/elements/edifici-dhabitatges-comte-borrell-205-213/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-03 20:18 — renom de fitxa «Edifici d’habitatges, carrer Freixa» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `f244f7d`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-freixa/` → `/elements/edifici-dhabitatges-freixa-36/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-03 20:18 — renom de fitxa «Edifici d’habitatges, carrer Tavern» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `25355a5`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-tavern/` → `/elements/edifici-dhabitatges-tavern-34-rector-ubach/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-03 20:18 — renom de fitxa «Edifici d’habitatges, carrer Vallmajor» → «Edifici d’habitatges»

- **Autor del desament:** xaviglobus (commit `2ae9bbb`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-dhabitatges-carrer-vallmajor/` → `/elements/edifici-dhabitatges-vallmajor-26-28/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-16 — redireccions de 109 arquitectes: adreça sense accents → adreça amb accents

- **Autor:** Claude, a petició de Joan
- **Tipus:** pàgines d'arquitecte (no són punts dels mapes)
- **Canvi exacte:** s'afegeix `aliases: [/arquitectes/<nom-sense-accents>/]` al front matter de 109 `content/ca/arquitectes/*/_index.md` (els 110 amb accents/diacrítics a l'URL, menys 1 que ja l'tenia). Només insercions: no s'esborra ni es modifica cap altre camp ni text.
- **Motiu:** la versió sense accents (p. ex. `/arquitectes/josep-lluis-sert-i-lopez/`) donava 404 i només funcionava amb l'accent codificat. Ara redirigeix a l'adreça bona.
- **Font de dades:** els noms de les carpetes de `content/ca/arquitectes/`. Cap col·lisió en treure els accents.
- **Aprovació:** Joan, 16/12/2026 («ok»)


### 2026-12-23 08:52 — renom de fitxa «Mercat de la Montserrat» → «Mercat de Montserrat»

- **Autor del desament:** xaviglobus (commit `f2a236e`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/mercat-de-la-montserrat/` → `/elements/mercat-de-montserrat/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-27 19:58 — renom de fitxa «Edifici Collage. Centre Cultural Teresa Pàmies» → «Edifici Collage. Centre Cultural Teresa Pàmies i Jardins d'Ermessenda de Carcassona»

- **Autor del desament:** xaviglobus (commit `660f4ae`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/edifici-collage-centre-cultural-teresa-pamies/` → `/elements/edifici-collage-centre-cultural-teresa-pamies-i-jardins-dermessenda-de-carcassona/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-27 20:04 — conflicte detectat: cal revisar abans de publicar

- **Clau del conflicte:** `383860d`
- **Tipus:** conflicte (pestanya antiga de l'editor o noms duplicats)
- **Detall:**
  - L'adreça /elements/edifici-collage-centre-cultural-teresa-pamies/ és alhora una pàgina (content/ca/elements/edifici-collage-centre-cultural-teresa-pamies.md) i una redirecció de content/ca/elements/edifici-collage-centre-cultural-teresa-pamies-i-jardins-dermessenda-de-carcassona.md.
- **Resultat:** build aturat abans de Hugo; no s'ha esborrat ni mogut res (es manté l'últim desplegament bo)
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026


### 2026-12-29 08:41 — renom de fitxa «Pavelló de la República» → «Pavelló de la República - CRAI Biblioteca de la UB»

- **Autor del desament:** xaviglobus (commit `64d2b8b`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/pavello-de-la-republica-de-1937-replica/` → `/elements/pavello-de-la-republica-crai-biblioteca-de-la-ub/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-29 08:46 — renom de fitxa «Biblioteca / CRAI de la Ciutadella. Dipòsit de les Aigües – Universitat Pompeu Fabra» → «Biblioteca CRAI de la Ciutadella UPF - Dipòsit de les Aigües»

- **Autor del desament:** xaviglobus (commit `e41ac35`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/biblioteca-crai-de-la-ciutadella-diposit-de-les-aigues-universitat-pompeu-fabra/` → `/elements/biblioteca-crai-de-la-ciutadella-upf-diposit-de-les-aigues/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-29 08:51 — renom de fitxa «Pavelló de la República - CRAI Biblioteca de la UB» → «Pavelló de la República - Biblioteca CRAI de la UB»

- **Autor del desament:** xaviglobus (commit `34b45f2`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/pavello-de-la-republica-crai-biblioteca-de-la-ub/` → `/elements/pavello-de-la-republica-biblioteca-crai-de-la-ub/`
- **Resultat:** aplicat
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-29 20:10 — renom de fitxa «Biblioteca Poble Sec – Francesc Boix» → «Biblioteca Poble-sec – Francesc Boix»

- **Autor del desament:** xaviglobus (commit `1be0342`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/biblioteca-poble-sec-francesc-boix/` → `/elements/biblioteca-poble-sec-francesc-boix/`
- **Resultat:** sense canvi d'adreça (el títol nou dóna la mateixa adreça)
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada


### 2026-12-30 16:43 — renom de fitxa «Recircular l'Eixample (Mercat i Biblioteca Sagrada Família)» → «Biblioteca Sagrada Família - Josep Maria Ainaud de Lasarte»

- **Autor del desament:** xaviglobus (commit `5e35633`)
- **Tipus:** fitxa
- **Adreça antiga → nova:** `/elements/biblioteca-sagrada-familia-josep-maria-ainaud-de-lasarte/` → `/elements/biblioteca-sagrada-familia-josep-maria-ainaud-de-lasarte/`
- **Resultat:** sense canvi d'adreça (el títol nou dóna la mateixa adreça)
- **Aprovació:** automàtic — regla aprovada per Joan 17/11/2026
- **Commit del robot:** el commit `auto:` que porta aquesta mateixa entrada
