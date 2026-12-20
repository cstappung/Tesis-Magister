#!/usr/bin/env python3
"""Junta varios capitulos generados con generar.py (cada uno con --prefijo C<n>) en un solo lector.

Uso: python3 combinar.py --out SALIDA DIR_CAP1:colapsado DIR_CAP2:colapsado DIR_CAP3
Cada DIR es la salida de generar.py. ':colapsado' deja ese capitulo plegado en el indice.
Despues se copian index.html, lector.js, lector.css y vendor/ a SALIDA, como siempre.
"""
import argparse, json, os, shutil


def leer(d):
    s = open(os.path.join(d, 'datos.js'), encoding='utf8').read()
    return json.loads(s[s.index('{'):s.rstrip().rindex(';')])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('caps', nargs='+')
    a = ap.parse_args()
    os.makedirs(os.path.join(a.out, 'img'), exist_ok=True)
    total = {'capitulos': [], 'bloques': [], 'voces': [], 'macros': {}, 'version': ''}
    voces = {}
    for spec in a.caps:
        d, _, op = spec.partition(':')
        x = leer(d)
        ids = [b['id'] for b in x['bloques']]
        assert len(set(ids) & {b['id'] for b in total['bloques']}) == 0, 'ids repetidos: use --prefijo'
        total['capitulos'].append({'num': x['capitulo'], 'titulo': x['titulo'], 'colapsado': op == 'colapsado'})
        total['bloques'] += x['bloques']
        total['macros'].update(x.get('macros', {}))
        total['version'] = max(total['version'], x.get('version', ''))
        for v in x['voces']:
            w = voces.setdefault(v['id'], {'id': v['id'], 'tiempos': {}, 'duracion': {}})
            w['tiempos'].update(v['tiempos']); w['duracion'].update(v['duracion'])
            src = os.path.join(d, 'audio', v['id'])
            dst = os.path.join(a.out, 'audio', v['id'])
            os.makedirs(dst, exist_ok=True)
            for f in os.listdir(src):
                shutil.copy(os.path.join(src, f), dst)
        for f in os.listdir(os.path.join(d, 'img')):
            shutil.copy(os.path.join(d, 'img', f), os.path.join(a.out, 'img'))
    # solo las voces presentes en todos los capitulos
    ids = {b['id'] for b in total['bloques']}
    total['voces'] = [v for v in voces.values() if ids <= set(v['tiempos'])]
    with open(os.path.join(a.out, 'datos.js'), 'w', encoding='utf8') as f:
        f.write('window.LECTOR = ' + json.dumps(total, ensure_ascii=False, indent=1) + ';\n')
    print('capitulos:', [c['num'] for c in total['capitulos']], 'bloques:', len(total['bloques']),
          'voces:', [v['id'] for v in total['voces']])


if __name__ == '__main__':
    main()
