"""Пересчёт мер и денег эпохи (данные — material-culture/units.yaml, правила — UNITS.md).
  python3 material-culture/tools/units.py 448 kauri                 # во все способы
  python3 material-culture/tools/units.py 448 kauri --cur RUB      # корзина по умолчанию (₹ 2026) → живой курс
  python3 material-culture/tools/units.py 448 kauri --cur EUR --prices chicken=400,coconut=50 --silver 95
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
        print(f"По серебру: {g:.3f} г серебра ≈ {g * float(opt['--silver']):.2f} (в валюте цены серебра; занижено)")
    pr = {x['id']: x.get('modern_inr') for x in anc}
    if '--prices' in opt: pr.update({k: float(p) for k, p in (q.split('=') for q in opt['--prices'].split(','))})
    rates = [pr[x['id']] / x['kauri'] for x in anc if x.get('rate', True) and pr.get(x['id'])]
    cur, fx = opt.get('--cur', 'INR'), 1.0
    if cur != 'INR':
        import json, urllib.request
        fx = json.load(urllib.request.urlopen(U['money']['fx']['provider'], timeout=10))['rates'][cur]
    m = statistics.median(rates) * fx
    print(f"По корзине: 1 каури ≈ {m:.3f} {cur}; {q:g} {u['ru']} ≈ {v * m:,.0f} {cur} "
          f"(разброс {v * min(rates) * fx:,.0f}–{v * max(rates) * fx:,.0f})")


main(sys.argv[1:])
