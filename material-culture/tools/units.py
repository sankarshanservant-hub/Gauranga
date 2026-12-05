"""Пересчёт мер и денег эпохи (данные — material-culture/units.yaml, правила — UNITS.md).
  python3 material-culture/tools/units.py 448 kauri                 # во все способы
  python3 material-culture/tools/units.py 448 kauri --prices chicken=350,coconut=60,best-coconut=150,prasad-meal=600,alms=60 --cur RUB --silver 95
  python3 material-culture/tools/units.py 3 krosha                  # → км (диапазон)
"""
import os, statistics, sys
import yaml
U = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), '..', 'units.yaml'), encoding='utf-8'))


def find(uid):
    for kind, d in U.items():
        for u in d['units']:
            if u['id'] == uid: return kind, d['base'], u
    raise SystemExit(f'нет единицы {uid}')


def main(a):
    q, uid = float(a[0]), a[1]
    opt = {a[i]: a[i + 1] for i in range(2, len(a) - 1, 2)}
    kind, base, u = find(uid)
    v = q * u['base']; lo, hi = [q * x for x in u.get('range', [u['base'], u['base']])]
    print(f"{q:g} {u['ru']} = {v:g} {base}" + (f" (диапазон {lo:g}–{hi:g})" if lo != hi else ''))
    if kind != 'money': return
    anc = U['money']['anchors']
    print('В вещах эпохи:', '; '.join(f"{v / x['kauri']:.1f} × {x['ru']}" for x in anc))
    if '--silver' in opt:
        t = next(x for x in U['money']['units'] if x['id'] == 'tanka')
        g = v * t['silver_g'] / t['base']
        print(f"По серебру: {g:.3f} г серебра ≈ {g * float(opt['--silver']):.2f} {opt.get('--cur', '')} (занижено)")
    if '--prices' in opt:
        pr = dict(p.split('=') for p in opt['--prices'].split(','))
        rates = [float(pr[x['id']]) / x['kauri'] for x in anc if x['id'] in pr]
        print(f"По корзине: ≈ {v * statistics.median(rates):.2f} {opt.get('--cur', '')} "
              f"(разброс {v * min(rates):.2f}–{v * max(rates):.2f})")


main(sys.argv[1:])
