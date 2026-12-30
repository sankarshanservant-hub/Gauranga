"""Выгрузка базы «Как это было» для раздела GauraLila (сайт и приложение).
  python3 material-culture/tools/export_gauralila.py      # → material-culture/export/gauralila/*.json
Формат описан в material-culture/export/gauralila/FORMAT.md.
"""
import datetime, glob, json, os, re
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
ROOT = os.path.dirname(BASE)
OUT = os.path.join(BASE, 'export', 'gauralila')
KH = {'Ади': 'Ади', 'Мадхья': 'Мадхья', 'Антья': 'Антья'}
RUBRIC_RU = {'home': 'Дом', 'kitchen': 'Кухня и еда', 'dress': 'Одежда и облик', 'rites': 'Обряды и поклонение',
             'town': 'Общество и труд', 'music': 'Музыка и киртан', 'nature': 'Природа', 'puri': 'Пури',
             'travel': 'Путь и края'}
RUBRIC_EN = {'home': 'Home', 'kitchen': 'Kitchen and food', 'dress': 'Dress', 'rites': 'Rites and worship',
             'town': 'Society and work', 'music': 'Music and kirtan', 'nature': 'Nature', 'puri': 'Puri',
             'travel': 'Roads and lands'}
EVID = {'epoch': {'ru': 'свидетельство эпохи', 'en': 'evidence of the period'},
        'hagiography': {'ru': 'по житиям', 'en': 'from the hagiographies'},
        'later-reconstruction': {'ru': 'реконструкция по поздним данным', 'en': 'reconstructed from later data'}}


def rng(s):
    """'13.111–118' / '13.5' / '4.30–34' → (глава, от, до)."""
    m = re.match(r'(\d+)\.(\d+)(?:\s*[–-]\s*(?:(\d+)\.)?(\d+))?', s)
    if not m: return None
    ch, a = int(m[1]), int(m[2])
    b = int(m[4]) if m[4] else a
    if m[3] and int(m[3]) != ch: b = 10 ** 6
    return ch, a, b


def parse_ref(r):
    """Ссылка карточки → {'source','khanda','ch','from','to'} или None (ЧЧ, ЧБ, Мурари)."""
    m = re.match(r'(ЧЧ|ЧБ)\s+(Ади|Мадхья|Антья)\s+([\d.,–\- ]+)', r)
    if m:
        x = rng(m[3].strip())
        if x: return {'source': 'cc' if m[1] == 'ЧЧ' else 'cb', 'khanda': m[2], 'ch': x[0], 'from': x[1], 'to': x[2]}
    m = re.match(r'Лочан,\s*([А-Яа-я-]+-кханда),\s*ч\.\s*(\d+),\s*ст\.\s*(\d+)(?:[–-](\d+))?', r)
    if m and (m[1], int(m[2])) in LOCHANA_PORTION:
        a = int(m[3])
        return {'source': 'lochana-cm', 'khanda': LOCHANA_PORTION[(m[1], int(m[2]))], 'ch': 0, 'from': a, 'to': int(m[4] or a)}
    m = re.match(r'Мурари\s+(\d+),\s*сарга\s+(\d+)(?:,\s*ст\.\s*(\d+)(?:[–-](\d+))?)?', r)
    if m:
        a = int(m[3]) if m[3] else 1
        return {'source': 'murari-kcc', 'khanda': m[1], 'ch': int(m[2]), 'from': a, 'to': int(m[4]) if m[4] else (a if m[3] else 10 ** 6)}
    return None


LOCHANA_PORTION = {}
for _l in open(os.path.join(ROOT, 'lochana', 'Lochana-Chaitanya-Mangala-ru-full.md'), encoding='utf-8'):
    _m = re.match(r'# (\S+-кханда), часть (\d+) \(порция (\d+)\)', _l)
    if _m: LOCHANA_PORTION[(_m[1], int(_m[2]))] = f'lochana/ru/{_m[3]}.md'


def lila_ranges(e):
    """Диапазоны стихов лилы из lilas.json (cc/cb/murari)."""
    out, src, ref = [], e['source'], e.get('ref') or ''
    if src == 'cc':
        m = re.match(r'(Ади|Мадхья|Антья)\s+(.*)', ref)
        if m:
            x = rng(m[2])
            if x: out.append((m[1], x[0], x[1], x[2]))
    elif src == 'cb':
        m = re.match(r'(Ади|Мадхья|Антья)\s+(\d+),\s*(\d+)(?:[–-](\d+))?', ref)
        if m: out.append((m[1], int(m[2]), int(m[3]), int(m[4] or m[3])))
    elif src == 'lochana-cm':
        for v in e.get('verses') or []:
            try: out.append((v['file'], 0, int(v['from']), int(v.get('to') or v['from'])))
            except (KeyError, ValueError, TypeError): pass
    elif src == 'murari-kcc':
        m = re.match(r'Пракрама\s+(\d+),\s*(.*)', ref)
        if m:
            for sm in re.finditer(r'сарга\s+(\d+),\s*шлок\w*\s+(\d+)(?:[–-](\d+))?', m[2]):
                out.append((m[1], int(sm[1]), int(sm[2]), int(sm[3] or sm[2])))
    return out


UNIT_WORDS = [  # (регэксп основы, id единицы в units.yaml)
    (r'каури|раковин|cowr', 'kauri'), (r'ганд', 'ganda'), (r'пан(?:а|ы|ов)?\b|pan\b|pana', 'pana'), (r'кахан', 'kahan'),
    (r'тангк|танк|tank', 'tanka'), (r'рати', 'rati'), (r'тол[аыу]?\b|tola', 'tola'), (r'сер(?:а|ов)?\b|seer', 'ser'),
    (r'ман(?:а|ов)?\b|maund', 'man'), (r'локт|cubit', 'hasta'), (r'крош|кош\b|krosha|kos\b', 'krosha'),
    (r'йоджан|yojana', 'yojana'), (r'данд(?!а-)|danda', 'danda'), (r'прахар|prahara', 'prahara'), (r'мухурт|muhurta', 'muhurta')]
_RU = 'один одна одно два две три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать'.split()
_RU_T = {'двадцать': 20, 'тридцать': 30, 'сорок': 40, 'пятьдесят': 50, 'шестьдесят': 60, 'семьдесят': 70, 'восемьдесят': 80,
         'девяносто': 90, 'сто': 100, 'двести': 200, 'триста': 300, 'четыреста': 400, 'пятьсот': 500, 'тысяча': 1000}
_EN = 'one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
_EN_T = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90,
         'hundred': 100, 'thousand': 1000}
NUM = {**{w: (i + 1 if i > 2 else 1) for i, w in enumerate(_RU)}, **_RU_T,
       **{w: i + 1 for i, w in enumerate(_EN)}, **_EN_T}
for w, v in (('два', 2), ('две', 2), ('три', 3), ('четыре', 4), ('пять', 5), ('шесть', 6), ('семь', 7), ('восемь', 8),
             ('девять', 9), ('десять', 10)):
    NUM[w] = v
NUM.update({'одиннадцать': 11, 'двенадцать': 12, 'тринадцать': 13, 'четырнадцать': 14, 'пятнадцать': 15,
            'шестнадцать': 16, 'семнадцать': 17, 'восемнадцать': 18, 'девятнадцать': 19})


def quantities(text):
    """Количества в тексте карточки → [{match, value, unit}] для калькулятора (оригинал в тексте не меняется)."""
    out = []
    for lang in ('ru', 'en'):
        t = (text or {}).get(lang) or ''
        for m in re.finditer(r'(\d[\d\s ]*(?:[.,]\d+)?|[А-Яа-яёA-Za-z]+)\s+([А-Яа-яёA-Za-z-]+)', t):
            n, w = m[1].strip(), m[2].lower()
            unit = next((u for rx, u in UNIT_WORDS if re.match(rx, w)), None)
            if not unit: continue
            if n[0].isdigit(): v = float(n.replace(' ', '').replace('\u00a0', '').replace(',', '.'))
            else:
                v = NUM.get(n.lower())
                if v is None: continue
            out.append({'lang': lang, 'match': m[0], 'value': v, 'unit': unit})
    return out


def main():
    items = []
    for f in sorted(glob.glob(os.path.join(BASE, 'items', '*.yaml'))):
        for it in yaml.safe_load(open(f, encoding='utf-8')) or []:
            it['_file'] = os.path.basename(f)
            items.append(it)
    ids = {it['id'] for it in items}
    alias = {a: it['id'] for it in items for a in it.get('aliases') or []}

    # связи с базой лил
    lilas = json.load(open(os.path.join(ROOT, 'lila-db', 'export', 'lilas.json'), encoding='utf-8'))
    index = {}
    for e in lilas:
        for kh, ch, a, b in lila_ranges(e):
            index.setdefault((e['source'], kh, ch), []).append((a, b, e['id'], e.get('event')))
    lila_links, item_lilas = {}, {}
    for it in items:
        found = set()
        for r in it.get('hagiography') or []:
            p = parse_ref(str(r))
            if not p: continue
            for a, b, lid, ev in index.get((p['source'], p['khanda'], p['ch']), []):
                if a <= p['to'] and p['from'] <= b: found.add(lid)
        item_lilas[it['id']] = sorted(found)
        for lid in found: lila_links.setdefault(lid, []).append(it['id'])

    media, out_items, bad_see = [], [], []
    for it in items:
        for im in it.get('images') or []:
            media.append({'type': 'image', 'file': im['file'], 'license': im.get('license'), 'author': im.get('author'),
                          'url': im.get('url'), 'note': im.get('note'), 'item': it['id']})
        for au in it.get('audio') or []:
            media.append({'type': 'audio', 'file': au.get('file'), 'license': au.get('license'), 'author': au.get('author'),
                          'url': au.get('url'), 'item': it['id']})
        see = list(dict.fromkeys(alias.get(s, s) for s in it.get('see') or [] if alias.get(s, s) in ids))
        bad_see += [(it['id'], s) for s in it.get('see') or [] if alias.get(s, s) not in ids]
        r = it.get('rubric')
        out_items.append({
            'id': it['id'], 'aliases': it.get('aliases') or [], 'kind': it.get('kind', 'item'),
            'title': it.get('title'), 'text': it.get('text'),
            'rubric': r, 'rubric_title': {'ru': RUBRIC_RU.get(r), 'en': RUBRIC_EN.get(r)},
            'evidence': {'level': it.get('era_evidence'), 'label': EVID.get(it.get('era_evidence')), 'note': it.get('evidence_note')},
            'hagiography': it.get('hagiography') or [], 'sources': it.get('sources') or [],
            'lilas': item_lilas[it['id']], 'see': see,
            'images': it.get('images') or [], 'audio': it.get('audio') or [],
            'recipe': it.get('recipe'),
            'quantities': quantities(it.get('text')),
            'game': it.get('game'),
            'internal': {'visual_refs': it.get('visual_refs') or [], 'todo': it.get('todo'), 'file': it['_file']},
        })

    recipes = yaml.safe_load(open(os.path.join(BASE, 'recipes', 'recipes.yaml'), encoding='utf-8')) or []
    units = yaml.safe_load(open(os.path.join(BASE, 'units.yaml'), encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True)
    dump = lambda name, obj: json.dump(obj, open(os.path.join(OUT, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dump('items.json', out_items)
    dump('aliases.json', dict(sorted(alias.items())))
    dump('recipes.json', recipes)
    dump('units.json', units)
    dump('media.json', media)
    dump('lila_links.json', {k: sorted(v) for k, v in sorted(lila_links.items())})
    rub = {}
    for it in out_items: rub[it['rubric']] = rub.get(it['rubric'], 0) + 1
    meta = {'generated': datetime.date.today().isoformat(), 'items': len(out_items),
            'highlights': sum(1 for i in out_items if i['kind'] == 'highlight'), 'recipes': len(recipes),
            'images': sum(1 for m in media if m['type'] == 'image'), 'audio': sum(1 for m in media if m['type'] == 'audio'),
            'items_linked_to_lilas': sum(1 for i in out_items if i['lilas']), 'lilas_with_items': len(lila_links),
            'rubrics': {k: {'count': v, 'ru': RUBRIC_RU.get(k), 'en': RUBRIC_EN.get(k)} for k, v in sorted(rub.items())},
            'attribution': 'Изображения и звуки CC BY / CC BY-SA — показывать автора и лицензию (media.json); '
                           'курсы валют — ExchangeRate-API (open.er-api.com).'}
    codex = {}
    for it in out_items:
        c = (it.get('game') or {}).get('codex')
        if c: codex.setdefault(c, []).append(it['id'])
    dump('codex_map.json', codex)
    hist = os.path.join(BASE, 'history')
    if os.path.isdir(hist):
        ev = yaml.safe_load(open(os.path.join(hist, 'events.yaml'), encoding='utf-8')) or []
        pe = yaml.safe_load(open(os.path.join(hist, 'persons.yaml'), encoding='utf-8')) or []
        ev.sort(key=lambda e: (e.get('date') or {}).get('year') or 0)
        for e in ev:  # связь с лилами для сайта: у событий — lila_events
            e.setdefault('lila_links', e.get('lila_events') or [])
        dump('history_events.json', ev)
        dump('history_persons.json', pe)
        # слои: lila — сама Гаура-лила (Господь и спутники); context — фон эпохи (отдельная тема сайта)
        dump('lila_events_history.json', [e for e in ev if e.get('layer') == 'lila'])
        dump('context_events.json', [e for e in ev if e.get('layer') == 'context'])
        dump('lila_persons.json', [p for p in pe if p.get('layer') == 'lila'])
        dump('context_persons.json', [p for p in pe if p.get('layer') == 'context'])
        meta['history_events'], meta['history_persons'] = len(ev), len(pe)
        meta['history_layers'] = {
            'events': {k: sum(1 for e in ev if e.get('layer') == k) for k in ('lila', 'context')},
            'persons': {k: sum(1 for p in pe if p.get('layer') == k) for k in ('lila', 'context')}}
        for name in ('eclipses', 'calendar'):  # расчётные данные (history/tools/eclipses.py, festivals.py)
            f = os.path.join(hist, 'data', name + '.json')
            if os.path.exists(f):
                data = json.load(open(f, encoding='utf-8'))
                dump(name + '.json', data)
                if name == 'eclipses':
                    meta['eclipses'] = len(data)
                    meta['eclipses_visible'] = sum(1 for x in data if x.get('visible'))
                else:
                    meta['calendar_feasts'] = len(data.get('feasts') or [])
    art_dir = os.path.join(BASE, 'articles')
    if os.path.isdir(art_dir):
        arts = {}
        for fn in sorted(glob.glob(os.path.join(art_dir, '*.*.md'))):
            slug, lang = os.path.basename(fn)[:-3].rsplit('.', 1)
            md = open(fn, encoding='utf-8').read()
            aid = (re.search(r'id: (art-[\w-]+)', md) or [None, 'art-' + slug])[1]
            title = (re.search(r'(?m)^# (.+)$', md) or [None, slug])[1]
            body = re.sub(r'(?s)^<!--.*?-->\s*', '', md)
            a = arts.setdefault(aid, {'id': aid, 'slug': slug, 'title': {}, 'markdown': {},
                                      'items': sorted(set(re.findall(r'\b(mc-[\w-]+)', md)))})
            a['title'][lang], a['markdown'][lang] = title, body
            for yf in re.findall(r'items/([\w-]+\.yaml)', md):
                yp = os.path.join(BASE, 'items', yf)
                if os.path.exists(yp):
                    a['items'] = sorted(set(a['items']) | {c['id'] for c in yaml.safe_load(open(yp, encoding='utf-8')) or []})
        dump('articles.json', list(arts.values()))
        meta['articles'] = len(arts)
    # портреты лиц эпохи (portraits/README.md) и разборы лил (lila-context/README.md) — один формат
    for folder, pre in (('portraits', 'pt-'), ('lila-context', 'lc-')):
        out = {}
        for fn in sorted(glob.glob(os.path.join(BASE, folder, '*.*.md'))):
            slug, lang = os.path.basename(fn)[:-3].rsplit('.', 1)
            md = open(fn, encoding='utf-8').read()
            x = out.setdefault(slug, {'id': pre + slug, 'slug': slug, 'title': {}, 'markdown': {}, 'ids': []})
            ev = re.search(r'лила: (ev-[\w-]+)', md)
            if ev:
                x['event'] = ev[1]
            x['title'][lang] = re.search(r'(?m)^# (.+)$', md)[1]
            tail = re.search(r'(?sm)^(?:Лица и карточки|People and cards): (.*?)(?=\n\s*\n|\Z)', md)
            if tail and not x['ids']:
                x['ids'] = [i for i in re.split(r'[,\s]+', tail[1]) if i]
            md = re.sub(r'(?s)^<!--.*?-->\s*', '', md)
            x['markdown'][lang] = md.replace(tail[0], '') if tail else md
        name = folder.replace('-', '_')
        dump(name + '.json', list(out.values()))
        meta[name] = len(out)
    meta['quantities'] = sum(len(i['quantities']) for i in out_items)
    meta['codex_keys'] = len(codex)
    dump('meta.json', meta)
    print(json.dumps({k: v for k, v in meta.items() if k != 'rubrics'}, ensure_ascii=False))
    if bad_see: print('see → несуществующие id:', bad_see[:20])


main()
