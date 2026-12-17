# Fer un canvi al web: de l'editor a producció

**Data:** 17/12/2026
**Per a:** editors de continguts d'El Globus Vermell (Xavi i equip)
**Versió web:** `/admin/com-es-publica/` (aquesta és la font; el web se'n deriva)
**Estat:** redactat mentre el web encara viu a les proves. Descriu el funcionament
previst un cop el web sigui al servidor de producció (el traspàs de domini).

> **Mentre el web visqui a les proves**, no hi ha segon pas: desar ja ho publica tot al
> web de proves (`https://112books.github.io/guiesbarcelona-elglobusvermell/`). El
> pas de «Publica a producció» arriba amb el traspàs.

---

## 1. El recorregut en un cop d'ull

1. **Escrius** a l'editor (`/admin/cms`). Desar vol dir desar un canvi.
2. **El canvi queda al repositori** (GitHub, branca `main`). El web no es perd mai: tot
   el que hi ha és aquí, i es pot recuperar.
3. **Al web de proves** (staging) apareix tot sol en 1-2 minuts.
4. **Tu decideixes** si ja està bé: al panell `/admin` hi ha el botó **«Publica a
   producció»**. Fins que no el prems, el web públic no es mou.
5. **Producció** (`https://guiesbarcelona.elglobusvermell.org/`) es refresca amb el que
   hi havia desat en aquell moment, en 1-2 minuts.

**La regla d'or: desar no és publicar.** Desar dona el canvi a les proves; publicar el
dona a la gent. Els dos passos els fas tu, sense haver d'avisar ningú.

## 2. Fer un canvi, pas a pas

1. Entra a l'editor (`/admin/cms`).
2. Obre la fitxa o la pàgina que vols canviar.
3. Fes el canvi i clica **Save**.
4. Espera un parell de minuts i obre el web de proves
   (`https://112books.github.io/guiesbarcelona-elglobusvermell/`).
5. Mira què has canviat: la fitxa, com surt al mapa, a la llista, a la cerca.
6. Si et conveç, ves a `/admin` i clica **«Publica a producció»**.
7. Al cap d'un parell de minuts ja és al web públic. Recarrega la pàgina (`Cmd+Maj+R`
   o `Ctrl+F5`) si no el veus tot seguit.

## 3. Què passa amb cada tipus de canvi

| Canvi | Al web de proves | Al web públic |
|---|---|---|
| Text, foto o coordenades d'una fitxa | 1-2 min | quan prems «Publica a producció» |
| Fitxa nova | 1-2 min | igual |
| Marcar una fitxa com a **Esborrany** | desapareix del web | desapareix del web (també a producció, en el següent publicat) |
| Canvi de títol d'una fitxa o d'un arquitecte | 1-2 min; el web reordena l'adreça i deixa una redirecció de l'antiga | igual que a proves |
| Foto nova | es redueix sola (màx. 1600 px i 400 KB) i es generen les mides petites | igual |
| Pàgina d'un plànol-guia | 1-2 min | quan prems «Publica a producció» |
| Esborrar una fitxa | **no es fa mai des de l'editor** | — |

## 4. Publicar a producció

- **Qui:** qui tingui accés al panell `/admin`. No cal que ho faci LinuxBCN ni avisar-lo.
- **Quan:** quan vulguis. No hi ha hores ni finestres tancades.
- **Què hi va:** tot el que estigui desat en aquell moment, sigui teu o d'un company.
  Per això val la pena mirar el web de proves abans de prémer.
- **Què mirar abans de prémer:**
  1. que el canvi que volies es vegi bé al web de proves;
  2. que no hi hagi res a mitges: si alguna fitxa està en obres, marca-la com a
     **Esborrany** abans de publicar;
  3. que el control automàtic d'accessibilitat (a la pestanya *Actions* de GitHub,
     «Accessibilitat (pa11y-ci)») hagi sortit bé. Si surt en vermell, avisa'ns abans
     de publicar.

## 5. Si alguna cosa va malament

| Què passa | Què fas |
|---|---|
| Has canviat una cosa i no era això | Torna a editar-la i desa. El canvi dolent queda corregit a les proves i, quan publiquis, a producció |
| Has publicat alguna cosa que no tocava | Marca la fitxa com a **Esborrany** (desapareix del web) i avisa LinuxBCN: es pot tornar enrere del tot |
| El canvi no es veu al cap de 5 minuts | Recarrega sense memòria cau. Si segueix igual, avisa LinuxBCN amb el nom de la fitxa |
| L'editor no carrega o el token ha caducat | El token caduca al cap d'un any; se'n genera un de nou seguint la guia de l'editor |

## 6. Permisos i accessos

| Qui | Què pot fer |
|---|---|
| Editors (equip d'El Globus Vermell) | Editar, desar, veure el web de proves i **publicar a producció** |
| LinuxBCN | El mateix, més: el servidor, els automatismes, les còpies de seguretat i la tornada enrere |

Per editar cal un compte de GitHub convidat al repositori i el token personal (PAT) que
descriu la guia de l'editor.

## 7. Preguntes freqüents

**He desat un canvi i no surt al web públic.** És normal: el has desat a les proves. Ves
a `/admin` i clica «Publica a producció».

**Quant tarda?** Al web de proves, 1-2 minuts. A producció, 1-2 minuts des que prems.

**Puc publicar si tinc una fitxa a mitges?** Sí, però sortirà tal com la tinguis. Si no
la vols publicar encara, marca-la com a Esborrany abans de prémer.

**I si un company està editant una altra fitxa?** No passa res: cada fitxa es desa pel
seu compte i els canvis es sumen. L'últim que desa sobre la mateixa fitxa és el que val.

**Esborrar una fitxa?** No es fa mai: s'usa **Esborrany**, que la treu del web sense
perdre'n les dades.

**Des que publico, ja no s'hi pot tocar?** Sí que s'hi pot tocar: cada canvi nou torna a
fer el mateix camí (proves → publicar).

## 8. Annex tècnic

- **Repositori:** `112books/guiesbarcelona-elglobusvermell`, branca `main`.
- **Editor:** Sveltia CMS (`/admin/cms`), que desa fent un *commit* a `main`.
- **Automatismes a cada `push` a `main`:**
  - *Renomena fitxes i arquitectes* (`scripts/renom.py`): si canvia un títol, reordena
    adreces, `aliases` i fitxes abans de construir, i envia un avís per correu.
  - *Redimensiona les imatges*: `redimensiona-imatges.py`, `genera-portades-mitjanes.py`,
    `genera-dims-imatges.py`.
  - *Deploy → GitHub Pages*: construeix amb `--environment staging` i publica el web de
    proves (noindex).
  - *Accessibilitat (pa11y-ci)* i *Verificació de números*.
- **Publicació a producció (en muntar el traspàs):** workflow manual `workflow_dispatch`
  *Publica a producció* que construeix amb `--environment production` i copia el
  resultat al servidor per `rsync` (SSH, secrets de GitHub). El botó «Publica a
  producció» del panell `/admin` dispara aquest workflow.
- **Tornada enrere:** es conserva l'última versió bona al servidor (dues carpetes i un
  enllaç simbòlic) i, si cal, es torna a executar el workflow des d'un *commit*
  anterior. Els canvis desfets també es poden revertir des del repo.
- **Pendent de muntar abans del traspàs:** el workflow *Publica a producció*, el botó al
  panell `/admin`, i el pas de `deploy-prod.yml` de `staging` a `production`
  quan el web ja visqui al servidor.
