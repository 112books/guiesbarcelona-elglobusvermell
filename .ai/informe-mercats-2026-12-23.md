# Informe d'anomalies — fitxes de Mercats i els seus arquitectes

- Data: 2026-12-23
- Publicació: `mercats` (42 fitxes d'edifici)
- Arquitectes únics referenciats: 79
- Generat amb: `python3 scripts/audita-mercats.py`

## Resum

| Comprovació | Casos |
|---|---|
| Fitxes amb l'any repetit (fitxa + intervenció) | 39 |
| Fitxes amb un arquitecte repetit | 0 |
| Referències a arquitecte sense fitxa (enllaç trencat) | 1 |
| Noms referenciats que no són el títol de la fitxa | 0 |
| Fitxes amb camps buits | 34 |
| Arquitectes dels mercats sense `cognom` | 22 |
| Arquitectes dels mercats amb 0 elements | 0 |
| Arquitectes fantasma a tot el web | 5 |
| Referències orfes a tot el web (noms sense fitxa) | 119 |
| Fitxes d'edifici amb alguna referència orfa | 109 |
| Fitxes d'arquitecte amb el mateix enllaç de COAC | 1 |

## 1. Any repetit (fitxa + primera intervenció)

El web ja no el mostra dues vegades des del fix del 23/12 (commits `564a9db8` i `97d9f99b`).
La dada no cal tocar-la: la fitxa té l'any de l'edifici i la intervenció té el seu any.

- el-born-muhba-mercat-del-born
- illa-dequipaments-fort-pienc
- mercat-de-canyelles
- mercat-de-ciutat-meridiana
- mercat-de-felip-ii
- mercat-de-galvany
- mercat-de-la-barceloneta
- mercat-de-la-boqueria
- mercat-de-la-concepcio
- mercat-de-la-guineueta
- mercat-de-la-llibertat
- mercat-de-la-merce
- mercat-de-la-sagrada-familia
- mercat-de-la-trinitat
- mercat-de-la-vall-dhebron-teixonera
- mercat-de-les-corts
- mercat-de-les-tres-torres
- mercat-de-lesseps
- mercat-de-montserrat
- mercat-de-nuria
- mercat-de-provencals
- mercat-de-sant-andreu
- mercat-de-sant-antoni
- mercat-de-sant-gervasi
- mercat-de-sant-marti
- mercat-de-santa-caterina-i-habitatges-per-ancians
- mercat-de-sants
- mercat-de-sarria
- mercat-del-besos
- mercat-del-bon-pastor
- mercat-del-carmel
- mercat-del-clot
- mercat-del-guinardo
- mercat-del-ninot
- mercat-del-poblenou
- mercat-delabaceria
- mercat-dhorta
- mercat-dhostafrancs
- placa-i-mercat-de-la-marina

## 2. Arquitecte repetit dins la mateixa fitxa

Cap cas.

## 3. Referències a arquitecte sense fitxa (enllaç trencat)

El web enllaça `arquitectes/<slug>/`; si el nom no coincideix amb cap fitxa, l'enllaç no porta enlloc.

| Fitxa d'edifici | Nom a la fitxa | Fitxa que li correspondria (aproximada) |
|---|---|---|
| mercat-de-la-vall-dhebron-teixonera | "BAAS Jordi Badia" | Jordi Badia i Rodríguez (`jordi-badia-i-rodriguez`) |

## 4. Noms referenciats que no són el títol de la fitxa

Cap cas.

## 5. Fitxes amb camps buits

- **flors-de-la-rambla**: any, foto, intervencions
- **mercat-de-canyelles**: descripcio, foto
- **mercat-de-ciutat-meridiana**: descripcio, foto
- **mercat-de-felip-ii**: descripcio
- **mercat-de-la-boqueria**: descripcio
- **mercat-de-la-concepcio**: descripcio
- **mercat-de-la-guineueta**: descripcio
- **mercat-de-la-llibertat**: descripcio
- **mercat-de-la-merce**: descripcio
- **mercat-de-la-sagrada-familia**: descripcio, foto
- **mercat-de-la-trinitat**: descripcio, foto
- **mercat-de-la-vall-dhebron-teixonera**: descripcio
- **mercat-de-les-corts**: descripcio
- **mercat-de-lesseps**: descripcio, foto
- **mercat-de-lestrella**: descripcio, foto, intervencions
- **mercat-de-montserrat**: descripcio, foto
- **mercat-de-nuria**: foto
- **mercat-de-provencals**: descripcio, foto
- **mercat-de-sant-andreu**: descripcio
- **mercat-de-sant-gervasi**: descripcio, foto
- **mercat-de-sant-marti**: descripcio, foto
- **mercat-de-santa-caterina-i-habitatges-per-ancians**: descripcio
- **mercat-de-sants**: descripcio
- **mercat-de-sarria**: descripcio, foto
- **mercat-del-besos**: descripcio, foto
- **mercat-del-bon-pastor**: descripcio
- **mercat-del-carmel**: descripcio, foto
- **mercat-del-clot**: descripcio
- **mercat-del-guinardo**: descripcio
- **mercat-del-ninot**: descripcio
- **mercat-del-poblenou**: descripcio
- **mercat-delabaceria**: descripcio, foto
- **mercat-dhorta**: foto
- **mercat-dhostafrancs**: descripcio

## 6. Arquitectes dels mercats sense camp `cognom`

La llista pública ordena pel `cognom`; si és buit, ordena pel títol sencer, que comença pel nom.
Els estudis no en necessiten (es busquen pel nom de l'estudi).

| Arquitecte | Fitxa | Tipus | Cal cognom? |
|---|---|---|---|
| AA25 Arquitectura & Instal·lacions | aa25-arquitectura--installacions | estudi | no (estudi) |
| Addenda Architects | addenda-architects | estudi | no (estudi) |
| B720 Arquitectes | b720-arquitectes | estudi | no (estudi) |
| BAAS Arquitectura | baas-arquitectura | estudi | no (estudi) |
| Bayona-Valero | bayona-valero | estudi | no (estudi) |
| BCQ Arquitectes | bcq-arquitectes | estudi | no (estudi) |
| BOPBAA Arquitectura | bopbaa-arquitectura | estudi | no (estudi) |
| Cantallops-Vicente | cantallops-vicente | estudi | no (estudi) |
| Carme Pinós i Desplat | carme-pinós-i-desplat | — | sí |
| Comas-Pont Arquitectes | comas-pont-arquitectes | estudi | no (estudi) |
| EMBT | embt | estudi | no (estudi) |
| Flexo Arquitectura | flexo-arquitectura | estudi | no (estudi) |
| G56 | g56 | estudi | no (estudi) |
| JG Asociados | jg-asociados | estudi | no (estudi) |
| Josep Llinàs i Carmona | josep-llinàs-i-carmona | — | sí |
| MAP Arquitectes | map-arquitectes | estudi | no (estudi) |
| Mur-Garganté Arquitectes Associats | mur-gargante-arquitectes-associats | estudi | no (estudi) |
| ONA Arquitectes | ona-arquitectes | estudi | no (estudi) |
| PB2 Projecte | pb2-projecte | estudi | no (estudi) |
| Ravetllat-Ribas Arquitectes | ravetllat-ribas-arquitectes | estudi | no (estudi) |
| Valeri Consultors Associats | valeri-consultors-associats | estudi | no (estudi) |
| Varis Arquitectes | varis-arquitectes | estudi | no (estudi) |

## 7. Arquitectes dels mercats amb 0 elements

Cap cas.

## 8. Arquitectes fantasma (0 elements)

Una fitxa amb 0 elements vol dir que cap fitxa d'edifici la té a `arquitectes:` ni a
`intervencions[].autors`. La tercera columna mira si hi ha cap referència orfa (un nom
que surt a les fitxes però que no casa amb cap fitxa) que s'hi assembli: si n'hi ha,
el més probable és que les dues coses es resolguin canviant el nom a les fitxes.

| Arquitecte | Fitxa | Tipus | Referència orfa que s'hi assembla |
|---|---|---|---|
| Anna Llonch Sentis | anna-llonch-sentis | — | "Franc Llonch" → conjunt-dhabitatges-illa-glories; "Ana Molino + Sergi Godia" → rambla-de-sants-jardins-elevats-de-sants |
| Jaume Bernadas Mir | jaume-bernadas-mir | — | "Jaume Bernadas" → fabrica-de-llorenc-pons-i-clerch; "Jaume Graells" → biblioteca-poble-sec-francesc-boix, jardi-dels-drets-humans; "Domènec Boada Piera" → casa-lluis-cairo, edifici-dhabitatges-maquinista |
| Josep Anglès Pascual | josep-anglès-pascual | — | "Josep Anglès" → estudis-industrials; "Josep Lluís Canosa" → biblioteca-francesc-candel; "Josep A. Capdevila" → olis-pallares |
| Josep Maria Gil i Guitart | josep-maria-gil-i-guitart | — | "Josep Maria Julià" → via-julia; "Josep Maria Subirachs" → evocacio-marinera; "Josep Vila i Bayó" → biblioteca-horta-can-mariner |
| Mariano Romaní Rius | mariano-romaní-rius | — | "Mariano Romano Rius (?)" → galetes-i-xocolata-solsona-i-rius; "Ricard Pérdigo i Tomàs Rodríguez" → biblioteca-nou-barris-aurora-diaz-plaja; "Antoni Audet" → botiga-cottet |

## 9. Referències orfes a tot el web (noms sense fitxa)

119 noms diferents, que surten a 109 fitxes d'edifici. Cada un és un enllaç que al web
no porta enlloc (o que crea una pàgina d'arquitecte buida).

| Nom a la fitxa | Fitxes d'edifici | Fitxa més semblant |
|---|---|---|
| Albert Viaplana | 1 (centre-darts-santa-monica) | Albert Viaplana i Veà (`albert-viaplana-i-veà`) |
| Alumnes de Ciutat Vella | 1 (mitgera-dels-objectes) | — |
| Amadeu Llopart | 1 (casino-lalianca-del-poblenou) | Amadeu Llopart i Vilalta (`amadeu-llopart-i-vilalta`) |
| Ana Molino + Sergi Godia | 1 (rambla-de-sants-jardins-elevats-de-sants) | Ana Molino Roca (`ana-molino-roca`) |
| Antoni Audet | 1 (botiga-cottet) | Antoni Casellas (`antoni-casellas`) |
| Antoni de Moragas i Spa | 1 (piscina-de-salts-de-montjuic) | Antoni de Moragas i Gallissà (`antoni-de-moragas-i-gallissà`) |
| Antoni Falguera | 1 (antic-montepio-de-sant-pere) | Antoni Falguera i Sivilla (`antoni-falguera-i-sivilla`) |
| Antoni Vilanova i Eduard Simó | 1 (can-gili-nou) | — |
| Arriola & Fiol Arquitectes i Beverly Pepper | 1 (parc-de-lestacio-del-nord) | Arriola & Fiol Arquitectes (`arriola--fiol-arquitectes`) |
| BAAS Jordi Badia | 1 (mercat-de-la-vall-dhebron-teixonera) | Jordi Badia i Rodríguez (`jordi-badia-i-rodriguez`) |
| Bach-Mora | 1 (escola-josep-maria-jujol) | — |
| Barrio Peraire | 1 (placa-soller-i-ateneu-la-bobila) | — |
| Beatriz Borque | 1 (jardins-antonia-vilas) | Beatriz Borque Badenas (`beatriz-borque-badenas`) |
| Bernardo de Solá | 1 (via-julia) | Bernardo de Solá Susperregui (`bernardo-de-solá-susperregui`) |
| Beth Galí | 1 (fossar-de-la-pedrera) | Beth Galí i Camprubí (`beth-galí-i-camprubí`) |
| Blanch & Conca | 1 (can-gili-vell) | — |
| Cabrera | 1 (biblioteca-collserola-josep-miracle) | — |
| Carles Enrich | 2 (entorns-del-rec-comtal, torre-de-bombers) | Carles Enrich Giménez (`carles-enrich-giménez`) |
| Carles Martínez | 1 (edifici-dhabitatges-joan-de-borbo-38) | Carles Martínez i Sánchez (`carles-martínez-i-sánchez`) |
| Carlos Martínez Sánchez | 1 (ca-lilla) | Carles Martínez i Sánchez (`carles-martínez-i-sánchez`) |
| Claudi Gil | 1 (gasometre) | Claudi Gil i Serra (`claudi-gil-i-serra`) |
| Clotet-Paricio | 1 (habitatges-diagonal-mar-illa-de-la-llum) | Clotet, Paricio & Associats (`clotet-paricio--associats`) |
| Conxita Balcells | 1 (habitatges-per-a-joves) | Conxita Balcells i Blesa (`conxita-balcells-i-blesa`) |
| Correa-Milà | 1 (seu-central-de-la-diputacio-de-barcelona) | Correa Milà Arquitectes (`correa-mila-arquitectes`) |
| Daniel Molina (Som Habitat) | 1 (can-pico-biciclot) | — |
| Daniel Navas | 1 (parc-can-sabate) | Daniel Navas Lorenzo (`daniel-navas-lorenzo`) |
| Diversos estudis | 1 (eixos-verds-de-leixample-superilla) | — |
| Domènec Boada Piera | 2 (casa-lluis-cairo, edifici-dhabitatges-maquinista) | — |
| Elies Rogent | 1 (esglesia-de-sant-miquel-del-port) | — |
| Flores & Prats | 1 (cooperativa-pau-i-justicia-sala-beckett) | — |
| Franc Llonch | 1 (conjunt-dhabitatges-illa-glories) | — |
| Garcés-Sòria | 1 (cosmocaixa-barcelona) | Garcés-Sòria Arquitectes (`garcés-sòria-arquitectes`) |
| Gdmas (Maite Hernando i Sara Galmán) | 1 (graner) | — |
| Gil | 1 (aparthotel-citadines) | Bonell i Gil Arquitectes (`bonell-i-gil-arquitectes`) |
| Gustau Gili | 1 (poliesportiu-municipal-camp-del-ferro) | Gustau Gili Galfetti (`gustau-gili-galfetti`) |
| Imma Jansana | 1 (parc-can-sabate) | Imma Jansana Ferrer (`imma-jansana-ferrer`) |
| Institut de Cultura i Biblioteca Popular per a la Dona. Josep Fontserè i Mestre | 1 (biblioteca-francesca-bonnemaison) | Josep Fontserè i Mestre (`josep-fontsere-i-mestre`) |
| J. Domènech | 1 (naus-de-la-familia-ametller) | Josep Domènech i Estapà (`josep-domènech-i-estapà`) |
| J. Rodríguez | 1 (cooperativa-la-flor-de-maig-sucursal) | Germà Rodríguez Arias (`germà-rodríguez-arias`) |
| Jaime Pastor | 1 (edifici-dhabitatges-dotacionals-greenhuse) | Jaime Pastor Valbuena (`jaime-pastor-valbuena`) |
| Jaume Arderiu i Tomàs Morató (A+M Arquitectes) | 1 (ca-lalier) | — |
| Jaume Artigues i Miquel Roig | 1 (passeig-maritim-de-la-barceloneta) | — |
| Jaume Bernadas | 1 (fabrica-de-llorenc-pons-i-clerch) | Jaume Bernadas Mir (`jaume-bernadas-mir`) |
| Jaume Graells | 2 (biblioteca-poble-sec-francesc-boix, jardi-dels-drets-humans) | — |
| Joan Amigó | 1 (colonia-bausili) | Joan Amigó i Barriga (`joan-amigó-i-barriga`) |
| Joan Arias | 1 (48-habitatges-i-centre-civic) | Joan Arias i Roig (`joan-arias-i-roig`) |
| Joan Barba | 1 (galetes-vinas-la-galeta) | Joan Barba i Balanzó (`joan-barba-i-balanzó`) |
| Joan Barba. c | 1 (filatura-el-canem) | Joan Barba i Balanzó (`joan-barba-i-balanzó`) |
| Joaquim Vilaseca | 1 (facultat-de-nautica) | Joaquim Vilaseca Rivera (`joaquim-vilaseca-rivera`) |
| Jordi Badia (BAAS) | 1 (tallers-oliva-artes) | Jordi Badia i Rodríguez (`jordi-badia-i-rodriguez`) |
| Jordi Campanillas | 1 (biblioteca-francesca-bonnemaison) | Jordi Campanillas Pinós (`jordi-campanillas-pinós`) |
| Jordi Garcés | 1 (el-sucre) | Jordi Garcés i Brusés (`jordi-garcés-i-brusés`) |
| Jordi Henrich | 1 (passeig-maritim-de-la-barceloneta) | — |
| Jordi Pla | 1 (filatura-el-canem) | — |
| Josep A. Capdevila | 1 (olis-pallares) | Josep Maria Julià i Capdevila (`josep-maria-julià-i-capdevila`) |
| Josep Anglès | 1 (estudis-industrials) | Josep Anglès Pascual (`josep-anglès-pascual`) |
| Josep Benedicto i Rovira i Agustí Mateos Duch | 1 (palau-de-mar-magatzems-generals-de-comerc) | — |
| Josep Font i Gumà i Josep M. Jujol | 1 (biblioteca-de-lateneu-barcelones) | — |
| Josep Llinàs | 1 (can-jaumandreu-vapor-de-la-llana) | Josep Llinàs i Carmona (`josep-llinàs-i-carmona`) |
| Josep Lluís Canosa | 1 (biblioteca-francesc-candel) | Josep Lluís Mateo i Martínez (`josep-lluís-mateo-i-martínez`) |
| Josep Lluís Mateo | 3 (can-felipa, centre-de-convencions-internacional-de-catalunya-ccib, …) | Josep Lluís Mateo i Martínez (`josep-lluís-mateo-i-martínez`) |
| Josep M. Fargas | 1 (fabrica-dalbert-musteros) | Josep Maria Fargas i Falp (`josep-maria-fargas-i-falp`) |
| Josep M. Julià | 1 (biblioteca-vapor-vell) | Josep Maria Julià i Capdevila (`josep-maria-julià-i-capdevila`) |
| Josep Maria Julià | 1 (via-julia) | Josep Maria Julià i Capdevila (`josep-maria-julià-i-capdevila`) |
| Josep Maria Subirachs | 1 (evocacio-marinera) | Josep Maria Subirachs i Sitjar (`josep-maria-subirachs-i-sitjar`) |
| Josep Masdeu | 2 (can-pico-biciclot, casa-miquel) | Josep Masdéu i Puigdemasa (`josep-masdéu-i-puigdemasa`) |
| Josep Vila i Bayó | 1 (biblioteca-horta-can-mariner) | Josep Mas i Vila (`josep-mas-i-vila`) |
| Juli M. Fossas i Martínez | 1 (yorka-abans-apresto-de-sederias) | Juli Maria Fossas i Martínez (`juli-maria-fossas-i-martínez`) |
| Julio Isamat Vila | 1 (tallers-nuevo-vulcano) | — |
| Llorenç García-Barbón | 1 (huracan-motors-razzmatazz) | Llorenç García-Barbón Fernández de Henestrosa (`llorenç-garcía-barbón-fernández-de-henestrosa`) |
| Llorenç García-Barbón. 1970 | 1 (can-gili-vell) | Llorenç García-Barbón Fernández de Henestrosa (`llorenç-garcía-barbón-fernández-de-henestrosa`) |
| Lluís Clotet i Ignasi Paricio | 1 (biblioteca-crai-de-la-ciutadella-diposit-de-les-aigues-universitat-pompeu-fabra) | Clotet, Paricio & Associats (`clotet-paricio--associats`) |
| Lluís Comerón | 1 (institut-del-teatre) | Lluís Comerón Graupera (`lluís-comerón-graupera`) |
| Lluís Gurina Cuyàs. 1922 | 1 (farinera-la-asuncion) | — |
| Lola Domènech | 1 (edifici-dhabitatges-per-a-4-amics) | Lola Domènech i Oliva (`lola-domènech-i-oliva`) |
| Lussi Studio | 1 (edifici-dhabitatges-per-a-4-amics) | Circular Studio (`circular-studio`) |
| M1441 Arquitectura | 1 (biblioteca-gotic-andreu-nin) | Arquitectura-G (`arquitectura-g`) |
| Manuel Brullet i Alfonso de Luna | 1 (parc-de-recerca-biomedica-de-barcelona) | Alfonso de Luna Colldefors (`alfonso-de-luna-colldefors`) |
| Manuel Raspall i Mallol | 1 (nau-industrial-modernista) | Manuel Joaquim Raspall i Mayol (`manuel-joaquim-raspall-i-mayol`) |
| Manuel Rodríguez Gutiérrez | 1 (la-favorita) | — |
| Mariano Romano Rius (?) | 1 (galetes-i-xocolata-solsona-i-rius) | Mariano Romaní Rius (`mariano-romaní-rius`) |
| Marta Cervelló | 2 (centre-de-convencions-internacional-de-catalunya-ccib, filmoteca-de-catalunya) | Marta Cervelló Casanova (`marta-cervelló-casanova`) |
| Meritxell Inaraja | 1 (la-seca-fundacio-joan-brossa) | Meritxell Inaraja i Genís (`meritxell-inaraja-i-genís`) |
| Miguel Jiménez | 1 (residencia-geriatrica-dhorta) | Miguel Jiménez Eroles (`miguel-jiménez-eroles`) |
| Miquel Mariné | 1 (jardins-antonia-vilas) | Miquel Mariné Núñez (`miquel-mariné-núñez`) |
| Moisés Gallego i Tomàs Morató | 2 (biblioteca-ignasi-iglesias-can-fabra, biblioteca-poblenou-manuel-arranz) | — |
| Neus Solé | 1 (parc-can-sabate) | Neus Solé Casu (`neus-solé-casu`) |
| Núria Monfort | 1 (can-jaumandreu-vapor-de-la-llana) | — |
| Núria Salvadó | 1 (estudis-industrials) | Núria Salvadó Aragonès (`núria-salvadó-aragonès`) |
| OAB (Carlos Ferrater) | 1 (habitatges-vertix) | — |
| Olga Tarrasó | 1 (passeig-maritim-de-la-barceloneta) | — |
| Olga Tarrasó i Jordi Henrich | 1 (pla-de-palau-i-passeig-joan-de-borbo) | — |
| Oliveras Boix | 2 (ateneu-de-fabricacio-de-gracia, casal-de-barri-can-carol) | Oliveras Boix Arquitectes (`oliveras-boix-arquitectes`) |
| Òscar Tusquets | 1 (placa-del-moviment-obrer-skatepark) | Òscar Tusquets Blanca (`òscar-tusquets-blanca`) |
| Pau Monguió | 1 (centre-moral-del-poblenou) | Pau Monguió Fonts (`pau-monguió-fonts`) |
| Pau Vidal | 2 (edifici-dhabitatges-ali-bei, la-chalmeta) | Pau Vidal Pont (`pau-vidal-pont`) |
| Pau Vidal + Vivas Arquitectos | 1 (la-chalmeta) | Vivas Arquitectos (`vivas-arquitectos`) |
| Peris+Toral | 3 (edifici-dhabitatges-dotacionals-greenhuse, edifici-dhabitatges-hpo-living-lattice, …) | Peris+Toral Arquitectes (`peris+toral-arquitectes`) |
| PINEARQ | 1 (parc-de-recerca-biomedica-de-barcelona) | — |
| Piñón | 1 (centre-de-cultura-contemporania-de-barcelona-cccb) | Heliodoro Piñón Pallarés (`heliodoro-piñón-pallarés`) |
| Rafael Moneo | 1 (lauditori) | José Rafael Moneo Vallés (`josé-rafael-moneo-vallés`) |
| Ramon Martí | 1 (residencia-geriatrica-dhorta) | Ramon Martí i Puzo (`ramon-martí-i-puzo`) |
| Ramon Sanabria | 2 (habitatges-socials-al-22, institut-del-teatre) | Ramon Sanabria i Boix (`ramon-sanabria-i-boix`) |
| Ricard Mercader i Aurora Fernández | 1 (biblioteca-montserrat-abello) | — |
| Ricard Pérdigo i Tomàs Rodríguez | 1 (biblioteca-nou-barris-aurora-diaz-plaja) | — |
| Roger Méndez | 1 (escola-dels-encants) | Roger Méndez Badias (`roger-méndez-badias`) |
| Roldán+Berengué | 1 (habitatges-socials-fabra-i-coats) | Roldán+Berengué Arquitectes (`roldán+berengué-arquitectes`) |
| Santiago Bergnes de las Casas. 2010 | 1 (can-gili-nou) | — |
| Santiago Puig | 1 (farinera-la-asuncion) | — |
| SCOB | 1 (skate-park-mar-bella) | SCOB Arquitectura i Paisatge (`scob-arquitectura-i-paisatge`) |
| slowup (Sandra Martín Lara) | 1 (nest-city-lab) | Sandra Martín Lara (`sandra-martín-lara`) |
| Soldevila Soldevila Soldevila Arquitectes | 1 (biblioteca-les-roquetes-rafa-juncadella) | B720 Arquitectes (`b720-arquitectes`) |
| Sumo | 2 (escola-la-mar-bella, villa-urania) | Sumo Arquitectes (`sumo-arquitectes`) |
| Territori24 | 1 (centre-civic-baro-de-viver) | — |
| Tomàs Morató i Moisès Gallego | 1 (can-saladrigas) | — |
| Tonet Sunyer | 1 (biblioteca-clara) | — |
| Toyo Ito Associates | 2 (fira-barcelona, placa-del-moviment-obrer-skatepark) | Toyō Itō (`toyō-itō`) |
| Viaplana | 1 (centre-de-cultura-contemporania-de-barcelona-cccb) | Albert Viaplana i Veà (`albert-viaplana-i-veà`) |
| Víctor Surribas | 1 (tallers-oliva-artes) | — |

## 10. Fitxes d'arquitecte amb el mateix enllaç de COAC

- https://www.arquitecturacatalana.cat/ca/autors/studio-per → Circular Studio (circular-studio), Studio PER (studio-per)
