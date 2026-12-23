# Respostes rebudes el matí del 23/12/2026

Correus arribats entre les 7:06 i les 7:46. Resum del que diu cadascun i què se n'ha fet.

---

## Mar — estils de text (7:10 i 7:14)

Respon les nou preguntes del correu `.ai/MAILS/2026-12-22-correu-mar-dubtes-estils.md`:

| # | Pregunta | Resposta |
|---|---|---|
| 1 | Mides | **P**: 18 px, interlineat 1,5. **H**: H1 37, H2 28, H3 20 px (44/30/20 també li sembla bé), interlineat 1,15. **N**: 13 px (entre 12 i 14 ja està bé). **a**: 24 px entre blocs, i **48 px per separar capítols** (és l'espai lliure visual entre la base de l'última línia i la part de dalt de la següent). |
| 2 | Tres jerarquies de títol | Sí, i el requadre ja el tenim tret. |
| 3 | Usos de N | Tot el que no és P ni H és **N**. Hi ha casos en majúscules (marcats al PDF). Als crèdits potser una mida diferent, però l'objectiu és unificar al màxim. |
| 4 | Canvis de text del PDF | Són al PDF («guies temàtiques», «Tipologies» per «Usos», «PLÀNOLS-GUIA EN DETALL», «+ INFORMACIÓ» amb N majúscules). |
| 5 | Cantonades rodones | Els **requadres de les dades del projecte en xifres**. |
| 6 | «P bold?» | Només **bold**, sense canviar la mida. |
| 7 | Peu | Ho ha comentat algú de l'equip: cap retoc. |
| 8 | **Llicència** | **BY-NC-SA 4.0.** |
| 9 | Marge lateral | Es queda com està. |

I una petició nova: a **/mapa/**, separació «a» **de 48 px** (o 24 si li sembla excessiu) entre el bloc d'etiquetes i el de cerca.

Segon correu (7:14): «Sí a tot!» i afegeix que **als plànols-guia es posarà la portada completa i no la retallada**.

## Xavi (7:06, 7:24, 7:31, 7:46)

- **Colors:** deixa la decisió en mans de la Mar, en Joan Vitoria i la Laia. → Al tauler, la decisió del contrast passa a aquestes tres persones.
- **Fotos:** pregunta si es poden pujar a màxima resolució perquè el web les redueixi soles. **Sí**: el CI les ajusta a 1.600 px d'ample i 400 KB (comprovat: 5,8 MB → 390 KB; 4,3 MB → 380 KB; 3,7 MB → 361 KB a staging). Respostes a `.ai/MAILS/2026-12-23-correu-xavi-fotos-pwa.md`.
- **App al mòbil (PWA):** pregunta si es pot incorporar ara o és per a una fase posterior. → Resposta: sí, és una *web instal·lable*; la guia ja existeix (`/admin/instal-la-al-mobil/`) i la documentació tècnica és a MDN i web.dev. Bàsic (manifest + icones) és poca feina; el mode sense connexió, per a més endavant. Pendent de decidir on es posa l'enllaç (crèdits o pàgina pròpia).
- **Portades:** recorda que el retall va sortir d'una reunió interna perquè amb dues columnes el logo quedava duplicat. **No s'ha tocat res**: queda a decidir entre ells tres.

## Joan Vitoria (:25)

Envia **totes** les portades dels altres set plànols (1950-1975, Barceloneta, Jardins de l'Eixample, La Marina, Mercats, Poblenou i Tàpies), retocades perquè tinguin **exactament la mateixa mida** que les sis d'ahir. Descarregades a `darreres-portades/` (20 fitxers, tots 1264×1735).

---

## Fet el 23/12 al matí amb aquests correus

- **Portades**: posades les 20 de `darreres-portades/` (7 plànols), regenerades les de 560 px i les petites de 212×300, i `data/imatges_dims.json` actualitzat.
- **Llicència**: **CC BY-SA 4.0 → CC BY-NC-SA 4.0** a tot el web: pàgina de Llicència (reescrita, incloent-hi la pregunta de «puc vendre un producte», que ara és que no), Crèdits, Avís legal i el peu de pàgina. Les fotografies, que ja anaven amb CC BY-NC 4.0 a cada fitxa, es mantenen.
- **Guia de l'editor**: tretes dues notes que enllaçaven amb pàgines de `/admin/` que ja no es publiquen (galeria i «com es fa un canvi»), que donaven 404.
- **Portada sencera als plànols-guia**: demanada per la Mar però posada en dubte per en Xavi; **NO aplicada**, esperant que ho decideixin ells tres.
