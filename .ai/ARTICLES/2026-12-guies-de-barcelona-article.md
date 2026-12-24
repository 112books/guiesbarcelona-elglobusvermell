# Una guia per llegir Barcelona: com vam fer el web de Guies de Barcelona amb El Globus Vermell

*Article per a linuxbcn.com · desembre de 2026*

Hi ha projectes que et deixen una feina i n'hi ha que et deixen una manera de treballar. El de les **Guies de Barcelona d'El Globus Vermell** és dels segons. Aquest desembre hem tancat la primera fase: el web que durant anys havia viscut en un WordPress ha passat, en un vespre, al web nou. És una web de patrimoni arquitectònic amb 13 plànols-guia, 654 fitxes d'edifici, 334 d'arquitectes, un mapa amb 653 punts i tota la informació en català. Però la gràcia no és el resultat: és com hi vam arribar.

## El projecte: no era un web, era una eina

El punt de partida no era «fem una web millor». Era una col·lecció de plànols-guia de paper —Barcelona en comarques, la Barceloneta, les biblioteques, les masies, l'arquitectura d'avantguarda, la revolució tranquil·la dels últims quinze anys— que tenien una web que no els feia el pes. El repte era convertir una guia de paper en una eina per llegir la ciutat: que poguessis sortir al carrer amb el mòbil, buscar un edifici pel barri o per l'època, seguir una ruta i descobrir el que no sabies que hi era.

Això vol dir decidir moltes coses que no són tècniques: què és una fitxa, quina informació hi ha de ser, com s'ordenen els arquitectes, com es tracta un edifici que ha tingut cinc reformes. Tot això es fa amb **arquitectes, dissenyadores, il·lustradores i el personal d'El Globus Vermell** a la mateixa taula. El nostre paper no era dictar la solució: era estudiar el projecte, enfocar-lo, fer-hi d'assessors tecnològics i treure'n les possibilitats que no es veuen des de fora. Hi ha hagut proposta arriscada i fora de moda —¿o és arriscat fer servir un generador de webs estàtiques el 2026?— i hi ha hagut discussions que han canviat el rumb del projecte per bé.

Treballar amb aquest equip ha estat un gust. Hi ha un moment en què deixa de ser «client» i «proveïdor» i passa a ser un equip de treball amb un objectiu comú. Es nota quan la feina està ben feta: quan algú proposa una cosa, s'escolta; quan hi ha un dubte, es pregunta; quan alguna cosa no quadra, es diu.

## El repte tecnològic: fer-ho simple sense fer-ho pobre

El web és una aplicació amb una complexitat important: mapes interactius, filtres per època, per tipologia, per barri, per tema, galeries de fotos, cerca instantània, fitxes que es relacionen entre si, i tot això ha de funcionar bé en un mòbil i no dependre de ningú. I ha de ser **programari lliure de dalt a baix** i **sense dependències de Google**: els mapes són OpenStreetMap amb Leaflet i Stadia Maps, l'analítica és GoatCounter (privada, sense galetes de publicitat), les tipografies són locals, el generador és Hugo i el control de versions, Git i GitHub.

Sobre aquesta base vam decidir **Hugo** i no un gestor de continguts clàssic. El motiu és senzill: la web és fonamentalment un munt de contingut que canvia sovint, i no una aplicació amb dades que neixen de l'usuari. Amb Hugo, cada canvi queda al repositori, es construeix sol, es publica sol i, si alguna cosa va malament, hi ha una història per tornar enrere. És una decisió de **rigor**: saber quina eina és la bona per a aquest projecte, i no la que toca per moda.

## Control de tasques: el tauler de revisió

Una cosa que hem après en aquest projecte és que la part tècnica s'encalla quan no s'entén la part humana. Hem muntat un **tauler intern de control de tasques** amb totes les decisions, els canvis fets i les preguntes obertes, cadascuna amb un enllaç directe per verificar-la al web. No és un tràmit burocràtic: és el lloc on la clienta i nosaltres mirem el mateix estat del projecte i fem servir el mateix llenguatge. Les preguntes hi són amb cita literal del que ha demanat el client, que no és un detall: evita malentesos i fa que tot sigui verificable.

## Els resultats, quan tothom hi suma

Aquesta setmana hem fet el pas final: el web nou ha passat a servir-se a la seva adreça de sempre, deixa de dependre del WordPress, i el que abans era una web amb 12 anys d'història passa a ser un lloc lleuger que es construeix sol en dos minuts cada cop que algú desa una fitxa.

I això és el més bonic: **quan tothom hi suma, el resultat creix**. Les fitxes que omplen els arquitectes i les historiadores de l'equip es converteixen en un mapa que es pot consultar des de qualsevol lloc. Les decisions de disseny es converteixen en una manera de llegir la ciutat. El que hem fet nosaltres és posar-hi les eines i les costures perquè tot això es pugui fer sense perdre's.

La setmana que ve comença el repàs amb lupa. Però el web ja és a l'aire, amb el WordPress antic desat en una còpia de seguretat per si mai calgués. Com sempre, seguim.

---

*Guies de Barcelona d'El Globus Vermell: [guiesbarcelona.elglobusvermell.org](https://guiesbarcelona.elglobusvermell.org/)*
