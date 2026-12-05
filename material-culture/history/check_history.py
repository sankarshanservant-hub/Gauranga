#!/usr/bin/env python3
"""Проверка исторической базы GauraLila (material-culture/history/).

Запуск из корня репозитория: python3 material-culture/history/check_history.py
Проверяет: YAML читается; id событий (hv-…) и лиц (hp-…) уникальны; обязательные поля;
persons — тег из lila-db/PERSONS.md или id из persons.yaml; places — теги PLACES.md;
items — существующие карточки mc-…; lila_events — события lila-db; period — P00–P15/PX;
events в persons.yaml — существующие hv-…; same_as — тег PERSONS.md;
layer (обязательно у событий и лиц): lila | context; lila_links — события lila-db.
"""
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
H = os.path.join(ROOT, 'material-culture', 'history')

KINDS = {'political', 'war', 'religious', 'cultural', 'economic', 'natural', 'foreign', 'building'}
REGIONS = {'bengal', 'orissa', 'north-india', 'south-india', 'sea', 'other'}
EVIDENCE = {'epoch-source', 'later-chronicle', 'scholarship', 'hagiography', 'computed'}
LAYERS = {'lila', 'context'}
PRECISION = {'exact', 'year', 'circa', 'range'}


def tags(path, sigil):
    out = set()
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\|\s*(' + sigil + r'[a-z0-9-]+)\s*\|', line)
        if m:
            out.add(m.group(1))
    return out


def main():
    errs, warns = [], []
    persons_tags = tags(os.path.join(ROOT, 'lila-db', 'PERSONS.md'), '@')
    places_tags = tags(os.path.join(ROOT, 'lila-db', 'PLACES.md'), '#')
    items = set()
    for f in glob.glob(os.path.join(ROOT, 'material-culture', 'items', '*.yaml')):
        for it in yaml.safe_load(open(f, encoding='utf-8')) or []:
            items.add(it.get('id'))
    ev = json.load(open(os.path.join(ROOT, 'lila-db', 'export', 'events.json'), encoding='utf-8'))
    if isinstance(ev, dict):
        ev = ev.get('events', ev)
    lila_ev = {e['id'] for e in ev}
    periods = {'P%02d' % i for i in range(16)} | {'PX'}

    events = yaml.safe_load(open(os.path.join(H, 'events.yaml'), encoding='utf-8')) or []
    persons = yaml.safe_load(open(os.path.join(H, 'persons.yaml'), encoding='utf-8')) or []
    hp_ids = [p.get('id') for p in persons]
    hv_ids = [e.get('id') for e in events]
    for name, ids, pre in (('events', hv_ids, 'hv-'), ('persons', hp_ids, 'hp-')):
        seen = set()
        for i in ids:
            if not i or not str(i).startswith(pre):
                errs.append(f'{name}: плохой id {i!r}')
            if i in seen:
                errs.append(f'{name}: повтор id {i}')
            seen.add(i)
    hp = set(hp_ids)
    hv = set(hv_ids)

    for e in events:
        i = e.get('id')
        for k in ('date', 'title', 'text', 'kind', 'region', 'sources', 'period', 'evidence'):
            if not e.get(k):
                errs.append(f'{i}: нет поля {k}')
        for k in ('title', 'text'):
            v = e.get(k) or {}
            if not (isinstance(v, dict) and v.get('ru') and v.get('en')):
                errs.append(f'{i}: {k} без ru/en')
        d = e.get('date') or {}
        if not isinstance(d.get('year'), int):
            errs.append(f'{i}: date.year не число')
        if d.get('precision') not in PRECISION:
            errs.append(f'{i}: date.precision {d.get("precision")!r}')
        if d.get('precision') == 'range' and not d.get('to'):
            errs.append(f'{i}: range без to')
        if e.get('kind') not in KINDS:
            errs.append(f'{i}: kind {e.get("kind")!r}')
        regs = e.get('region')
        for r in (regs if isinstance(regs, list) else [regs]):
            if r not in REGIONS:
                errs.append(f'{i}: region {r!r}')
        if e.get('layer') not in LAYERS:
            errs.append(f'{i}: layer {e.get("layer")!r} (нужно lila | context)')
        if e.get('layer') == 'lila' and not (e.get('lila_events') or e.get('hagiography')):
            warns.append(f'{i}: слой lila без lila_events и без стихов житий')
        for le in e.get('lila_links') or []:
            if le not in lila_ev:
                errs.append(f'{i}: lila_links: события lila-db {le} нет')
        if e.get('evidence') not in EVIDENCE:
            errs.append(f'{i}: evidence {e.get("evidence")!r}')
        if e.get('period') not in periods:
            errs.append(f'{i}: period {e.get("period")!r}')
        for p in e.get('persons') or []:
            if p.startswith('@'):
                if p not in persons_tags:
                    errs.append(f'{i}: тега {p} нет в PERSONS.md')
            elif p not in hp:
                errs.append(f'{i}: лица {p} нет в persons.yaml')
        for p in e.get('places') or []:
            if p not in places_tags:
                errs.append(f'{i}: места {p} нет в PLACES.md')
        for it in e.get('items') or []:
            if it not in items:
                errs.append(f'{i}: карточки {it} нет')
        for le in e.get('lila_events') or []:
            if le not in lila_ev:
                errs.append(f'{i}: события lila-db {le} нет')
        dis = e.get('disputed')
        if dis and not (isinstance(dis, dict) and dis.get('ru') and dis.get('en')):
            errs.append(f'{i}: disputed без ru/en')

    for p in persons:
        i = p.get('id')
        for k in ('ru', 'en', 'life', 'role', 'summary', 'sources'):
            if not p.get(k):
                errs.append(f'{i}: нет поля {k}')
        for k in ('role', 'summary'):
            v = p.get(k) or {}
            if not (isinstance(v, dict) and v.get('ru') and v.get('en')):
                errs.append(f'{i}: {k} без ru/en')
        if p.get('layer') not in LAYERS:
            errs.append(f'{i}: layer {p.get("layer")!r} (нужно lila | context)')
        if p.get('layer') == 'lila' and not p.get('same_as'):
            errs.append(f'{i}: слой lila без same_as (участник лил должен иметь тег lila-db)')
        for le in p.get('lila_links') or []:
            if le not in lila_ev:
                errs.append(f'{i}: lila_links: события lila-db {le} нет')
        sa = p.get('same_as')
        if sa and sa not in persons_tags:
            errs.append(f'{i}: same_as {sa} нет в PERSONS.md')
        for ev_id in p.get('events') or []:
            if ev_id not in hv:
                errs.append(f'{i}: события {ev_id} нет в events.yaml')
    # лица из persons.yaml, не упомянутые ни в одном событии
    used = {p for e in events for p in (e.get('persons') or [])}
    sa_of = {p.get('id'): p.get('same_as') for p in persons}
    for p in hp:
        if p not in used and sa_of.get(p) not in used:
            warns.append(f'{p}: не упомянут ни в одном событии')

    for w in warns:
        print('предупр.:', w)
    for x in errs:
        print('ОШИБКА:', x)
    print(f'событий: {len(events)}, лиц: {len(persons)}, ошибок: {len(errs)}, предупреждений: {len(warns)}')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
