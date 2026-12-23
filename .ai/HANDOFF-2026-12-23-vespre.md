---
títol: Handoff de la sessió del 23/12/2026 (vespre)
data: 2026-12-23
autor: Joan (LinuxBCN) amb Claude Opus 4.7
estat: actiu
per_a: DeepSeek o qualsevol sessió futura que reprengui la migració
---

# Handoff — 23/12/2026 vespre

Document de traspàs per si la pròxima sessió la fa un altre agent (típicament DeepSeek) o es reprèn més tard sense context. Resumeix què s'ha fet avui, què queda pendent, i, molt important, **què s'ha verificat però no s'ha tocat** perquè o bé depèn del tall de domini o bé espera decisió d'un tercer.

## Resum del vespre

Aquesta sessió (21–23/12) ha aplicat la tanda de retocs demanats per Xavi (correu auditoria del 22/12 i correus del 23/12) i per Mar (tipografia, llicència, peu de pàgina). S'ha tornat a publicar el tauler de revisió (que el 22/12 s'havia internalitzat), s'ha corregit un bug de format a la intro del tauler, i s'han enviat dos correus:

- **A Jorge** (23/12): migració del WordPress a Hetzner + decisions sobre la resta de sites del seu servidor. Fil propi.
- **A Xavi, amb còpia a Mar i Joan Vitoria** (23/12): resum de tasques fetes + tres decisions que depenen d'ells + enllaç al tauler. Fitxer: `.ai/MAILS/2026-12-23-correu-resum-xavi-mar-joanvitoria.md`.

## Estat de la migració del servidor

**Regla intocable (CLAUDE.md:108):** el WordPress de producció a `guiesbarcelona.elglobusvermell.org` NO es toca fins que Joan doni OK explícit del tall. Només es consulta com a font de veritat. Si trobes qualsevol cosa que pugui escriure-hi (plugins, DNS, contingut), atura't i pregunta a Joan.

**Blocant actiu:** esperem resposta de Jorge amb credencials (sudo al servidor nou, decisió sobre la resta de sites). Mentrestant no es pot fer el tall. El correu del 23/12 a Jorge és el darrer moviment.

### Pendents tècnics verificats (NO tocats encara)

Abans del tall de domini tenim sis punts oberts al pla (`.ai/PLA-MIGRACIO-SERVIDOR.md`). He verificat l'estat actual de cadascun. Alguns són canvis segurs d'aplicar ara, d'altres **han d'esperar el tall** perquè els aplicaria abans d'hora i trencaria la preview de staging.

**1. `.github/workflows/deploy-prod.yml:101` — build de staging**

Estat actual: `hugo --minify --environment staging`.

Acció: **NO canviar fins al dia del tall.** Mentre serveixi el WordPress a producció i el GitHub Pages serveixi la preview, el build ha de continuar generant `baseURL` de staging. El dia del tall cal canviar-ho a `--environment production` com a part del mateix PR que activi el CNAME.

**2. `servidor/contacte/envia.php:115` — capçalera X-Mailer**

Estat actual: `'X-Mailer: PHP/' . PHP_VERSION,` enviada en cada correu del formulari de contacte.

Acció: **segur eliminar-ho ja.** Mitigació M5 del pla. Treu la línia sencera. No afecta res que estigui viu avui (el formulari encara no es serveix des del servidor nou).

**3. `config/production/hugo.toml` — `envia_php_url` absent**

Estat actual: la clau no existeix a la config de producció. El tema la necessitarà quan el formulari apunti al PHP nou.

Acció: **segur afegir-ho ja** amb el valor que acabi tenint l'endpoint del servidor nou (p. ex. `envia_php_url = "https://guiesbarcelona.elglobusvermell.org/contacte/envia.php"`). Mentre no es faci el tall, cap pàgina de producció es construeix amb aquesta URL (el build és `--environment staging`), així que posar-ho ara no trenca res.

**4. CNAME — fitxer inexistent**

Estat actual: no hi ha cap fitxer `CNAME` ni a l'arrel ni a `static/`. GitHub Pages serveix amb el domini `112books.github.io`.

Acció: **NO crear fins al dia del tall.** El fitxer `CNAME` és el que farà que GitHub Pages reclami el domini `guiesbarcelona.elglobusvermell.org`. Si es crea abans que es tregui el WordPress, trencaríem producció. El dia del tall: crear `static/CNAME` amb el domini i commitejar-lo juntament amb el canvi de `deploy-prod.yml:101`.

**5. Procediment de test del `mail()` — incomplet**

Estat actual: `.ai/PLA-MIGRACIO-SERVIDOR.md` §5 línia 120 fa un `php -l` però no té un procediment concret per verificar que el formulari envia correus de veritat.

Acció: **segur afegir al pla ja.** Procediment proposat:

```bash
# Un cop desplegat envia.php al servidor nou (user tech, port 21100):
curl -X POST https://guiesbarcelona.elglobusvermell.org/contacte/envia.php \
  -d "nom=Test" -d "email=linuxbcn@gmail.com" \
  -d "missatge=Prova mail() post-migracio"

# Comprovar que ha sortit:
ssh -p 21100 tech@<host> 'sudo tail -50 /var/log/mail.log | grep elglobusvermell'

# Comprovar que ha arribat: mirar bustia de linuxbcn@gmail.com
```

**6. Nomenclatura «Escenari A/B» vs «Pla A/B»**

Estat actual: el pla usa «Escenari A/B» (línies 96, 104, 112, 142, 143) per descriure les dues opcions de topologia del servidor nou (A: YunoHost preservat, B: VPS net). Els correus a Jorge usen «Pla A/B» per referir-se a les dues vies d'obtenir credencials (A: Jorge dóna sudo, B: creem màquina nostra). Són conceptes diferents que coincidien en lletra.

Acció: **no urgent, però convé desambiguar.** Suggereixo renombrar «Pla A/B» dels correus a «Via A/B» o «Camí A/B» a futur, i afegir una nota al pla recordant la diferència. No cal tocar cap correu ja enviat.

## Decisions pendents de tercers (bloquejades)

Aquestes tres són del correu-resum enviat a Xavi/Mar/Joan Vitoria. No es poden fer avançar fins que responguin.

1. **Portada dels plànols-guia a la columna esquerra: sencera o retallada.** Mar diu sencera; Xavi recorda que el retall va sortir d'una reunió interna. Ara mateix queda **retallada**. Decisió: Mar + Xavi + Joan Vitoria.
2. **Contrast de colors general del web.** Decisió: Mar + Joan Vitoria + Laia.
3. **Ubicació de l'enllaç a la guia d'instal·lació al mòbil.** La guia pública ja és a `/instal-la-al-mobil/`. Falta decidir si l'enllaç discret va al peu de pàgina o a la pàgina de Crèdits. Decisió: qualsevol d'ells.

## Què s'ha fet aquest vespre (commitejat)

Tot a `main`, desplegat via GitHub Actions a l'entorn staging (que és el que està viu a GitHub Pages).

- Peu de pàgina: alineació final de les tres columnes, «powered by» alineat amb «Avís legal», logo de l'Ajuntament a la dreta, columna 3 centrada al mòbil.
- Mapa: separació de 48 px entre bloc d'etiquetes i bloc de cerca (`#cerca-filtres { margin-top: var(--espai-a-doble); }`).
- Tauler de revisió: tornat a publicar a `/admin/revisio/` (revertida la internalització del 22/12). Enllaç restaurat al hub d'administrador. Script `estampa_tauler.py` i workflow deploy-prod ajustats.
- Bug del tauler: la intro ara se separa per data i cada entrada queda en un `<p>` propi. Fix a `static/admin/revisio/index.html` (funció `pinta`).
- Entrades noves a `tasques.json`: 4 canvis nous (peu-powered-alineat, peu-mobil-vertical, mapa-separacio-etiquetes-cerca, tauler-reobert) + entrada narrativa de la sessió de vespre.
- Correus: `.ai/MAILS/2026-12-23-correu-xavi-fotos-pwa.md` (resposta a Xavi sobre fotos i PWA), `.ai/MAILS/2026-12-23-correu-resum-xavi-mar-joanvitoria.md` (resum enviat).

## Pròxims passos recomanats

Ordre suggerit si la pròxima sessió vol avançar sense esperar Jorge ni les decisions dels tercers:

1. **Aplicar punts 2, 3, 5 de pendents tècnics** (X-Mailer, `envia_php_url`, procediment mail test). Són segurs i independents del tall.
2. **Documentar la seqüència exacta del dia del tall** com a checklist dins del pla: incloure punts 1 (canvi d'entorn) i 4 (crear CNAME) com a passos ordenats amb l'ordre correcte perquè no caigui producció durant el salt.
3. **Punt 6** (renombrar «Pla A/B» a «Via A/B» als futurs correus). Opcional.

Si arriba resposta de Jorge: seguir el pla principal (`.ai/PLA-MIGRACIO-SERVIDOR.md`). Si arriba resposta de Mar/Xavi/Joan Vitoria sobre les tres decisions: aplicar-les i actualitzar el tauler.

## Fonts

- Pla de migració: `.ai/PLA-MIGRACIO-SERVIDOR.md`
- Correu a Jorge (23/12): `.ai/MAILS/2026-12-23-correu-jorge-migracio.md`
- Correu resum a Xavi/Mar/Joan Vitoria (23/12): `.ai/MAILS/2026-12-23-correu-resum-xavi-mar-joanvitoria.md`
- Correu auditoria de Xavi (22/12): `.ai/MAILS/2026-12-22-correu-xavi-auditoria.md`
- Tauler públic: `/admin/revisio/` (staging: `https://112books.github.io/guiesbarcelona-elglobusvermell/admin/revisio/`)
- Llista completa de tasques pendents (deute llarg): `memory/project_tasques_pendents.md`
