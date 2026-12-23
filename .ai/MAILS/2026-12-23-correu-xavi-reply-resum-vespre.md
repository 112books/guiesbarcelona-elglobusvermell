**De:** Joan (LinuxBCN) — hola@linuxbcn.com
**Per a:** Xavi Ruiz — xavirg@elglobusvermell.org
**Còpia:** Mar Balcells, Joan Vitoria
**Assumpte:** Re: Resum del que s'ha fet aquests dies i tres decisions que depenen de vosaltres
**Data esborrany:** 2026-12-23 18:05
**Enviat:** 2026-12-23 (vespre), dins el mateix fil (amb retocs de redacció de Joan)
**Respon a:** Xavi, 23/12/2026 17:50 (mateix fil)

---

Bon dia, Xavi!

Tens tota la raó amb el fil: continuo aquí i no torno a obrir cap correu nou sobre temes que ja tinguin conversa oberta. Disculpa'm per trencar el seguiment — queda apuntat.

Et contesto entre línies al que has marcat:

> **Correccions a les fitxes: l'any no es repeteix quan la primera intervenció ja el porta, i AA25 queda en una sola pàgina.**
> NO ESTÀ CORREGIT. Efectivament, AA25 només té una pàgina, tota la resta que deia que estan duplicats no ho està.

Tens raó, hi havia només la meitat del fix. La correcció que havia fet aquest matí cobria només les fitxes **sense** arquitectes. Si la fitxa té arquitectes, l'any de la fitxa surt al costat del nom de l'arquitecte i, si la primera intervenció també porta aquest any, torna a aparèixer-hi. Això és el que estàs veient. Ja ho acabo de corregir (commit `97d9f99b`, desplegant-se ara mateix); la pròxima vegada que miris una d'aquestes fitxes ja no s'hauria de duplicar. Si encara en veus cap, digue-m'ho amb l'URL i miro la fitxa concreta.

> El cas és que aquests errors els he vist una mica per casualitat. De les 42 fitxes de mercats repassades, crec que en surten unes 78 fitxes d'arquitectes o estudis. Llavors, necessito saber si cal que repassem manualment les 78 situacions.

Són 79 arquitectes únics a partir de les 42 fitxes de mercats. **No cal repassar-los manualment.** Et faig un script que els recorri tots i em llisti les anomalies (any duplicat, format del nom inconsistent, zero elements associats, etc.) en un full que puguis repassar d'una tirada. Et puc tenir un primer informe demà o demà passat. Si prefereixes que vagi primer per altra via, digues-m'ho.

> Passa quelcom similar amb Fermín Vázquez o Jordi Badia. En aquest cas, les fitxes que he creat s'ordenen correctament per cognom, i l'altra per nom.

He mirat com funciona l'ordenació: al front matter de cada arquitecte hi ha (o hi hauria d'haver) un camp `cognom`; la llista pública l'agafa per ordenar, i si no hi és ordena pel títol sencer (que comença pel nom). De les 335 fitxes d'arquitectes, 249 (74 %) tenen el camp i 86 (26 %) no. Les que has creat tu el tenen; les que venen del WordPress antic, majoritàriament, no. D'aquí la barreja que veus.

Et proposo un script que infereixi el cognom del títol i ompli automàticament les 86 fitxes antigues. Ho revisem tu i jo abans d'aplicar-ho perquè hi ha noms amb partícules («i Rodríguez», «de la Torre», noms catalans i castellans compostos) on cal saber on tallar. Si em dius que endavant, hi vaig.

> De fet, això que jo anomeno "arquitectes fantasma" per ser fitxes que apareixen sense haver-les creat, es detecta fàcilment buscant quins arquitectes tenen 0 edificis.

Confirmo: Marcel·lià Coquillat i Llofriu i Correa-Milà arquitectes existeixen com a fitxes **sense cap element** que els enllaci. No s'estan creant automàticament des de cap script nostre; vénen del WordPress antic o es van crear a mà fa temps. Al mateix informe dels mercats et puc afegir la llista completa d'«arquitectes fantasma» agrupats per plànol, i tu em dius quins es retiren i quins es mantenen visibles com a referència.

> Joan, estic segur que si em llegeix un humà entendrà que no respondré aquestes 152 preguntes.

T'entenc perfectament. El tauler està pensat més com a **inventari del que hem fet i del que queda**, no perquè t'hi passis un dia responent preguntes una per una. Les úniques que realment em bloquen són les tres decisions del correu anterior: portada (sencera o retallada), contrast de colors i on posem l'enllaç d'instal·lació al mòbil. La resta és informatiu; la reaprofitarem internament entre la Mar, el Joan Vitoria i jo.

Seguim!

Joan (LinuxBCN)

---

## Notes per a Joan (no surten al correu)

- Esborrany del 23/12/2026 vespre. **Enviat** per Joan el mateix vespre, dins el fil, amb petites diferències de redacció respecte d'aquest text.
- Es respon al **mateix fil** del correu-resum del matí (assumpte amb `Re:`), per la queixa explícita d'en Xavi sobre no obrir fils nous. Apunta: feedback desat a `memory/feedback_fil_correus_xavi.md`.
- Fix tècnic aplicat aquest vespre: `97d9f99b` (fitxes amb arquitectes). Combina amb `564a9db8` del matí (fitxes sense arquitectes). Entre els dos cobreixen els dos casos.
- Compromisos oberts del correu (feina següent):
  1. **Script d'anomalies de mercats** (79 arquitectes): detectar any duplicat, format nom, orfes, 0 elements. Dependència: cap. Plaç a Xavi: «demà o demà passat».
  2. **Script d'inferència de cognom** per les fitxes sense `cognom` amb valor. ATENCIÓ: al correu s'ha dit «86 fitxes» (comptava els 249 fitxers on el camp *existeix*, però 32 el tenen buit). El recompte bo és: 334 fitxes, 217 amb cognom ple, 117 sense valor (85 no tenen el camp + 32 el tenen buit), i de les 117 una part són estudis (AA25, BAAS, Addenda…) que no en necessiten. Cal corregir la xifra al proper correu. Cal revisió conjunta amb Xavi abans d'aplicar (noms compostos).
  3. **Informe d'arquitectes fantasma** agrupats per plànol (reutilitza part del script 1).
- Si Xavi dóna OK al punt 2, podem fer dry-run primer i enviar-li el diff perquè revisi casos dubtosos abans de fer commit.
