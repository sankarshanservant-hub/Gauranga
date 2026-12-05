#!/usr/bin/env python3
"""Затмения 1450–1570, видимые из Навадвипы и Пури (GauraLila, история).

  pip install ephem
  python3 material-culture/history/tools/eclipses.py [--cache DIR]
      → material-culture/history/data/eclipses.json и таблицы в material-culture/history/eclipses.md
        (между метками <!-- TABLES --> … <!-- /TABLES -->)

Метод. Список затмений, время наибольшей фазы (TD), ΔT, тип, величины и полупродолжительности фаз — из NASA
Five Millennium Canon (F. Espenak, J. Meeus; eclipse.gsfc.nasa.gov, каталоги LE/SE 1401–1600; данные NASA —
общественное достояние). Каталог кэшируется в --cache (по умолчанию ~/.cache/gauralila-eclipses).
Местные обстоятельства считаются пакетом ephem (libastro: VSOP87, ELP2000; своя ΔT, отличие от NASA — секунды):
  • лунные: моменты контактов = наибольшая фаза ± полупродолжительности из каталога; высота Луны в Навадвипе и
    Пури в каждый момент и поминутно — видимые отрезки (центр Луны выше −0.8°: восход/заход верхнего края с рефракцией);
  • солнечные: поминутный перебор ±4 ч около наибольшей фазы, топоцентрические Солнце и Луна, местные контакты
    (уточнение до ~10 с), фаза (доля диаметра) и покрытие (доля площади диска), высота Солнца.
Календарь: дата юлианская (до 1582) и пролептическая григорианская; местное среднее солнечное время (LMT,
Навадвипа = UT + 5 ч 53,5 мин, Пури = UT + 5 ч 43,3 мин); лунный месяц (аманта), титхи, год Шака, бенгальский
солнечный месяц — см. astro.py.
"""
import argparse
import html
import json
import math
import os
import re
import urllib.request

import ephem

import astro as A

HERE = os.path.dirname(os.path.abspath(__file__))
HIST = os.path.dirname(HERE)
URLS = {'LE1401-1500': 'https://eclipse.gsfc.nasa.gov/LEcat5/LE1401-1500.html',
        'LE1501-1600': 'https://eclipse.gsfc.nasa.gov/LEcat5/LE1501-1600.html',
        'SE1401-1500': 'https://eclipse.gsfc.nasa.gov/SEcat5/SE1401-1500.html',
        'SE1501-1600': 'https://eclipse.gsfc.nasa.gov/SEcat5/SE1501-1600.html'}
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
Y0, Y1 = 1450, 1570
CORE = (1486, 1534)
LTYPE = {'N': 'penumbral', 'P': 'partial', 'T': 'total'}
STYPE = {'P': 'partial', 'A': 'annular', 'T': 'total', 'H': 'hybrid'}
TYPE_RU = {'penumbral': 'полутеневое', 'partial': 'частное', 'total': 'полное', 'annular': 'кольцеобразное',
           'hybrid': 'гибридное'}
VIS_ALT = -0.8
# затмения, связанные с лилами (событие истории hv-…, события lila-db ev-…, стихи житий)
LINKS = {'ecl-1486-02-18-l': {'history_event': 'hv-1486-lunar-eclipse-advent', 'lila_events': ['ev-gaura-appearance'],
                              'hagiography': ['ЧЧ Ади 13.20', 'ЧЧ Ади 13.89–103', 'ЧБ Ади 2.197–233', 'Мурари 1, сарга 5, 20',
                                              'Карнапура, «Махакавья», сарга 2, 39–40']}}


def fetch(cache):
    os.makedirs(cache, exist_ok=True)
    out = {}
    for k, u in URLS.items():
        f = os.path.join(cache, k + '.html')
        if not os.path.exists(f):
            with urllib.request.urlopen(u, timeout=60) as r:
                open(f, 'wb').write(r.read())
        txt = re.sub(r'<[^>]+>', '', open(f, encoding='latin-1').read())
        out[k] = html.unescape(txt)
    return out


def parse(texts):
    lun, sol = [], []
    for k, t in texts.items():
        for line in t.splitlines():
            p = line.split()
            if len(p) < 12 or not re.fullmatch(r'\d{5}', p[0]) or p[2] not in MON:
                continue
            y, mo, d = int(p[1]), MON[p[2]], int(p[3])
            if not Y0 <= y <= Y1:
                continue
            h, mi, s = map(int, p[4].split(':'))
            dt = int(p[5])
            td = A.jd_from_julian(y, mo, d, h + mi / 60 + s / 3600)
            rec = {'nasa_cat': p[0], 'td_greatest': p[4], 'delta_t': dt, 'saros': int(p[7]),
                   'jd_ut': td - dt / 86400.0}
            if k.startswith('LE'):
                f = lambda x: None if x == '-' else float(x)
                rec.update({'kind': 'lunar', 'type': LTYPE[p[8][0]], 'gamma': float(p[10]),
                            'pen_mag': float(p[11]), 'um_mag': float(p[12]),
                            'dur_pen': f(p[13]), 'dur_par': f(p[14]), 'dur_tot': f(p[15])})
                lun.append(rec)
            else:
                rec.update({'kind': 'solar', 'type': STYPE[p[8][0]], 'gamma': float(p[10]), 'mag': float(p[11])})
                sol.append(rec)
    return lun, sol


def intervals(fn, a, b, step=1 / 1440):
    """Отрезки [t0,t1] внутри [a,b], где fn(t) истинно (поминутно)."""
    out, cur, t = [], None, a
    while t <= b + 1e-9:
        v = fn(t)
        if v and cur is None:
            cur = t
        if not v and cur is not None:
            out.append((cur, t - step))
            cur = None
        t += step
    if cur is not None:
        out.append((cur, b))
    return out


def lunar_local(e, place):
    g = e['jd_ut']
    c = {'max': g}
    for name, dur in (('p', e['dur_pen']), ('u', e['dur_par']), ('t', e['dur_tot'])):
        if dur:
            c[name + '1'], c[name + '4'] = g - dur / 2880.0, g + dur / 2880.0
    moon = ephem.Moon()
    alt = {k: round(A.alt_deg(moon, place, v), 1) for k, v in c.items()}
    up = lambda t: A.alt_deg(moon, place, t) > VIS_ALT
    vis_pen = intervals(up, c['p1'], c['p4'])
    vis_um = intervals(up, c['u1'], c['u4']) if 'u1' in c else []
    vis_tot = intervals(up, c['t1'], c['t4']) if 't1' in c else []
    # что видно глазом: теневая фаза; полутеневую при pen_mag < 0.7 глазом не заметить
    if vis_um:
        status = 'visible' if alt['u1'] > VIS_ALT and alt['u4'] > VIS_ALT else 'partly'
    elif vis_pen and e['type'] == 'penumbral':
        status = 'penumbral-only'
    elif vis_pen:
        status = 'penumbral-phase-only'
    else:
        status = 'not-visible'
    if status == 'partly':
        if alt['u1'] <= VIS_ALT:
            note_ru = 'Луна восходит уже в затмении'
            note_en = 'the Moon rises already eclipsed'
        else:
            note_ru = 'Луна заходит в затмении'
            note_en = 'the Moon sets eclipsed'
        if alt['max'] <= VIS_ALT:
            note_ru += ' (наибольшая фаза — под горизонтом)'
            note_en += ' (greatest phase below the horizon)'
    else:
        note_ru = note_en = ''
    fmt = lambda iv: [[A.local_str(a, place)[11:], A.local_str(b, place)[11:]] for a, b in iv]
    return {'contacts_lmt': {k: A.local_str(v, place) for k, v in c.items()}, 'moon_alt': alt,
            'status': status, 'visible_umbral_lmt': fmt(vis_um), 'visible_total_lmt': fmt(vis_tot),
            'visible_penumbral_lmt': fmt(vis_pen), 'note': {'ru': note_ru, 'en': note_en}}


def overlap(rs, rm, d):
    """Доля площади солнечного диска, закрытая Луной."""
    if d >= rs + rm:
        return 0.0
    if d <= abs(rm - rs):
        return 1.0 if rm >= rs else (rm / rs) ** 2
    a1 = rs * rs * math.acos((d * d + rs * rs - rm * rm) / (2 * d * rs))
    a2 = rm * rm * math.acos((d * d + rm * rm - rs * rs) / (2 * d * rm))
    a3 = 0.5 * math.sqrt((-d + rs + rm) * (d + rs - rm) * (d - rs + rm) * (d + rs + rm))
    return (a1 + a2 - a3) / (math.pi * rs * rs)


def sm_geom(place, t):
    o = A.observer(place, t)
    s, m = ephem.Sun(o), ephem.Moon(o)
    d = float(ephem.separation((s.ra, s.dec), (m.ra, m.dec)))
    return d, float(s.radius), float(m.radius), math.degrees(s.alt)


def solar_local(e, place):
    g = e['jd_ut']
    f = lambda t: (lambda d, rs, rm, al: rs + rm - d)(*sm_geom(place, t))
    ts = [g - 4 / 24 + i / 1440 for i in range(8 * 60 + 1)]
    vals = [f(t) for t in ts]
    if max(vals) <= 0:
        return {'status': 'not-visible'}
    i_max = max(range(len(ts)), key=lambda i: vals[i])
    # уточнение максимума
    a, b = ts[max(0, i_max - 1)], ts[min(len(ts) - 1, i_max + 1)]
    for _ in range(40):
        m1, m2 = a + (b - a) / 3, b - (b - a) / 3
        if f(m1) < f(m2):
            a = m1
        else:
            b = m2
    tm = (a + b) / 2

    def root(lo, hi):
        for _ in range(40):
            mid = (lo + hi) / 2
            if (f(lo) > 0) == (f(mid) > 0):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    i1 = next(i for i in range(len(ts)) if vals[i] > 0)
    i4 = max(i for i in range(len(ts)) if vals[i] > 0)
    c1 = root(ts[i1 - 1], ts[i1]) if i1 > 0 else ts[0]
    c4 = root(ts[i4], ts[i4 + 1]) if i4 + 1 < len(ts) else ts[-1]
    d, rs, rm, al = sm_geom(place, tm)
    mag = (rs + rm - d) / (2 * rs)
    obsc = overlap(rs, rm, d)
    alts = {k: round(sm_geom(place, t)[3], 1) for k, t in (('c1', c1), ('max', tm), ('c4', c4))}
    upf = lambda t: sm_geom(place, t)[3] > VIS_ALT
    vis = intervals(upf, c1, c4)
    if not vis or mag < 0.01:  # касательное (фаза <1%) — не считаем видимым
        status = 'not-visible'
    elif alts['c1'] > VIS_ALT and alts['c4'] > VIS_ALT:
        status = 'visible'
    else:
        status = 'partly'
    note_ru = note_en = ''
    if status == 'partly':
        if alts['c1'] <= VIS_ALT:
            note_ru, note_en = 'Солнце восходит в затмении', 'the Sun rises eclipsed'
        else:
            note_ru, note_en = 'Солнце заходит в затмении', 'the Sun sets eclipsed'
    local_type = 'partial'
    if d <= abs(rm - rs):
        local_type = 'total' if rm >= rs else 'annular'
    return {'status': status, 'contacts_lmt': {'c1': A.local_str(c1, place), 'max': A.local_str(tm, place),
                                               'c4': A.local_str(c4, place)},
            'sun_alt': alts, 'magnitude': round(mag, 3), 'obscuration': round(obsc, 3), 'local_type': local_type,
            'visible_lmt': [[A.local_str(a, place)[11:], A.local_str(b, place)[11:]] for a, b in vis],
            'note': {'ru': note_ru, 'en': note_en}, '_tmax': tm}


def calendar_info(jd, solar=False):
    if solar:  # амавасья — последний день кончающегося месяца (аманта)
        nm = A.prev_new_moon(jd + 1.5)
        lm = A.lunar_month(nm - 0.05)
        t = 30
    else:
        lm = A.lunar_month(jd)
        t = A.tithi(jd)
    sm = A.solar_month(jd)
    return {'lunar_month': lm['month'], 'lunar_month_ru': A.LUNAR_RU[lm['month']], 'adhika': lm['adhika'],
            'month_border': lm['border'], 'tithi': t,
            'paksha': 'shukla' if t <= 15 else 'krishna', 'shaka': lm['shaka'],
            'solar_month_ru': sm['ru'], 'solar_month_en': sm['en'], 'solar_day_approx': sm['day_approx']}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', default=os.path.expanduser('~/.cache/gauralila-eclipses'))
    args = ap.parse_args()
    lun, sol = parse(fetch(args.cache))
    out = []
    for e in sorted(lun + sol, key=lambda x: x['jd_ut']):
        r = {k: v for k, v in e.items() if k != 'jd_ut'}
        g = e['jd_ut']
        r['id'] = f"ecl-{A.iso(g)}-{'l' if e['kind'] == 'lunar' else 's'}"
        r['date_julian'] = A.iso(g)
        r['date_gregorian'] = A.iso(g, True)
        r['ut_greatest'] = A.hm(A.ymd_from_jd(g, False)[3])
        r['type_ru'] = TYPE_RU[e['type']]
        r['local'] = {}
        for pl in A.PLACES:
            r['local'][pl] = lunar_local(e, pl) if e['kind'] == 'lunar' else solar_local(e, pl)
        # календарь — на момент наибольшей фазы (для солнечного — местной, Навадвипа, если видно)
        tcal = g
        if e['kind'] == 'solar':
            tcal = r['local']['navadvipa'].get('_tmax') or r['local']['puri'].get('_tmax') or g
            for pl in A.PLACES:
                r['local'][pl].pop('_tmax', None)
        r['calendar'] = calendar_info(tcal, e['kind'] == 'solar')
        lj = A.local_jd(tcal, 'navadvipa')
        r['local_date_navadvipa'] = A.iso(lj)
        r['weekday_navadvipa'] = A.WEEKDAY_RU[A.weekday(lj)]
        h = A.ymd_from_jd(lj, False)[3]
        if e['kind'] == 'lunar' and h < 6:  # после полуночи: «ночь с … на …» (индийские сутки — от восхода)
            r['night_of'] = A.WEEKDAY_RU[A.weekday(lj - 1)]
        r['core'] = CORE[0] <= int(r['date_julian'][:4]) <= CORE[1]
        r.update(LINKS.get(r['id'], {}))
        r['visible'] = any(v['status'] in ('visible', 'partly') for v in r['local'].values())
        out.append(r)
    os.makedirs(os.path.join(HIST, 'data'), exist_ok=True)
    json.dump(out, open(os.path.join(HIST, 'data', 'eclipses.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1)
    write_tables(out)
    n = sum(1 for r in out if r['visible'])
    nc = sum(1 for r in out if r['visible'] and r['core'])
    print(f'затмений 1450–1570: {len(out)}; видимых (теневая/солнечная фаза): {n}; из них 1486–1534: {nc}')


STATUS_RU = {'visible': 'видно целиком', 'partly': 'видно частично', 'not-visible': '—',
             'penumbral-only': 'полутень (глазом не заметно)', 'penumbral-phase-only': 'только полутеневая фаза'}


def cell(r, pl):
    L = r['local'][pl]
    st = L['status']
    if r['kind'] == 'lunar':
        if st in ('visible', 'partly'):
            c = L['contacts_lmt']
            s = f"{c['u1'][11:]}–{c['u4'][11:]}"
            if 't1' in c:
                s += f" (полн. {c['t1'][11:]}–{c['t4'][11:]})"
            s += f"; h☾ {L['moon_alt']['max']}°"
            if st == 'partly':
                vis = ', '.join(f'{a}–{b}' for a, b in L['visible_umbral_lmt'])
                s += f"; видно {vis} — {L['note']['ru']}"
            return s
        return STATUS_RU[st]
    if st in ('visible', 'partly'):
        c = L['contacts_lmt']
        s = (f"{c['c1'][11:]}–{c['c4'][11:]}, макс. {c['max'][11:]}; Ф {L['magnitude']:.2f}, "
             f"покр. {round(100 * L['obscuration'])}%; h☉ {L['sun_alt']['max']}°")
        if st == 'partly':
            s += f"; {L['note']['ru']}"
        return s
    return '—'


def cal_cell(r):
    c = r['calendar']
    t = c['tithi']
    if r['kind'] == 'lunar':
        tt = 'пурнима' if t in (15, 16) else f'титхи {t}'
    else:
        tt = 'амавасья' if t in (30, 1) else f'титхи {t}'
    m = c['lunar_month_ru'] + (' (адхика)' if c['adhika'] else '') + (' *' if c['month_border'] else '')
    return f"{m}, {tt}; Шака {c['shaka']}; {c['solar_month_ru']} ≈{c['solar_day_approx']}"


def write_tables(out):
    rows = []
    for title, pred in ((f'### 1486–1534 (годы Махапрабху)', lambda r: r['core']),
                        ('### 1450–1485 (до явления)', lambda r: int(r['date_julian'][:4]) < CORE[0]),
                        ('### 1535–1570 (после ухода)', lambda r: int(r['date_julian'][:4]) > CORE[1])):
        rows += ['', title, '',
                 '| Дата UT (юл.) | Дата UT (григ.) | Местная дата, день недели | Затмение | Наиб. фаза, UT | Величина | Навадвипа (LMT) | Пури (LMT) | Месяц, титхи, Шака, солн. месяц |',
                 '|---|---|---|---|---|---|---|---|---|']
        for r in out:
            if not pred(r) or not r['visible']:
                continue
            kind = ('лунное ' if r['kind'] == 'lunar' else 'солнечное ') + r['type_ru']
            mag = (f"тень {r['um_mag']:.2f}" if r['kind'] == 'lunar' else f"{r['mag']:.3f}")
            ld = r['local_date_navadvipa']
            wd = f"{ld[8:]}.{ld[5:7]} {r['weekday_navadvipa']}"
            if r.get('night_of'):
                sh = {'понедельник': 'пн', 'вторник': 'вт', 'среда': 'ср', 'четверг': 'чт', 'пятница': 'пт', 'суббота': 'сб', 'воскресенье': 'вс'}
                wd += f" (ночь с {sh[r['night_of']]} на {sh[r['weekday_navadvipa']]})"
            rows.append(f"| {r['date_julian']} | {r['date_gregorian']} | {wd} | {kind} | "
                        f"{r['ut_greatest']} | {mag} | {cell(r, 'navadvipa')} | {cell(r, 'puri')} | {cal_cell(r)} |")
    md = os.path.join(HIST, 'eclipses.md')
    txt = open(md, encoding='utf-8').read() if os.path.exists(md) else '<!-- TABLES -->\n<!-- /TABLES -->\n'
    new = '<!-- TABLES -->\n' + '\n'.join(rows) + '\n\n<!-- /TABLES -->'
    txt = re.sub(r'<!-- TABLES -->.*?<!-- /TABLES -->', lambda m: new, txt, flags=re.S)
    open(md, 'w', encoding='utf-8').write(txt)


if __name__ == '__main__':
    main()
