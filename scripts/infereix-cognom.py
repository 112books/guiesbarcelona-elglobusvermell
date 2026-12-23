#!/usr/bin/env python3
"""Proposa el camp `cognom` per a les fitxes d'arquitecte que no en tenen.

La llista pública ordena els arquitectes pel `cognom` (i, si és buit, pel títol
sencer, que comença pel nom de pila). Aquest script mira les fitxes on `cognom`
és buit o no hi és, n'aprèn els noms de pila de les que ja el tenen, i proposa
què hi hauria d'anar.

Els estudis (`tipus: estudi`) no es toquen: es busquen pel nom de l'estudi.

No escriu res si no se li passa `--apply`. Per defecte treu la proposta en
Markdown perquè la revisi una persona.

Ús
  python3 scripts/infereix-cognom.py                       # proposta, sense tocar res
  python3 scripts/infereix-cognom.py --informe .ai/proposta-cognoms.md
  python3 scripts/infereix-cognom.py --apply               # aplica els casos «segur»
"""
import argparse
import datetime
import glob
import os
import re
import unicodedata
from collections import Counter

import yaml

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ_DIR = os.path.join(ARREL, 'content', 'ca', 'arquitectes')

# Partícules que NO són nom de pila: es queden amb el cognom.
PARTICULES = {'de', 'del', 'd', 'la', 'les', 'el', 'els', 'van', 'von', 'der',
              'den', 'di', 'da', 'du', 'i', 'y', 'san', 'santa', 'mc', 'mac'}


def norm(s):
    s = unicodedata.normalize('NFD', str(s)).lower()
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', s).strip()


def frontmatter(path):
    txt = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', txt, re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def carrega():
    fitxes = {}
    for d in sorted(glob.glob(os.path.join(ARQ_DIR, '*', '_index.md'))):
        fitxes[os.path.basename(os.path.dirname(d))] = {
            'path': d, 'fm': frontmatter(d), 'title': '', 'cognom': ''}
        fm = fitxes[os.path.basename(os.path.dirname(d))]['fm']
        fitxes[os.path.basename(os.path.dirname(d))]['title'] = str(fm.get('title') or '').strip()
        fitxes[os.path.basename(os.path.dirname(d))]['cognom'] = str(fm.get('cognom') or '').strip()
    return fitxes


def noms_de_pila(fitxes):
    """Vocabulari de noms de pila après de les fitxes que ja tenen cognom."""
    comptador = Counter()
    for s, f in fitxes.items():
        t, c = f['title'], f['cognom']
        if not t or not c:
            continue
        mots_t, mots_c = t.split(), c.split()
        if len(mots_c) >= len(mots_t):
            continue
        if [norm(x) for x in mots_t[-len(mots_c):]] != [norm(x) for x in mots_c]:
            continue  # el cognom no és el final del títol: no ens en refiem
        for p in mots_t[:len(mots_t) - len(mots_c)]:
            if norm(p) not in PARTICULES:
                comptador[norm(p)] += 1
    return {k for k, v in comptador.items() if v >= 1}


def proposa(titol, vocab):
    mots = titol.split()
    if not mots:
        return '', 'revisar'
    i = 0
    while i < len(mots) - 1 and norm(mots[i]) in vocab and norm(mots[i]) not in PARTICULES:
        i += 1
    if i == 0:
        # El primer mot no és cap nom de pila conegut: cal mirar-ho a mà.
        # Excepció: si el títol porta la particula catalana « i », el cognom
        # comença a la paraula anterior a la « i ».
        if ' i ' in titol:
            pos = [k for k, m in enumerate(mots) if norm(m) == 'i']
            if pos:
                return ' '.join(mots[max(0, pos[0] - 1):]), 'revisar'
        return ' '.join(mots), 'revisar'
    return ' '.join(mots[i:]), 'segur'


def afegeix_o_actualitza_cognom(path, cognom):
    txt = open(path, encoding='utf-8').read()
    nou = txt
    if re.search(r'^cognom:.*$', txt, re.M):
        nou = re.sub(r'^cognom:.*$', 'cognom: %s' % cognom, txt, count=1, flags=re.M)
    elif re.search(r'^title:.*$', txt, re.M):
        nou = re.sub(r'^(title:.*)$', r'\1\ncognom: %s' % cognom, txt, count=1, flags=re.M)
    else:
        return False
    if nou != txt:
        open(path, 'w', encoding='utf-8').write(nou)
        return True
    return False


def main():
    ap = argparse.ArgumentParser(description='Proposa el camp cognom de les fitxes d\'arquitecte')
    ap.add_argument('--informe', default=None, help='escriu la proposta en Markdown en aquest camí')
    ap.add_argument('--apply', action='store_true', help='aplica els casos marcats com a «segur»')
    args = ap.parse_args()

    fitxes = carrega()
    vocab = noms_de_pila(fitxes)

    candidats, estudios = [], []
    for s, f in sorted(fitxes.items()):
        if f['cognom']:
            continue
        fm = f['fm']
        if str(fm.get('tipus') or '') == 'estudi':
            estudios.append((s, f['title']))
            continue
        cognom, estat = proposa(f['title'], vocab)
        candidats.append((s, f['title'], cognom, estat))

    segurs = [c for c in candidats if c[3] == 'segur']
    revisar = [c for c in candidats if c[3] != 'segur']

    avui = datetime.date.today().isoformat()
    out = []
    A = out.append
    A("# Proposta de camp `cognom` per a les fitxes d'arquitecte")
    A('')
    A('- Data: %s' % avui)
    A('- Generat amb: `python3 scripts/infereix-cognom.py`')
    A('- Fitxes d\'arquitecte: %d · amb `cognom`: %d · sense `cognom`: %d'
      % (len(fitxes), sum(1 for f in fitxes.values() if f['cognom']), len(candidats) + len(estudios)))
    A('- De les que no en tenen: %d són persones i %d són estudis (els estudis no en necessiten)'
      % (len(candidats), len(estudios)))
    A('- Proposta automàtica: %d casos clars i %d per mirar a mà' % (len(segurs), len(revisar)))
    A('')
    A('## Com funciona')
    A('')
    A('Els noms de pila s\'aprenen de les fitxes que ja tenen `cognom` (es treu el prefix del')
    A('títol que no és al cognom). Amb aquest vocabulari es proposa el cognom de les altres.')
    A('Els estudis (`tipus: estudi`) queden fora: es busquen pel nom de l\'estudi.')
    A('')
    A('## Casos clars (%d)' % len(segurs))
    A('')
    if segurs:
        A('| Fitxa | Títol | Cognom proposat |')
        A('|---|---|---|')
        for s, t, c, _ in segurs:
            A('| %s | %s | %s |' % (s, t, c))
    else:
        A('Cap cas.')
    A('')
    A('## Casos per mirar a mà (%d)' % len(revisar))
    A('')
    if revisar:
        A('| Fitxa | Títol | Cognom proposat | Dubte |')
        A('|---|---|---|---|')
        for s, t, c, _ in revisar:
            A('| %s | %s | %s | el primer mot del títol no és cap nom de pila conegut |' % (s, t, c))
    else:
        A('Cap cas.')
    A('')
    A('## Estudis sense `cognom` (no cal tocar-los) (%d)' % len(estudios))
    A('')
    if estudios:
        A('| Fitxa | Títol |')
        A('|---|---|')
        for s, t in estudios:
            A('| %s | %s |' % (s, t))
    else:
        A('Cap cas.')
    A('')
    informe = '\n'.join(out)

    if args.informe:
        open(args.informe, 'w', encoding='utf-8').write(informe)
        print('→ Proposta escrita a', os.path.relpath(args.informe, ARREL))
    else:
        print(informe)

    if args.apply:
        fets = 0
        for s, t, c, _ in segurs:
            if afegeix_o_actualitza_cognom(fitxes[s]['path'], c):
                fets += 1
                print('  cognom: %s → %s' % (s, c))
        print('→ Aplicats %d casos (només els «segur»). Els de revisar no s\'han tocat.' % fets)


if __name__ == '__main__':
    main()
