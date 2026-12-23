#!/usr/bin/env python3
"""Audita les fitxes d'una publicació (per defecte, Mercats) i els seus arquitectes.

Què mira
  A. Fitxes d'edifici
     1. Any que surt alhora a la fitxa i a la primera intervenció (dada; el web
        ja no el duplica des del fix 97d9f99b, però la dada continua igual).
     2. Arquitecte repetit dins la mateixa fitxa.
     3. Referència a un arquitecte que no té fitxa (enllaç trencat al web).
     4. Nom referenciat que no és el títol de la fitxa (difícil de detectar a ull).
     5. Camps buits o absents (any, adreça, descripció, foto, coordenades, intervencions).
  B. Arquitectes de la publicació
     6. Referències resoltes (quantes fitxes úniques).
     7. Fitxa sense `cognom` amb valor (la llista pública els ordena pel nom sencer).
     8. Fitxa amb 0 elements associats («arquitecte fantasma»).
     9. Fitxes duplicades (mateix enllaç de COAC).
  C. Arquitectes fantasma de tot el web (0 elements), per publicació on apareixen
     als textos si es pot inferir.

No modifica res: només llegeix i escriu l'informe en Markdown.

Ús
  python3 scripts/audita-mercats.py
  python3 scripts/audita-mercats.py --publicacio mercats --informe .ai/informe-mercats.md
"""
import argparse
import datetime
import difflib
import glob
import os
import re
import unicodedata
from collections import defaultdict

import yaml

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTINGUT = os.path.join(ARREL, 'content', 'ca')


def frontmatter(path):
    txt = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', txt, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        print('  ! YAML invalid a', path, e)
        return {}


def slugify(s):
    """Imita el urlize de Hugo per als noms d'arquitecte."""
    s = unicodedata.normalize('NFD', str(s)).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('&', '-')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def norm(s):
    s = unicodedata.normalize('NFD', str(s)).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', s).strip()


def carrega():
    arqs = {}
    for d in sorted(glob.glob(os.path.join(CONTINGUT, 'arquitectes', '*', '_index.md'))):
        slug = os.path.basename(os.path.dirname(d))
        arqs[slug] = frontmatter(d)
    els = {}
    for f in sorted(glob.glob(os.path.join(CONTINGUT, 'elements', '*.md'))):
        els[os.path.basename(f)[:-3]] = frontmatter(f)
    return arqs, els


def referencia_element(v):
    """Retorna la llista de noms d'arquitecte referenciats a la fitxa."""
    noms = []
    for a in (v.get('arquitectes') or []):
        noms.append(str(a))
    for iv in (v.get('intervencions') or []):
        for a in (iv.get('autors') or []):
            noms.append(str(a))
    return noms


def loose(s):
    """Nom reduït a lletres i xifres: `Josep M. Pericas` i `Josep M. Pericas` casen
    encara que canviïn els punts, els guions o els espais."""
    return re.sub(r'[^a-z0-9]', '', norm(s))


def resol_fitxa(nom, arqs, per_title, per_slug_norm, per_loose):
    """Troba la fitxa d'un nom: slug exacte, títol, o coincidència laxa."""
    s = slugify(nom)
    if s in arqs:
        return s, 'slug'
    n = norm(nom)
    if n in per_title:
        return per_title[n], 'titol'
    if n in per_slug_norm:
        return per_slug_norm[n], 'slug-normalitzat'
    l = loose(nom)
    if l in per_loose:
        return per_loose[l], 'laxa'
    return None, None


def main():
    ap = argparse.ArgumentParser(description='Audita les fitxes de Mercats i els seus arquitectes')
    ap.add_argument('--publicacio', default='mercats', help='slug de la publicació (per defecte: mercats)')
    ap.add_argument('--informe', default=None, help='camí de l\'informe Markdown')
    ap.add_argument('--llista-orfenes', default=None,
                    help='escriu també la llista de noms orfes en un altre Markdown')
    args = ap.parse_args()

    arqs, els = carrega()
    per_title = {norm(m.get('title') or ''): s for s, m in arqs.items() if m.get('title')}
    per_slug_norm = {norm(s): s for s in arqs}
    per_loose = {}
    for s, m in arqs.items():
        per_loose.setdefault(loose(m.get('title') or ''), s)
        per_loose.setdefault(loose(s), s)

    pub = args.publicacio
    propis = {k: v for k, v in els.items() if pub in (v.get('publicacions') or [])}

    # ---- A. fitxes d'edifici ------------------------------------------------
    any_rep, arq_rep, sense_fitxa, nom_diferent, buits = [], [], [], [], []
    for k, v in sorted(propis.items()):
        noms = referencia_element(v)
        # El mateix nom sol sortir a `arquitectes:` i a `intervencions[].autors`: això és
        # normal. Només és anomalia repetir-lo dins d'una mateixa llista.
        duplicats = []
        llista = [str(a) for a in (v.get('arquitectes') or [])]
        if len(llista) != len(set(llista)):
            duplicats += sorted({n for n in llista if llista.count(n) > 1})
        for i, iv in enumerate(v.get('intervencions') or []):
            aut = [str(a) for a in (iv.get('autors') or [])]
            if len(aut) != len(set(aut)):
                duplicats += ['intervenció %d: %s' % (i + 1, n) for n in sorted({a for a in aut if aut.count(a) > 1})]
        if duplicats:
            arq_rep.append((k, duplicats))
        any_fitxa = str(v.get('any') or '')
        if any_fitxa and any(str(iv.get('any') or '') == any_fitxa for iv in (v.get('intervencions') or [])):
            any_rep.append(k)
        for n in sorted(set(noms)):
            s, com = resol_fitxa(n, arqs, per_title, per_slug_norm, per_loose)
            if s is None:
                sense_fitxa.append((k, n))
                continue
            t = str(arqs[s].get('title') or '').strip()
            if norm(t) != norm(n):
                nom_diferent.append((k, n, s, t))
        faltes = [c for c in ('any', 'adreca', 'descripcio', 'foto', 'lat', 'long', 'intervencions')
                  if not v.get(c)]
        if faltes:
            buits.append((k, faltes))

    # ---- B. arquitectes de la publicació -----------------------------------
    noms_pub = sorted({n for v in propis.values() for n in referencia_element(v)})
    resolts, no_resolts = {}, []
    for n in noms_pub:
        s, com = resol_fitxa(n, arqs, per_title, per_slug_norm, per_loose)
        if s:
            resolts[n] = (s, com)
        else:
            no_resolts.append(n)

    # elements de tot el web per arquitecte (per detectar fantasmes)
    elements_per_fitxa = defaultdict(set)
    for k, v in els.items():
        for n in referencia_element(v):
            s, _ = resol_fitxa(n, arqs, per_title, per_slug_norm, per_loose)
            if s:
                elements_per_fitxa[s].add(k)

    sense_cognom = []
    for n in noms_pub:
        if n not in resolts:
            continue
        s, _ = resolts[n]
        if not str(arqs[s].get('cognom') or '').strip():
            sense_cognom.append((n, s, arqs[s].get('tipus') or ''))
    sense_cognom.sort(key=lambda x: x[0].lower())

    fantasmes_pub = [s for s, _ in resolts.values() if not elements_per_fitxa.get(s)]

    # fitxes duplicades (mateix enllaç de COAC)
    per_coac = defaultdict(list)
    for s, m in arqs.items():
        c = str(m.get('link_coac') or '').strip()
        if c:
            per_coac[c].append(s)
    duplicades = {c: v for c, v in per_coac.items() if len(v) > 1}

    # ---- C. fantasmes i referències orfes (tot el web) ---------------------
    tots_fantasmes = sorted(s for s in arqs if not elements_per_fitxa.get(s))

    # Referències orfes: noms que surten a `arquitectes:` o `intervencions[].autors`
    # però que no casen amb cap fitxa. Al web són enllaços que no porten enlloc.
    orfenes = defaultdict(list)
    for k, v in els.items():
        for n in sorted(set(referencia_element(v))):
            if resol_fitxa(n, arqs, per_title, per_slug_norm, per_loose)[0] is None:
                orfenes[n].append(k)

    def mots_de(nom):
        return {p for p in re.split(r'[^a-z0-9]+', norm(nom)) if len(p) > 2}

    freq_mots_arq = defaultdict(int)
    for m in arqs.values():
        for mot in mots_de(m.get('title') or ''):
            freq_mots_arq[mot] += 1

    noms_fitxes = {norm(m.get('title') or ''): s for s, m in arqs.items() if m.get('title')}

    def propers_a(titol, quants=2, llindar=0.5):
        """Noms orfes que comparteixen mots amb el títol d'una fitxa.

        Es compara per conjunt de mots (no per la cadena) perquè el que busquem
        és el mateix nom escrit a mitges: `Jaume Bernadas` ↔ `Jaume Bernadas Mir`."""
        mots = mots_de(titol)
        if not mots:
            return []
        puntuats = []
        for nom in orfenes:
            altres = mots_de(nom)
            comuns = mots & altres
            if not comuns:
                continue
            # Un dels mots compartits ha de ser poc freqüent (un cognom, no pas
            # el nom de pila): si no, «Josep Maria Gil i Guitart» casaria amb
            # qualsevol altre Josep Maria.
            if not any(freq_mots_arq.get(m, 0) <= 3 for m in comuns):
                continue
            dice = 2.0 * len(comuns) / (len(mots) + len(altres))
            if dice >= llindar:
                puntuats.append((dice, nom))
        puntuats.sort(key=lambda x: (-x[0], norm(x[1])))
        return [n for _, n in puntuats[:quants]]

    mots_fitxes = {norm(m.get('title') or ''): {p for p in re.split(r'[^a-z0-9]+', norm(m.get('title') or '')) if len(p) > 2}
                   for m in arqs.values() if m.get('title')}

    def fitxa_semblant(nom, llindar=0.5):
        """Fitxa el títol de la qual comparteix més mots amb un nom orfe.

        Es mira el conjunt de mots (no la cadena sencera) perquè els noms sovint
        són el mateix amb un cognom a mitges: `Antoni Falguera` → `Antoni Falguera i Sivilla`."""
        mots = {p for p in re.split(r'[^a-z0-9]+', norm(nom)) if len(p) > 2}
        if not mots:
            return None
        millor, punts = None, 0.0
        for titol, altres in mots_fitxes.items():
            comuns = len(mots & altres)
            if not comuns:
                continue
            dice = 2.0 * comuns / (len(mots) + len(altres))
            if dice > punts:
                millor, punts = titol, dice
        if millor is None or punts < llindar:
            return None
        return noms_fitxes.get(millor)

    # Pista de plànol per als fantasmes: noms orfes que s'hi assemblen.
    def pista_fantasma(slug):
        titol = str(arqs[slug].get('title') or '')
        return [(n, orfenes[n][:3], len(orfenes[n])) for n in propers_a(titol)]

    # ---- informe -----------------------------------------------------------
    avui = datetime.date.today().isoformat()
    out = []
    A = out.append
    A('# Informe d\'anomalies — fitxes de %s i els seus arquitectes' % pub.capitalize())
    A('')
    A('- Data: %s' % avui)
    A('- Publicació: `%s` (%d fitxes d\'edifici)' % (pub, len(propis)))
    A('- Arquitectes únics referenciats: %d' % len(noms_pub))
    A('- Generat amb: `python3 scripts/audita-mercats.py`')
    A('')
    A('## Resum')
    A('')
    A('| Comprovació | Casos |')
    A('|---|---|')
    A('| Fitxes amb l\'any repetit (fitxa + intervenció) | %d |' % len(any_rep))
    A('| Fitxes amb un arquitecte repetit | %d |' % len(arq_rep))
    A('| Referències a arquitecte sense fitxa (enllaç trencat) | %d |' % len(sense_fitxa))
    A('| Noms referenciats que no són el títol de la fitxa | %d |' % len(nom_diferent))
    A('| Fitxes amb camps buits | %d |' % len(buits))
    A('| Arquitectes dels %s sense `cognom` | %d |' % (pub, len(sense_cognom)))
    A('| Arquitectes dels %s amb 0 elements | %d |' % (pub, len(fantasmes_pub)))
    A('| Arquitectes fantasma a tot el web | %d |' % len(tots_fantasmes))
    A('| Referències orfes a tot el web (noms sense fitxa) | %d |' % len(orfenes))
    A('| Fitxes d\'edifici amb alguna referència orfa | %d |'
      % len({k for v in orfenes.values() for k in v}))
    A('| Fitxes d\'arquitecte amb el mateix enllaç de COAC | %d |' % len(duplicades))
    A('')

    A('## 1. Any repetit (fitxa + primera intervenció)')
    A('')
    A('El web ja no el mostra dues vegades des del fix del 23/12 (commits `564a9db8` i `97d9f99b`).')
    A('La dada no cal tocar-la: la fitxa té l\'any de l\'edifici i la intervenció té el seu any.')
    A('')
    for k in any_rep:
        A('- %s' % k)
    if not any_rep:
        A('Cap cas.')
    A('')

    A('## 2. Arquitecte repetit dins la mateixa fitxa')
    A('')
    if arq_rep:
        for k, d in arq_rep:
            A('- %s: %s' % (k, ', '.join(d)))
    else:
        A('Cap cas.')
    A('')

    A('## 3. Referències a arquitecte sense fitxa (enllaç trencat)')
    A('')
    A('El web enllaça `arquitectes/<slug>/`; si el nom no coincideix amb cap fitxa, l\'enllaç no porta enlloc.')
    A('')
    if sense_fitxa:
        A('| Fitxa d\'edifici | Nom a la fitxa | Fitxa que li correspondria (aproximada) |')
        A('|---|---|---|')
        for k, n in sense_fitxa:
            s = fitxa_semblant(n)
            sugs = '%s (`%s`)' % (arqs[s].get('title'), s) if s else '—'
            A('| %s | "%s" | %s |' % (k, n, sugs))
    else:
        A('Cap cas.')
    A('')

    A('## 4. Noms referenciats que no són el títol de la fitxa')
    A('')
    if nom_diferent:
        A('| Fitxa d\'edifici | Nom a la fitxa | Fitxa d\'arquitecte | Títol canònic |')
        A('|---|---|---|---|')
        for k, n, s, t in nom_diferent:
            A('| %s | %s | %s | %s |' % (k, n, s, t))
    else:
        A('Cap cas.')
    A('')

    A('## 5. Fitxes amb camps buits')
    A('')
    if buits:
        for k, faltes in buits:
            A('- **%s**: %s' % (k, ', '.join(faltes)))
    else:
        A('Cap cas.')
    A('')

    A('## 6. Arquitectes dels %s sense camp `cognom`' % pub)
    A('')
    A('La llista pública ordena pel `cognom`; si és buit, ordena pel títol sencer, que comença pel nom.')
    A('Els estudis no en necessiten (es busquen pel nom de l\'estudi).')
    A('')
    if sense_cognom:
        A('| Arquitecte | Fitxa | Tipus | Cal cognom? |')
        A('|---|---|---|---|')
        for n, s, tipus in sense_cognom:
            cal = 'no (estudi)' if tipus == 'estudi' else 'sí'
            A('| %s | %s | %s | %s |' % (n, s, tipus or '—', cal))
    else:
        A('Cap cas.')
    A('')

    A('## 7. Arquitectes dels %s amb 0 elements' % pub)
    A('')
    if fantasmes_pub:
        for s in sorted(fantasmes_pub):
            A('- %s (`%s`)' % (arqs[s].get('title'), s))
    else:
        A('Cap cas.')
    A('')

    A('## 8. Arquitectes fantasma (0 elements)')
    A('')
    A('Una fitxa amb 0 elements vol dir que cap fitxa d\'edifici la té a `arquitectes:` ni a')
    A('`intervencions[].autors`. La tercera columna mira si hi ha cap referència orfa (un nom')
    A('que surt a les fitxes però que no casa amb cap fitxa) que s\'hi assembli: si n\'hi ha,')
    A('el més probable és que les dues coses es resolguin canviant el nom a les fitxes.')
    A('')
    if tots_fantasmes:
        A('| Arquitecte | Fitxa | Tipus | Referència orfa que s\'hi assembla |')
        A('|---|---|---|---|')
        for s in tots_fantasmes:
            m = arqs[s]
            pistes = pista_fantasma(s)
            if pistes:
                txt = '; '.join('"%s" → %s%s' % (n, ', '.join(els_k[:3]),
                                                    (' (+%d)' % (total - 3)) if total > 3 else '')
                                 for n, els_k, total in pistes)
            else:
                txt = '—'
            A('| %s | %s | %s | %s |' % (m.get('title'), s, m.get('tipus') or '—', txt))
    else:
        A('Cap cas.')
    A('')

    A('## 9. Referències orfes a tot el web (noms sense fitxa)')
    A('')
    A('%d noms diferents, que surten a %d fitxes d\'edifici. Cada un és un enllaç que al web'
      % (len(orfenes), len({k for v in orfenes.values() for k in v})))
    A('no porta enlloc (o que crea una pàgina d\'arquitecte buida).')
    A('')
    if orfenes:
        A('| Nom a la fitxa | Fitxes d\'edifici | Fitxa més semblant |')
        A('|---|---|---|')
        for n in sorted(orfenes, key=lambda x: norm(x)):
            els_k = orfenes[n]
            slug = fitxa_semblant(n)
            sug = '%s (`%s`)' % (arqs[slug].get('title'), slug) if slug else '—'
            A('| %s | %d%s | %s |' % (n, len(els_k),
                                      ' (' + ', '.join(els_k[:2]) + (', …' if len(els_k) > 2 else '') + ')',
                                      sug))
    else:
        A('Cap cas.')
    A('')

    A('## 10. Fitxes d\'arquitecte amb el mateix enllaç de COAC')
    A('')
    if duplicades:
        for c, v in duplicades.items():
            A('- %s → %s' % (c, ', '.join('%s (%s)' % (arqs[s].get('title'), s) for s in v)))
    else:
        A('Cap cas.')
    A('')

    informe = '\n'.join(out)
    desti = args.informe or os.path.join(ARREL, '.ai', 'informe-mercats-%s.md' % avui)
    open(desti, 'w', encoding='utf-8').write(informe)
    print(informe)
    print('\n→ Escrit a', os.path.relpath(desti, ARREL))

    # ---- llista de noms orfes per revisar-la d'una tirada --------------------
    if args.llista_orfenes:
        L = []
        B = L.append
        B('# Noms d\'arquitecte que no casen amb cap fitxa')
        B('')
        B('Llista generada amb `python3 scripts/audita-mercats.py --llista-orfenes %s`.'
          % os.path.relpath(args.llista_orfenes, ARREL))
        B('')
        B('- Data: %s' % avui)
        B('- %d noms diferents, escrits a %d fitxes d\'edifici'
          % (len(orfenes), len({k for v in orfenes.values() for k in v})))
        B('- Cada fila és un enllaç del web que no porta enlloc. A l\'última columna hi ha la')
        B('  fitxa d\'arquitecte que li correspondria, quan el nom s\'hi assembla prou.')
        B('')
        B('| Nom escrit a la fitxa | On surt | Fitxa que li correspondria |')
        B('|---|---|---|')
        amb = 0
        for n in sorted(orfenes, key=lambda x: norm(x)):
            els_k = orfenes[n]
            enllacos = ', '.join('[/elements/%s/](/elements/%s/)' % (k, k) for k in els_k)
            slug = fitxa_semblant(n)
            if slug:
                amb += 1
                sug = '[/arquitectes/%s/](/arquitectes/%s/) — %s' % (slug, slug, arqs[slug].get('title'))
            else:
                sug = '—'
            B('| %s | %s | %s |' % (n, enllacos, sug))
        B('')
        B('**%d dels %d noms tenen una fitxa que els correspon; els altres %d caldria decidir si'
          % (amb, len(orfenes), len(orfenes) - amb))
        B('són un arquitecte sense fitxa o una errada d\'escriptura.**')
        B('')
        open(args.llista_orfenes, 'w', encoding='utf-8').write('\n'.join(L))
        print('→ Llista de noms orfes a', os.path.relpath(args.llista_orfenes, ARREL))


if __name__ == '__main__':
    main()
