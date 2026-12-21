**Per:** Xavi Ruiz <xavirg@elglobusvermell.org>
**Assumpte:** Re: Colors, filtre per col·lecció, ordenació i etiqueta Poblenou
**Data esborrany:** 2026-12-21

---

Hola, Xavi,

Gràcies pels colors. Ja els tinc anotats i els aplico prest al mapa, als pins i a les etiquetes del filtre. La correspondència amb els plànols del projecte quadra, així que per aquesta part no cal que em verifiquis res més.

Sobre els tres punts que planteges:

1) Filtre per col·lecció. És factible i, de fet, el model de dades ja ho preveu: internament cada publicació té assignades les col·leccions a què pertany (etapes, usos, barris, art). Ho implemento tal com descrius: bloc nou just a sota de PUBLICACIONS, sense el botó (i), botó en gris un cop seleccionat, fa encendre les etiquetes de la col·lecció triada, i excloent (només una col·lecció activa a la vegada; triar-ne una apaga el que hi hagués). Si l'usuari toca una publicació individual, surt del mode col·lecció.

2) Ordenació de les etiquetes de publicacions. Tens raó que ara no segueix un criteri clar; és el que surt per defecte del generador i no és estable. Et proposo tres opcions i tries:

   a) Per any d'edició del plànol (de gatcpac 2016 fins a la revolució tranquil·la 2026).
   b) Alfabètic pel títol.
   c) Ordre manual: m'indiques la seqüència exacta i la fixem al fitxer de configuració.

Per defecte, jo deixaria (a) perquè té lògica narrativa i es manté sol, però si vols control total trio (c) i m'envies la llista ordenada.

3) Poblenou a dues línies. El motiu tècnic és aquest: el codi parteix el títol per "punt-espai", i el títol "Jardins interiors d'illa de l'Eixample. Barcelona" té aquest punt abans de Barcelona, per això es parteix bé. El títol del Poblenou té una coma: "El patrimoni industrial del Poblenou, Barcelona", i per això queda tot en una sola línia.

La solució més neta és canviar la coma per un punt, deixant el títol com:

   "El patrimoni industrial del Poblenou. Barcelona"

Si prefereixes mantenir la coma a altres llocs de la web i només canviar-ho a l'etiqueta del filtre, també ho puc fer amb un camp a part per al títol del mapa. Em dius quina via prefereixes.

Quedo a l'espera dels altres dos correus que menciones, sobre el peu de pàgina i el format d'alguns textos.

Seguim!

Joan
