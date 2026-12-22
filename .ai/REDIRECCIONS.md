# Redireccions: rutes velles del WordPress → rutes noves

**Data:** 22/12/2026 · **Estat:** mapa generat i verificat sobre el build de producció; les 301 al servidor es posen el dia del tall.

Aquest document és la referència única de les redireccions. Respon tres preguntes: **quines rutes velles existien**, **on van ara** i **com es farà que hi arribin** quan el WordPress ja no hi sigui.

---

## 1. Resum (xifres del build de producció del 22/12/2026)

| | |
|---|---|
| Rutes antigues del WordPress (sitemap del 2/9/2026) | **683** |
| Redireccions al build (pàgines d'àlies) | **906** |
| Àlies amb destí inexistent | **0** |
| Àlies en cadena (un àlies que apunta a un altre àlies) | **0** |
| Rutes antigues sense destí ni àlies | **6** (vegeu § 5) |
| Enllaços interns trencats al web sencer | **0** |

---

## 2. D'on surten les rutes velles

1. **El sitemap del WordPress** (guiesbarcelona.elglobusvermell.org/sitemap.xml), llegit el 2/9/2026 i bolcat a `.ai/MAPATGE-URLS.md` amb les 683 URL i la seva equivalència. És la llista de referència de les rutes velles.
2. **Els `aliases:` del front matter** de cada fitxa, publicació o pàgina (`content/ca/**`). Són les que fan que avui cada ruta vella segueixi funcionant.

Les dues fonts han de coincidir: si una ruta del mapatge no té àlies, surt a § 5.

---

## 3. Com funcionen ara les redireccions (mentre el web és a GitHub Pages)

Hugo genera, per a cada `aliases:`, una **pàgina d'àlies** (`layouts/alias.html`) que es desa a la ruta vella i conté:

- `<meta http-equiv="refresh" content="0; url=<ruta nova>">`
- `<link rel="canonical" href="<ruta nova>">`
- `<meta name="robots" content="noindex">`

O sigui: **la ruta vella respon 200 amb una redirecció de meta refresh**, no amb un 301. A GitHub Pages no es poden fer redireccions de servidor (no hi ha `.htaccess` ni `_redirects`).

**Per què importa:** Google entén el meta refresh com una redirecció, però el senyal de permanència és més feble que el d'un 301, i la pàgina intermèdia apareix a les dades de cerca. **El 301 de debò només es pot fer al servidor** (escenari B, VPS Hetzner) — i és una de les raons per les quals l'escenari B és el recomanat.

---

## 4. El dia del tall: 301 de debò al servidor

El fitxer **servidor/redireccions/nginx-redireccions.conf** porta les **906** regles, una per ruta vella:

    location = /1975-2008/48-habitatges-i-centre-civic/ { return 301 /elements/48-habitatges-i-centre-civic/; }

Com s'instal·la (quan tinguem el `sudo` del servidor, vegeu `.ai/PLA-MIGRACIO-SERVIDOR.md`):

1. Incloure el fitxer **dins del bloc `server`** del subdomini nou, **abans del `try_files`** que serveix el web nou. Les regles són de ruta exacta (`location =`), així que només toquen les URL antigues i no interfereixen amb res més.
2. Passar-ho per `nginx -t` i recarregar.
3. Comprovar una mostra: `curl -I https://guiesbarcelona.elglobusvermell.org/1975-2008/48-habitatges-i-centre-civic/` → `301` cap a `/elements/48-habitatges-i-centre-civic/`.

Els fitxers d'àlies de Hugo **es poden deixar**: si mai es torna a GitHub Pages o es canvia de servidor, la redirecció continua funcionant.

El CSV `servidor/redireccions/redireccions.csv` té les mateixes dades en columnes (`ruta_vella;ruta_nova;tipus;nota`), per si cal revisar-les o passar-les a un altre format.

---

## 5. Les 6 rutes velles sense destí (decisió pendent)

| Ruta vella | Què és | Proposta |
|---|---|---|
| `/avantguarda-1928-1938/adaptacio-dun-convent-per-a-escola-del-cenu/` | Fitxa en **esborrany** | Publicar-la o redirigir-la a `/publicacions/gatcpac/` |
| `/avantguarda-1928-1938/botiga-cottet/` | Fitxa en **esborrany** | ídem |
| `/avantguarda-1928-1938/reforma-de-laula-de-quimica-a-la-ub/` | Fitxa en **esborrany** | ídem |
| `/avantguarda-1928-1938/reforma-dun-atic/` | Fitxa en **esborrany** | ídem |
| `/sitemap.html` | Pàgina del WordPress antic | 301 a `/sitemap.xml` |
| `/wp-statistics-honey-pot-page-2021-09-02-105732/` | Artifacte d'un connector del WordPress | 410 (o deixar 404) |

Les quatre fitxes són les mateixes que surten al tauler de revisió («Quatre fitxes que has editat estan en esborrany»): s'espera la resposta d'en Xavi. **Mentrestant, els seus enllaços antics donaran 404** — no és greu (són quatre pàgines d'un plànol), però convé tancar-ho abans del tall. Les dues últimes són fàcils: són artefactes del WordPress antic i n'hi ha prou amb afegir-les a la llista de redireccions.

---

## 6. Com es manté

- **Quan es canvia el títol d'una fitxa o d'un arquitecte** al CMS, `scripts/renom.py` (al workflow de desplegament) afegeix l'àlies vell automàticament. No cal fer res.
- **Quan es canvia una adreça a mà** (`slug` al front matter, canvi de carpeta), cal afegir a mà l'adreça vella a `aliases:`.
- **Control abans de cada lliurament** (o cada cop que es toqui un títol):

      hugo --minify --environment production -d /tmp/audit-prod
      python3 scripts/audita-prellancament.py --build /tmp/audit-prod        # enllaços, imatges, sitemap, JSON-LD
      python3 scripts/mapa-redireccions.py --build /tmp/audit-prod --escriu  # mapa + regles nginx

El primer dirà si queda cap enllaç trencat; el segon, si queda cap ruta vella sense destí i si algun àlies apunta a un lloc que no existeix.

---

## 7. Fet en aquesta tongada (22/12/2026)

- Escrits els dos scripts: `scripts/audita-prellancament.py` i `scripts/mapa-redireccions.py`.
- Generats `servidor/redireccions/redireccions.csv` i `servidor/redireccions/nginx-redireccions.conf`.
- **4 àlies nous** per a rutes que donaven 404: `/arquitectes/a&eb/`, `/arquitectes/albert-viaplana/`, `/arquitectes/prince-smith-son/` (el bo és `prince-smith--son`) i `/arquitectes/sv60-cordón-liñán-arquitectos/` (el bo porta doble guionet).
- **4 enllaços trencats arreglats** a les fitxes: `graner`, `la-bascula`, `la-chalmeta`, `bloc-dels-pescadors` (el camp `web:` no portava `https://`) i 2 enllaços d'arquitecte mal escrits a `content/ca/publicacions/gatcpac/_index.md`.
- Resultat: **0 enllaços trencats** i **0 àlies trencats** a tot el web.

---

## 8. Després del tall (comprovació)

- [ ] `curl -I` d'una mostra de 10 rutes velles → tots 301.
- [ ] Search Console: secció «Pàgines» → cap 404 de rutes antigues durant uns dies.
- [ ] Si alguna ruta antiga nova apareix en un 404, s'afegeix a `aliases:` (o a la llista del servidor) i s'executa el control de § 6.
