# Proposta de camp `cognom` per a les fitxes d'arquitecte

- Data: 2026-12-23
- Generat amb: `python3 scripts/infereix-cognom.py`
- Fitxes d'arquitecte: 334 · amb `cognom`: 217 · sense `cognom`: 117
- De les que no en tenen: 50 són persones i 67 són estudis (els estudis no en necessiten)
- Proposta automàtica: 39 casos clars i 11 per mirar a mà

## Com funciona

Els noms de pila s'aprenen de les fitxes que ja tenen `cognom` (es treu el prefix del
títol que no és al cognom). Amb aquest vocabulari es proposa el cognom de les altres.
Els estudis (`tipus: estudi`) queden fora: es busquen pel nom de l'estudi.

## Casos clars (39)

| Fitxa | Títol | Cognom proposat |
|---|---|---|
| anna-llonch-sentis | Anna Llonch Sentis | Llonch Sentis |
| carlos-ferrer-kutter | Carlos Ferrer Kutter | Ferrer Kutter |
| carme-pinós-i-desplat | Carme Pinós i Desplat | Pinós i Desplat |
| claudi-gil-i-serra | Claudi Gil i Serra | Gil i Serra |
| daniel-navas-lorenzo | Daniel Navas Lorenzo | Navas Lorenzo |
| eduard-molas-rifà | Eduard Molas Rifà | Molas Rifà |
| emili-lluch | Emili Lluch | Lluch |
| enric-rello-roqué | Enric Rello Roqué | Rello Roqué |
| francesc-de-la-guàrdia-conte | Francesc de la Guàrdia Conte | de la Guàrdia Conte |
| francesc-de-riba-i-salas | Francesc de Riba i Salas | de Riba i Salas |
| francesc-espiau | Francesc Espiau | Espiau |
| jaume-bernadas-mir | Jaume Bernadas Mir | Bernadas Mir |
| javier-sanz-rodriguez | Javier Sanz Rodriguez | Sanz Rodriguez |
| joan-antoni-ballesteros-i-figueras | Joan Antoni Ballesteros i Figueras | Ballesteros i Figueras |
| joan-barba-i-balanzó | Joan Barba i Balanzó | Barba i Balanzó |
| joan-callís | Joan Callís | Callís |
| joan-vallvé-i-creus | Joan Vallvé i Creus | Vallvé i Creus |
| joaquim-romaguera-llach | Joaquim Romaguera Llach | Romaguera Llach |
| jordi-campanillas-pinós | Jordi Campanillas Pinós | Campanillas Pinós |
| josep-anglès-pascual | Josep Anglès Pascual | Anglès Pascual |
| josep-domènech-mansana | Josep Domènech Mansana | Domènech Mansana |
| josep-llinàs-i-carmona | Josep Llinàs i Carmona | Llinàs i Carmona |
| josep-manel-melo-i-cabrera | Josep Manel Melo i Cabrera | Melo i Cabrera |
| josep-maria-casadevall | Josep Maria Casadevall | Casadevall |
| josep-maria-gil-i-guitart | Josep Maria Gil i Guitart | Gil i Guitart |
| josep-maria-ribas-i-casas | Josep Maria Ribas i Casas | Ribas i Casas |
| josep-maria-rovira-i-gimeno | Josep Maria Rovira i Gimeno | Rovira i Gimeno |
| josep-pellicer-i-gambús | Josep Pellicer i Gambús | Pellicer i Gambús |
| josep-puig-i-torné | Josep Puig i Torné | Puig i Torné |
| josé-bori-jensana | José Bori Jensana | Bori Jensana |
| josé-maria-rodríguez-lloveras | José Maria Rodríguez Lloveras | Rodríguez Lloveras |
| llorenç-massana | Llorenç Massana | Massana |
| luis-lacasa-navarro | Luis Lacasa Navarro | Lacasa Navarro |
| manuel-barbero-rebolledo | Manuel Barbero Rebolledo | Barbero Rebolledo |
| manuel-joaquim-raspall-i-mayol | Manuel Joaquim Raspall i Mayol | Raspall i Mayol |
| miquel-niubó-i-munté | Miquel Niubó i Munté | Niubó i Munté |
| rafael-de-la-joya | Rafael de la Joya | de la Joya |
| ramon-pagès | Ramon Pagès | Pagès |
| ricard-de-churruca-dotres | Ricard de Churruca Dotres | de Churruca Dotres |

## Casos per mirar a mà (11)

| Fitxa | Títol | Cognom proposat | Dubte |
|---|---|---|---|
| césar-ortiz-echagüe-rubio | César Ortiz-Echagüe Rubio | César Ortiz-Echagüe Rubio | el primer mot del títol no és cap nom de pila conegut |
| dario-daura | Dario Daura | Dario Daura | el primer mot del títol no és cap nom de pila conegut |
| francisco-juan-barba-corsini | Francisco Juan Barba Corsini | Francisco Juan Barba Corsini | el primer mot del títol no és cap nom de pila conegut |
| gabriel-mora-i-gramunt | Gabriel Mora i Gramunt | Mora i Gramunt | el primer mot del títol no és cap nom de pila conegut |
| ignacio-paricio-i-ansuategui | Ignacio Paricio i Ansuategui | Paricio i Ansuategui | el primer mot del títol no és cap nom de pila conegut |
| judit-masana-padrós | Judit Masana Padrós | Judit Masana Padrós | el primer mot del títol no és cap nom de pila conegut |
| ludovico-barbiano-di-belgiojoso | Ludovico Barbiano di Belgiojoso | Ludovico Barbiano di Belgiojoso | el primer mot del títol no és cap nom de pila conegut |
| mariano-romaní-rius | Mariano Romaní Rius | Mariano Romaní Rius | el primer mot del títol no és cap nom de pila conegut |
| marino-canosa-gutiérrez | Marino Canosa Gutiérrez | Marino Canosa Gutiérrez | el primer mot del títol no és cap nom de pila conegut |
| pia-wortham | Pia Wortham | Pia Wortham | el primer mot del títol no és cap nom de pila conegut |
| van-der-harst | Van der Harst | Van der Harst | el primer mot del títol no és cap nom de pila conegut |

## Estudis sense `cognom` (no cal tocar-los) (67)

| Fitxa | Títol |
|---|---|
| a&eb | A&EB |
| aa25-arquitectura--installacions | AA25 Arquitectura & Instal·lacions |
| addenda-architects | Addenda Architects |
| agence-ter | Agence Ter |
| aia | AIA |
| apocapoc-bcn | apocapoc bcn |
| arquitectura-g | Arquitectura-G |
| arriola--fiol-arquitectes | Arriola & Fiol Arquitectes |
| ateliers-jean-nouvel | Ateliers Jean Nouvel |
| b720-arquitectes | B720 Arquitectes |
| baas-arquitectura | BAAS Arquitectura |
| barceló-balanzó | Barceló Balanzó |
| batlle-i-roig | Batlle i Roig |
| bayona-valero | Bayona-Valero |
| bcq-arquitectes | BCQ Arquitectes |
| boma | BOMA |
| bonell-i-gil-arquitectes | Bonell i Gil Arquitectes |
| bopbaa-arquitectura | BOPBAA Arquitectura |
| cantallops-vicente | Cantallops-Vicente |
| celobert | celobert |
| cierto-estudio | Cierto Estudio |
| circular-studio | Circular Studio |
| clotet-paricio--associats | Clotet, Paricio & Associats |
| cloud-9 | Cloud 9 |
| coll-leclerc | Coll-Leclerc |
| comas-pont-arquitectes | Comas-Pont Arquitectes |
| correa-mila-arquitectes | Correa Milà Arquitectes |
| dataae | DataAE |
| e.-i-j.-rey-fàbregas | E. i J. Rey Fàbregas |
| embt | EMBT |
| ensenyat-tarrida-arquitectes | Ensenyat Tarrida Arquitectes |
| espai-lur | Espai LUR |
| flexo-arquitectura | Flexo Arquitectura |
| g56 | G56 |
| garcés-de-seta-bonet | Garcés-de Seta-Bonet |
| garcés-sòria-arquitectes | Garcés-Sòria Arquitectes |
| harquitectes | HArquitectes |
| haz-arquitectura | Haz Arquitectura |
| jg-asociados | JG Asociados |
| la-boqueria | La Boqueria |
| lacol | Lacol |
| lussi-+-partner-ag | Lussi + Partner AG |
| länk-arquitectes | Länk Arquitectes |
| maio | Maio |
| map-arquitectes | MAP Arquitectes |
| mbm-arquitectes | MBM Arquitectes |
| mur-gargante-arquitectes-associats | Mur-Garganté Arquitectes Associats |
| oab-office-of-architecture-in-barcelona | OAB (Office of Architecture in Barcelona) |
| oliveras-boix-arquitectes | Oliveras Boix Arquitectes |
| ona-arquitectes | ONA Arquitectes |
| op-team-arquitectura | OP Team Arquitectura |
| partner-ag | Partner AG |
| pb2-projecte | PB2 Projecte |
| peris+toral-arquitectes | Peris+Toral Arquitectes |
| prince-smith--son | Prince Smith & Son |
| ravetllat-ribas-arquitectes | Ravetllat-Ribas Arquitectes |
| rcr-arquitectes | RCR Arquitectes |
| roldán+berengué-arquitectes | Roldán+Berengué Arquitectes |
| scob-arquitectura-i-paisatge | SCOB Arquitectura i Paisatge |
| slowup | slowup |
| straddle3 | Straddle3 |
| studio-per | Studio PER |
| sumo-arquitectes | Sumo Arquitectes |
| sv60-cordón--liñán-arquitectos | SV60 Cordón & Liñán Arquitectos |
| valeri-consultors-associats | Valeri Consultors Associats |
| varis-arquitectes | Varis Arquitectes |
| vivas-arquitectos | Vivas Arquitectos |
