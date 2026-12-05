#!/usr/bin/env python3
"""Ключевые праздники по годам 1486–1534 (юлианские даты) — для «проживания» лил (GauraLila, история).

  pip install ephem
  python3 material-culture/history/tools/festivals.py
      → material-culture/history/data/calendar.json и таблица в material-culture/history/calendar.md
        (между метками <!-- TABLES --> … <!-- /TABLES -->)

Правило: месяцы — аманта (astro.py); праздник приходится на гражданский день (от полуночи по местному среднему
времени), на восходе которого стоит нужная титхи («удая-титхи»); если титхи не застаёт ни одного восхода
(кшая-титхи) — день, в который она начинается (помечено «к»). В адхика-месяц праздников нет — берётся нижа-месяц.
Это упрощение: панджики эпохи (Сурья-сиддханта, свои правила виддхи для экадаши и Джанмаштами) могли давать дату
на день раньше или позже. Экадаши — по удая-титхи, без правил вайшнавской виддхи (арунодая): тоже ±1 день.
"""
import json
import math
import os
import re

import astro as A

HERE = os.path.dirname(os.path.abspath(__file__))
HIST = os.path.dirname(HERE)
Y0, Y1 = 1486, 1534
# (id, ru, en, месяц-аманта, титхи 1–30, место)
FEASTS = [
    ('rama-navami', 'Рама-навами', 'Rama-navami', 'chaitra', 9, 'navadvipa'),
    ('chandana-yatra', 'Акшая-тритья, начало Чандана-ятры', 'Akshaya-tritiya, Chandana-yatra begins', 'vaishakha', 3, 'puri'),
    ('nrisimha-chaturdashi', 'Нрисимха-чатурдаши', 'Nrisimha-chaturdashi', 'vaishakha', 14, 'navadvipa'),
    ('snana-yatra', 'Снана-ятра', 'Snana-yatra', 'jyeshtha', 15, 'puri'),
    ('ratha-yatra', 'Ратха-ятра', 'Ratha-yatra', 'ashadha', 2, 'puri'),
    ('hera-panchami', 'Хера-панчами', 'Hera-panchami', 'ashadha', 5, 'puri'),
    ('bahuda-yatra', 'Возвращение колесниц (Бахуда)', 'Return Ratha (Bahuda)', 'ashadha', 10, 'puri'),
    ('shayana-ekadashi', 'Шаяна-экадаши (начало чатурмасьи)', 'Shayana-ekadashi (Chaturmasya begins)', 'ashadha', 11, 'puri'),
    ('janmashtami', 'Джанмаштами (кришна-аштами бхадры по пурниманте)', 'Janmashtami', 'shravana', 23, 'navadvipa'),
    ('radhashtami', 'Радхаштами', 'Radhashtami', 'bhadra', 8, 'navadvipa'),
    ('utthana-ekadashi', 'Уттхана-экадаши (конец чатурмасьи)', 'Utthana-ekadashi (Chaturmasya ends)', 'kartika', 11, 'puri'),
    ('rasa-purnima', 'Раса-пурнима (Картика-пурнима)', 'Rasa-purnima (Kartika-purnima)', 'kartika', 15, 'navadvipa'),
    ('gaura-purnima', 'Гаура-пурнима, Дола-ятра (пхалгуна-пурнима)', 'Gaura-purnima, Dola-yatra (Phalguna-purnima)', 'phalguna', 15, 'navadvipa'),
]


def months(jd_from, jd_to):
    """Все лунные месяцы (аманта) между датами."""
    out = []
    nm = A.prev_new_moon(jd_from)
    while nm < jd_to:
        lm = A.lunar_month(nm + 1)
        out.append(lm)
        nm = lm['end']
    return out


def main():
    mons = months(A.jd_from_julian(Y0 - 1, 12, 1), A.jd_from_julian(Y1 + 1, 2, 1))
    rows = []
    for m in mons:
        if m['adhika']:
            continue
        for fid, ru, en, mon, t, place in FEASTS:
            if m['month'] != mon:
                continue
            t0, t1 = A.tithi_interval(m['start'], t)
            day, note = A.udaya_day(place, t0, t1)
            y, mo, d, _ = A.ymd_from_jd(day, False)
            if not Y0 <= y <= Y1:
                continue
            g = A.ymd_from_jd(day, True)
            rows.append({'id': f'{fid}-{y}', 'feast': fid, 'ru': ru, 'en': en, 'year': y,
                         'date_julian': f'{y:04d}-{mo:02d}-{d:02d}',
                         'date_gregorian': f'{g[0]:04d}-{g[1]:02d}-{g[2]:02d}',
                         'weekday_ru': A.WEEKDAY_RU[A.weekday(day)], 'weekday_en': A.WEEKDAY_EN[A.weekday(day)],
                         'place': place, 'lunar_month': mon, 'tithi': t, 'shaka': m['shaka'],
                         'kshaya': note == 'кшая', 'month_border': m['border'],
                         'tithi_start_lmt': A.local_str(t0, place), 'tithi_end_lmt': A.local_str(t1, place)})
    # адхика-месяцы — отдельным списком
    adh = [{'month': m['month'], 'month_ru': A.LUNAR_RU[m['month']], 'start_julian': A.iso(m['start']),
            'end_julian': A.iso(m['end']), 'shaka': m['shaka']} for m in mons
           if m['adhika'] and Y0 <= A.ymd_from_jd(m['start'], False)[0] <= Y1]
    data = {'feasts': rows, 'adhika_months': adh,
            'method': 'udaya-tithi at local sunrise (LMT), amanta months, Lahiri ayanamsa; ±1 day vs. period almanacs'}
    os.makedirs(os.path.join(HIST, 'data'), exist_ok=True)
    json.dump(data, open(os.path.join(HIST, 'data', 'calendar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    write_md(rows, adh)
    print(f'праздников: {len(rows)}; адхика-месяцев: {len(adh)}')


def write_md(rows, adh):
    by = {}
    for r in rows:
        by.setdefault(r['year'], {})[r['feast']] = r
    cols = ['gaura-purnima', 'rama-navami', 'chandana-yatra', 'nrisimha-chaturdashi', 'snana-yatra', 'ratha-yatra',
            'janmashtami', 'radhashtami', 'rasa-purnima']
    head = {'gaura-purnima': 'Гаура-пурнима', 'rama-navami': 'Рама-навами', 'chandana-yatra': 'Чандана-ятра',
            'nrisimha-chaturdashi': 'Нрисимха-чатурд.', 'snana-yatra': 'Снана-ятра', 'ratha-yatra': 'Ратха-ятра',
            'janmashtami': 'Джанмаштами', 'radhashtami': 'Радхаштами', 'rasa-purnima': 'Раса-пурнима'}
    dn = {'понедельник': 'пн', 'вторник': 'вт', 'среда': 'ср', 'четверг': 'чт', 'пятница': 'пт', 'суббота': 'сб',
          'воскресенье': 'вс'}
    out = ['', '| Год | Возраст | ' + ' | '.join(head[c] for c in cols) + ' |', '|---|---|' + '---|' * len(cols)]
    for y in sorted(by):
        cells = []
        for c in cols:
            r = by[y].get(c)
            if not r:
                cells.append('—')
                continue
            s = f"{r['date_julian'][8:]}.{r['date_julian'][5:7]} {dn[r['weekday_ru']]}"
            if r['kshaya']:
                s += ' к'
            if r['month_border']:
                s += ' *'
            cells.append(s)
        out.append(f'| {y} | {y - 1486} | ' + ' | '.join(cells) + ' |')
    out += ['', '**Чатурмасья** (Шаяна-экадаши → Уттхана-экадаши, по Пури):', '',
            '| Год | Шаяна-экадаши | Хера-панчами | Бахуда | Уттхана-экадаши |', '|---|---|---|---|---|']
    for y in sorted(by):
        f = lambda c: (by[y][c]['date_julian'][8:] + '.' + by[y][c]['date_julian'][5:7] + ' ' + dn[by[y][c]['weekday_ru']]) if c in by[y] else '—'
        out.append(f"| {y} | {f('shayana-ekadashi')} | {f('hera-panchami')} | {f('bahuda-yatra')} | {f('utthana-ekadashi')} |")
    out += ['', '**Адхика-месяцы** (по расчёту): ' + '; '.join(
        f"{a['month_ru']} Шака {a['shaka']} ({a['start_julian']} — {a['end_julian']})" for a in adh) + '.', '']
    md = os.path.join(HIST, 'calendar.md')
    txt = open(md, encoding='utf-8').read() if os.path.exists(md) else '<!-- TABLES -->\n<!-- /TABLES -->\n'
    new = '<!-- TABLES -->\n' + '\n'.join(out) + '\n<!-- /TABLES -->'
    txt = re.sub(r'<!-- TABLES -->.*?<!-- /TABLES -->', lambda m: new, txt, flags=re.S)
    open(md, 'w', encoding='utf-8').write(txt)


if __name__ == '__main__':
    main()
