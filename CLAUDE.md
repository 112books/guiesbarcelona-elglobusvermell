# CLAUDE.md — El Globus Vermell · Guies de Barcelona

Guia operativa per a Claude Code en aquest projecte.

## El projecte

**Webapp de guies de Barcelona per El Globus Vermell.** Plataforma interactiva de patrimoni arquitectònic amb mapes (OpenStreetMap/Leaflet) i rutes (OpenRouteService). Migrat de WordPress a Hugo. Sense dependències de Google: mapes propis, analítica privada.

- **Producció:** `https://guiesbarcelona.elglobusvermell.org/`
- **Staging:** `https://112books.github.io/guiesbarcelona-elglobusvermell/`
- **Repositori:** GitHub `112books/guiesbarcelona-elglobusvermell`
- **Contacte client:** LinuxBCN — hola@linuxbcn.com

---

## Stack tècnic

| Capa | Tecnologia |
|------|-----------|
| SSG | Hugo 0.159 extended |
| Tema | Custom `guiesbcn-elglobusvermell` |
| Mapes | OpenStreetMap + Leaflet + OpenRouteService |
| Analítica | GoatCounter (privada) |
| Accessibilitat | pa11y-ci (WCAG 2.1 AA) |
| CI/CD | GitHub Actions (deploy, pa11y, stats, verificació) |
| Deploy prod | GitHub Actions → rsync SSH → VPS Hetzner (automàtic) |
| Deploy staging | GitHub Actions → GitHub Pages (automàtic, noindex) |
| Utilitats | Python 3 (scraping imatges), Bash (scripts editors) |

---

## Entorns

| Entorn | URL | Config |
|--------|-----|--------|
| Local | `http://localhost:1313/` | `config/development/` |
| Staging | `https://112books.github.io/guiesbarcelona-elglobusvermell/` | `config/staging/` |
| Producció | `https://guiesbarcelona.elglobusvermell.org/` | `config/production/` |

---

## Comandos habituals

```bash
# Local
hugo server -D

# Build staging
hugo --minify --environment staging

# Build producció
hugo --minify --environment production

# Publicar (script per a editors, abstrau Git)
./publica-canvis

# Accessibilitat
pa11y-ci --config .pa11yci.json

# Imatges (migració WordPress)
python3 download_images.py
python3 cleanup_logos.py
```

---

## Estructura principal

```
elglobusvermell.org/
├── content/ca/            # Contingut: elements, arquitectes, publicacions
├── config/{entorn}/       # Config Hugo per entorn (baseURL, robots.txt, params)
├── themes/guiesbcn-*/     # Tema Hugo personalitzat
├── static/
│   ├── img/elements/      # Fotos patrimoni (880 MB, excloses de git)
│   ├── pdf/               # Publicacions i guies
│   └── vendor/            # GoatCounter, Chart.js
├── .ai/                   # Documentació interna (arquitectura, decisions)
├── publica-canvis         # Script deploy per a editors
└── .github/workflows/     # deploy-prod, accessibilitat, stats, verifica-numeros
```

⚠️ Excloses de git: `docs/`, `guia-globus-vermell/`, `static/img/elements/Fotos-web-app/`

---

## Convencions

**Commits:** `<type>: <descripció>` (ex: `feat: SpeakableSpec`, `fix(a11y): contrast`)

**Autoria commits:** reescrits a `LinuxBCN <hola@linuxbcn.com>`

**Idioma:** Català (principal) · Anglès i Castellà disponibles però desactivats

**Branca:** `main` (única, protegida) — staging i producció comparteixen branca

---

## Regles operatives

- **El WordPress antic ja no és a producció.** Des del 23/12/2026 el domini `guiesbarcelona.elglobusvermell.org` serveix el web nou (Hugo) des del VPS d'Hetzner. El WordPress queda **desactivat però sencer** a `/var/www/wordpress__3/` (la seva configuració nginx és a `wordpress__3.conf.desactivat`) i amb còpia de seguretat a `/home/yunohost.backup/archives/pre-tall-guiesbarcelona-20261223.tar`. **No s'esborra** fins que el web nou porti uns dies funcionant i Joan ho digui. Qualsevol esborrada, reinstal·lació o canvi d'aquest directori requereix l'OK explícit de Joan.
- **pa11y-ci** s'executa a cada commit — PRs no es mergegen si falla WCAG 2.1 AA
- **Deploy a producció** (VPS Hetzner) i **previsualització** (GitHub Pages, `staging`, noindex) són tots dos automàtics en fer push a `main` (workflow `Deploy → Web (GitHub Pages + servidor)`)
- `./publica-canvis` és el punt d'entrada per als editors (abstrau tot el Git)
- **SRI** per a GoatCounter i Chart.js — no canviar versions sense actualitzar hashes
- `robots.txt` dinàmic: blocat en dev, públic en staging/producció
- **Schema.org:** JSON-LD a cada element (Organization, Article, Place, BreadcrumbList)
- **Tauler de revisió (OBLIGATORI a cada tasca, Joan 22/10):** el document `static/admin/revisio/tasques.json` (publicat a `/admin/revisio/`) s'ha d'actualitzar **a cada tasca que es fa**, no al final de la sessió: marcar com a «fet» el punt que s'ha resolt (amb enllaç per verificar-lo), afegir-hi les **preguntes noves** que sorgeixin i les **funcionalitats** fetes. El 22/12/2026 es va passar un dia a intern; el 23/12/2026 es torna a publicar perquè el client pugui consultar l'estat de totes les tasques en un únic lloc, i es retirarà quan s'acabi el projecte.
- **Després de cada push:** comprovar amb `gh run list` (o `scripts/estat-actions.sh`) que **Deploy → Web (GitHub Pages + servidor)** i **Accessibilitat (pa11y-ci)** han passat. No donar res per acabat fins que estiguin verds, i **preguntar a Joan si el desplegament s'ha vist bé**. Si falla, corregir abans de seguir.
- **Fitxers grans:** no reescriure'ls mai amb lectura+escriptura (l'eina de lectura trunca); fer servir edicions dirigides (`edit`) o comprovar el nombre de línies abans i després.

---

## Control horari

Skill actiu: `time-tracker` (carpeta `gestor-hores`) — registra el temps de treball
per sessió. La definició viu versionada al repo, a
`.agents/skills/gestor-hores/SKILL.md`, i també està enllaçada a
`.claude/skills/gestor-hores` per als entorns que llegeixen skills de projecte.

Per tenir-la disponible en altres màquines o espais de treball:

```bash
scripts/instal·la-gestor-hores.sh            # copia a ~/.agents/skills i ~/.claude/skills
scripts/instal·la-gestor-hores.sh --link     # enllaços simbòlics (s'actualitzen sols)
scripts/instal·la-gestor-hores.sh --uninstall
```

- Logs a `.taques/elglobusvermell.org/YYYY-MM-DD.md` (creat automàticament)
- Comandes: `/time-log [tasca] [hores]`, `/time-report [periode]`, `/time-config [hores] [tarifa]`
- No modificar manualment els fitxers `.taques/` — són append-only
- `.taques/` és gitignored: les dades d'hores són internes i no es publiquen
- **Rendibilitat:** `python3 scripts/resum-tasques.py` (i `--csv`) genera un resum de totes les tasques fetes amb la durada de cadascuna, sense esborrar cap registre
