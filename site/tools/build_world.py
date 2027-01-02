#!/usr/bin/env python3
"""Раздел «Мир» сайта «Гаура-лила»: выгрузка material-culture/export/gauralila → site/data/world + site/assets/world.

    python3 material-culture/tools/export_gauralila.py   # сначала свежая выгрузка базы
    python3 site/tools/build_world.py [--no-media]

Что делает: делит базу на лёгкие файлы по языкам и рубрикам, превращает markdown в HTML (mdhtml.py), ссылки вида
`mc-…`/`hv-…`/`rc-…` — в ссылки раздела, стихи лил — в связи с лилами сайта (data/timeline.json), ужимает картинки и
переводит звуки в mp3. Служебные поля (`internal`, `game`) на сайт не попадают; пути к файлам репозитория вычищаются,
а если что-то осталось — сборка останавливается (LEAK).
"""
import collections
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import mdhtml  # noqa: E402

SRC = os.path.join(ROOT, 'material-culture/export/gauralila')
OUT = os.path.join(ROOT, 'site/data/world')
MEDIA = os.path.join(ROOT, 'site/assets/world')
LANGS = ('ru', 'en')
CYR = re.compile('[А-Яа-яёЁ]')
LEAK = re.compile(r'\.(?:md|yaml|py)\b|research/|-facts\b|material-culture/|todo', re.I)


def load(name):
    d = json.load(open(os.path.join(SRC, name), encoding='utf-8'))
    if isinstance(d, dict):
        for k in ('items', 'recipes', 'articles', 'events'):
            if isinstance(d.get(k), list):
                return d[k]
    return d


def dump(name, obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    if LEAK.search(s):
        for m in list(LEAK.finditer(s))[:12]:
            print('LEAK', name, '…' + s[max(0, m.start() - 90):m.end() + 30] + '…')
        leaks.append(name)
    with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as f:
        f.write(s)


leaks = []
items = load('items.json')
articles = load('articles.json')
portraits = load('portraits.json')
# разбор рассказывает несколько лил: в заголовке одна, остальные — здесь
ALSO = {'ev-gundicha-marjana': 'gundicha-and-ratha-yatra', 'ev-prataparudra-mercy': 'gundicha-and-ratha-yatra',
        **dict.fromkeys(['ev-ishvara-puri-navadvipa', 'ev-departure-for-gaya', 'ev-gaya-journey-deer-lesson', 'ev-mandara-fever-brahmana-water', 'ev-jagannatha-mishra-accepts-pinda', 'ev-gaya-vishnupada-prema', 'ev-gaya-heavenly-voice-return', 'ev-kanai-natashala-vision-after-gaya', 'ev-return-navadvipa-welcome'], 'gaya-initiation'),
        **dict.fromkeys(['ev-gangadasa-ferry-rescue', 'ev-murari-sees-rama-mahaprakasha', 'ev-haridasa-scars-mahaprakasha', 'ev-mukunda-danda-prasada', 'ev-lord-eats-offerings-throne'], 'mahaprakasha'),
        **dict.fromkeys(['ev-leaving-navadvipa', 'ev-students-offend-sannyasa-resolve', 'ev-sannyasa-mantra-dream', 'ev-keshava-bharati-navadvipa', 'ev-sannyasa-decision-devotees-grief', 'ev-lament-after-lord-leaves', 'ev-nityananda-follows-to-katwa', 'ev-gangadhara-becomes-chaitanya-dasa', 'ev-keshava-bharati-dances-katwa'], 'sannyasa-katwa'),
        **dict.fromkeys(['ev-radha-desha-wandering', 'ev-lord-praises-ganga', 'ev-advaita-boat-ganga-vrindavana', 'ev-advaita-feast-shantipura', 'ev-devotees-bind-lord-by-name', 'ev-shachi-breaks-fast-nityananda', 'ev-nityananda-brings-navadvipa-to-shantipura', 'ev-crowds-cross-ganga-phulia', 'ev-achyuta-child-meets-sannyasi-lord', 'ev-farewell-shantipura'], 'shantipura-reunion'),
        **dict.fromkeys(['ev-sarvabhauma-meeting', 'ev-first-darshan-jagannatha', 'ev-gopinatha-sarvabhauma-debate'], 'sarvabhauma-deliverance'),
        **dict.fromkeys(['ev-departure-for-south', 'ev-alalanatha-prema-chain', 'ev-return-visit-ramananda'], 'ramananda-godavari'),
        **dict.fromkeys(['ev-gauda-sultan-sees-crowds', 'ev-natashala-kanai-return', 'ev-departure-for-gauda'], 'ramakeli-rupa-sanatana'),
        'ev-haridasa-puri-hut': 'haridasa-departure'}
contexts = load('lila_context.json')   # разборы лил: по одному на событие
events = load('history_events.json')
persons = load('history_persons.json')
recipes = load('recipes.json')
eclipses = load('eclipses.json')
calendar = load('calendar.json')
units = load('units.json')
timeline = json.load(open(os.path.join(ROOT, 'site/data/timeline.json'), encoding='utf-8'))
site_ev = {e['id'] for ep in timeline['episodes'] for e in ep['events']}
site_persons = json.load(open(os.path.join(ROOT, 'site/data/persons.json'), encoding='utf-8'))
site_places = json.load(open(os.path.join(ROOT, 'site/data/places.json'), encoding='utf-8'))
_l = json.load(open(os.path.join(ROOT, 'lila-db/export/lilas.json'), encoding='utf-8'))
lila_ev = {x['id']: x.get('event') for x in (_l if isinstance(_l, list) else _l['lilas'])}

# ——— ссылки: id → (путь раздела, заголовок) ———
LINK = {}
for x in items:
    for k in [x['id']] + x['aliases']:
        LINK[k] = ('things/' + x['id'], x['title'])
for x in events:
    LINK[x['id']] = ('history/' + x['id'], x['title'])
for x in persons:
    LINK[x['id']] = ('history/' + x['id'], {'ru': x['ru'], 'en': x['en']})
for x in recipes:
    LINK[x['id']] = ('kitchen/' + x['id'], x['title'])
SLUGS = {a['slug']: ('articles/' + a['slug'], a['title']) for a in articles}
# портреты: чей портрет (теги лиц базы лил) — для ссылок из лил, свитка спутника и раздела «Лица»; порядок — порядок показа
PORTRAITS = {'shachi': ['@shachi'], 'vishnupriya': ['@vishnupriya'], 'advaita-acharya': ['@advaita'], 'haridasa-thakura': ['@haridasa-thakura'], 'shrivasa': ['@srivasa'],
             'jagai-madhai': ['@jagai-madhai'], 'chand-kazi': ['@chand-kazi'], 'husain-shah': ['@gauda-sultan'], 'rupa-sanatana': ['@rupa-gosvami', '@sanatana-gosvami'],
             'sarvabhauma': ['@sarvabhauma'], 'ramananda-raya': ['@ramananda-raya'], 'prataparudra': ['@prataparudra'], 'shivananda-sena': ['@shivananda-sena'],
             'jagadananda': ['@jagadananda-pandita'], 'raghunatha-dasa': ['@raghunatha-dasa']}
portraits = sorted((x for x in portraits if len(x['markdown']) == 2), key=lambda x: list(PORTRAITS).index(x['slug']))
SLUGS.update({x['slug']: ('portraits/' + x['slug'], x['title']) for x in portraits})
contexts = [x for x in contexts if len(x['markdown']) == 2]
for x in contexts:
    assert x['event'] in site_ev, x['event']
SLUGS.update({x['slug']: ('lilas/' + x['slug'], x['title']) for x in contexts})
PT_HP = {i: x['slug'] for x in portraits for i in x['ids'] if i.startswith('hp-') for p in persons if p['id'] == i and p.get('same_as') in PORTRAITS[x['slug']]}


def a_html(path, text):
    return f'<a href="#world/{path}" data-w="{path}">{text}</a>'


def link(path_title, lang, quote=True):
    path, title = path_title
    t = re.sub(r'\*', '', title[lang])
    t = html.escape(t[:1].upper() + t[1:], quote=False)
    return a_html(path, (f'«{t}»' if lang == 'ru' else f'“{t}”') if quote else t)


def linkify(h, lang):
    """id карточек, событий, рецептов и слаги статей в готовом HTML → ссылки."""
    h = re.sub(r'`?\b((?:mc|hv|hp|rc)-[a-z0-9][a-z0-9-]*[a-z0-9])\b`?',
               lambda m: link(LINK[m.group(1)], lang) if m.group(1) in LINK else unknown(m.group(0)), h)
    h = re.sub(r'`([a-z0-9-]+)`', lambda m: link(SLUGS[m.group(1)], lang) if m.group(1) in SLUGS else m.group(0), h)
    return h.replace('`', '')


missing = collections.Counter()


def unknown(s):
    missing[s] += 1
    return s


# ——— чистка служебного ———
def clean(s, lang):
    if not s:
        return ''
    s = re.sub(r'\s*\[(?:Из слитой карточки|From merged card)[^\]]*\]\s*', ' ', s)
    ours = 'наш перевод' if lang == 'ru' else 'our translation'
    s = re.sub(r'(?:перевод|translation|перевод/translation)\s*(?:—|-|in|:)\s*`?(?:material-culture/)?(?:primary/[\w/-]+/|(?=0\d-|jayananda/))[\w/.-]+?\.md`?(?:\s*§[\d, §–и-]+)?', ours, s, flags=re.I)
    s = re.sub(r'`?(?:material-culture/)?primary/(?:chandimangal|shunya-purana)/?[\w.-]*`?', ours, s)
    s = re.sub(r'`?(?:material-culture/)?(?:units\.yaml|UNITS\.md|tools/units\.py)`?', 'меры и деньги эпохи' if lang == 'ru' else 'measures and money of the age', s)
    s = re.sub(r'`?(?:material-culture/)?history/rulers\.md`?', 'таблица правителей' if lang == 'ru' else 'table of rulers', s)
    s = re.sub(r'`?(?:material-culture/)?history/eclipses\.md`?', 'расчёт затмений' if lang == 'ru' else 'eclipse calculation', s)
    s = re.sub(r'`?(?:material-culture/)?history/calendar\.md`?', 'расчёт календаря' if lang == 'ru' else 'calendar calculation', s)
    s = re.sub(r'\s*[;,(—–]?\s*(?:через|via|по|per|see|см\.|выписки? —|notes —)?\s*`?(?:material-culture/|parshadas/)?(?:research/|facts/)?[\w-]+-facts(?:\.md)?`?(?:,?\s*[FP№]\s?[\d–,\sFP№-]*\d)?\)?', _facts, s)
    s = re.sub(r'\(подтверждает todo в ([^)]*)\)', r'(\1)', s)
    s = re.sub(r'\s*\(todo\)', '', s, flags=re.I)
    s = re.sub(r'\(confirms the todo in ([^)]*)\)', r'(\1)', s)
    s = re.sub(r'(?:статья |article )?`?material-culture/articles/([a-z-]+)\.(?:ru|en)\.md`?(?:, (?:сн\.|n\.|fn\.) [\d–]+)?', r'`\1`', s)
    s = re.sub(r'(?:;?\s*(?:файлы|files)\s*(?:—|in)|\s*(?:—|are in))?\s*`?material-culture/(?:audio|recipes)/`?', '', s)
    s = re.sub(CONN + PATH, '', s)
    s = re.sub(r'\(\s*[;,]?\s*\)', '', s)
    s = re.sub(r'(?:[;,]\s*)+(?=[.)])', '', s)
    s = re.sub(r'(?<=[\w»”)*]) +(?=[.,;](?:\s|$))', '', s)
    return re.sub(r'[ \t]{2,}', ' ', s).strip()


# прочие пути к файлам репозитория вместе с подводкой («см. …», «через …») и адресом внутри файла (F12, §3, раздел …)
PATH = (r'`?(?:[\w-]+/)*[\w-]+\.(?:md|yaml|py)\b`?(?:,?\s*(?:§\s?[\d–, ]+|[FP]\d+(?:[–-][FP]?\d+)?|сн\. [\d–]+|раздел[а-я]* (?:«[^»]+»|[\d–]+)|'
        r'sections? (?:"[^"]+"|[\d–]+)))*(?:\s*\([^()]*\))?')
CONN = (r'\s*[;,—–]?\s*(?:(?:через|см\. также|см\.|see also|see|via|по|per|выписки|notes|пересказ|retelling|карточки|cards?|в справке|статья|article|'
        r'подробнее|more in|наш перевод:|our translation:|пер\.:)\s*)?(?:[—:]\s*)?')


def _facts(m):
    # «(стр.; через socform-facts)» → «(стр.)»: закрывающую скобку оставить, если открывающая была раньше
    t = m.group(0)
    return ')' if t.endswith(')') and '(' not in t else ''


REF_EN = [('ЧЧ', 'CC'), ('ЧБ', 'CB'), ('Мадхья', 'Madhya'), ('Антья', 'Antya'), ('Ади', 'Adi'), ('Лочан Дас', 'Lochana Dasa'), ('Лочан', 'Lochana'),
          ('Мурари', 'Murari'), ('Карнапура', 'Karnapura'), ('Джаянанда', 'Jayananda'), ('«Махакавья»', 'Mahakavya'), ('сарга', 'sarga'), ('кханда', 'khanda'),
          ('Мукундарам', 'Mukundarama'), ('«Кавиканкан Чанди»', 'Kavikankan Chandi'), ('«Шунья-пурана»', 'Shunya Purana'), ('Н. Васу', 'N. Vasu'), ('Васу', 'Vasu'),
          ('печатн. с.', 'p.'), ('изд.', 'ed.'), ('пер.', 'tr.'), ('наш перевод', 'our translation'), ('Хари-бхакти-виласа', 'Hari-bhakti-vilasa'), ('ХБВ', 'HBV'),
          ('Анубхашья', 'Anubhashya'), ('Амрита-праваха-бхашья', 'Amrita-pravaha-bhashya'), ('Миштанна-пак', 'Mishtanna-pak'), ('Пак-пранали', 'Pak-pranali'), ('Амиш', 'Amish'),
          ('Ибн Баттута', 'Ibn Battuta'), ('Бхакти-ратнакара', 'Bhakti-ratnakara'), ('БР', 'BR'), ('Према-виласа', 'Prema-vilasa'),
          ('дв.', 'couplet'), ('ст.', 'verse'), ('листы', 'ff.'), ('лист', 'f.'), ('гл.', 'ch.'), ('прим.', 'n.'), ('ок.', 'c.'), ('ч.', 'pt.'), ('т.', 'vol.'), ('в.', 'c.'),
          ('с.', 'p.'), (', ОД', ', PD'), ('ОД', 'PD'), ('санскр.', 'Sanskrit'), ('Калькутта', 'Calcutta'), (' и ', ' and '), ('«', '“'), ('»', '”')]


def ref(s, lang):
    s = clean(str(s), lang)
    if lang == 'en':
        for a, b in REF_EN:
            s = re.sub(r'(?<![А-Яа-яё])' + re.escape(a) + (r'(?![А-Яа-яё])' if a[-1].isalpha() else ''), b, s)
    return s


def refs(lst, lang):
    out = []
    for q in lst:
        s = ref(q, lang)
        if lang == 'en' and CYR.search(s):
            continue   # по-английски источник назван в примечании карточки
        if s and s not in out:
            out.append(s)
    return [linkify(html.escape(s, quote=False), lang) for s in out]


def inl(s, lang):
    return linkify(mdhtml.inline(clean(s, lang)), lang)


def plain(s, n=150):
    s = re.sub(r'<[^>]+>', '', re.sub(r'[*`]', '', s)).strip()
    s = re.sub(r'\s*\((?:(?:см\.|see)\s*)?(?:mc|hv|hp|rc)-[a-z0-9-]+(?:,\s*(?:mc|hv|hp|rc)-[a-z0-9-]+)*\)', '', s)   # в подводках ссылок нет
    if len(s) <= n:
        return s
    return s[:n].rsplit(' ', 1)[0].rstrip(' ,;:—–-(«') + '…'


QTY_EN = [('по вкусу', 'to taste'), ('1 небольшой', '1 small'), ('1 небольшая', '1 small'), ('1 средний', '1 medium'), ('1 крупное', '1 large'), ('очищенных цветков', 'cleaned blossoms'), ('мякоти', 'flesh'), ('ростков', 'shoots'),
          ('выход', 'yields'), ('чханы', 'chhana'), ('сока', 'juice'), ('горсть', 'a handful'), ('2 листа', '2 leaves'), ('1 кокос', '1 coconut'), ('2 кокоса', '2 coconuts'), ('2 щепоти', '2 pinches'), ('бутона', 'buds'),
          ('коробочки', 'pods'), ('коробочек', 'pods'), ('сухого', 'dry'), ('капли на комок', 'drops per ball'), ('свежих', 'fresh'), ('до', 'up to'), ('крупинка с рисовое зерно', 'a grain the size of a rice grain'), ('крупинка', 'a tiny grain'),
          ('несколько', 'a few'), ('сколько нужно', 'as needed'), ('в тесто', 'in the dough'), ('в сироп', 'in the syrup'), ('по', ''), ('по вкусу', 'to taste'), ('ст. л.', 'tbsp'), ('ч. л.', 'tsp'), ('щепоть', 'a pinch'), ('щепотка', 'a pinch'), ('шт.', 'pcs'), ('кг', 'kg'), ('мл', 'ml'), ('г', 'g'), ('л', 'l'), ('см', 'cm')]


def qty(s, lang):
    s = str(s)
    if lang == 'en':
        for a, b in QTY_EN:
            s = re.sub(r'(?<![А-Яа-яё])' + re.escape(a) + r'(?![А-Яа-яё])', b, s)
        if CYR.search(s):
            qty_left[s] += 1
    return s.strip()


qty_left = collections.Counter()

# ——— картинки и звуки ———
AUTHOR_EN = [('грав.', 'engr.'), ('гравёр', 'engraver'), ('батталская литография', 'Battala lithograph'), ('литограф', 'lithographer'), ('лит.', 'lith.'), ('ок.', 'c.'), ('(позднее, для облика)', '(later, for the look)'), ('(Калькутта — позднее, для облика)', '(Calcutta; later, for the look)'),
             ('по рисунку', 'after a drawing by'), ('из альбома', 'from the album'), ('рисовано в Бенгалии', 'drawn in Bengal'), ('бенгальский художник', 'Bengali artist'), ('живописец-читракар из Пури (патачитра, «карта храма»)', 'chitrakar painter of Puri (patachitra, “temple map”)'),
             ('неизв. индийский художник, XIX в.', 'unknown Indian artist, 19th c.'), ('неизвестен (подписи по-французски; вероятно, из французского издания Сольвинса «Les Hindoûs», 1808–1812, или естественно-исторической серии).', 'unknown (French captions; probably from the French edition of Solvyns, “Les Hindoûs”, 1808–1812, or a natural-history series)'),
             ('неизвестный бенгальский мастер (Калькутта, Battala lithograph).', 'unknown Bengali master (Calcutta, Battala lithograph)'), ('неизвестный индийский художник', 'unknown Indian artist'), ('литейщик', 'bronze-caster'), ('мастер-писец', 'scribe'),
             ('ориcсский', 'Orissan'), ('ориccский', 'Orissan'), ('кон. XVIII в.', 'late 18th c.'), ('писец Викрамашилы, 1119 г. (пальмовая рукопись — для облика)', 'scribe of Vikramashila, 1119 (palm-leaf manuscript, for the look)'),
             ('писец монастыря Викрамашила (Бихар); живопись — Катманду', 'scribe of Vikramashila monastery (Bihar); painting — Kathmandu'), ('резчик из Гуджарата', 'carver from Gujarat'), ('художник-патуа Калигхата', 'patua artist of Kalighat'), ('художник Калигхата', 'Kalighat artist')]



def author_en(s):
    for a, b in AUTHOR_EN:
        s = s.replace(a, b)
    if CYR.search(s):
        print('автор без перевода:', s)
    return s.rstrip('.')


def media(kind, m):
    f = os.path.join(ROOT, m['file'])
    base = re.sub(r'[^a-z0-9-]+', '-', os.path.splitext(os.path.basename(f))[0].lower())
    out = {'license': re.sub(r'\s*\(.*', '', m.get('license', '')), 'author': m.get('author', '').rstrip('.'), 'author_en': author_en(m.get('author', '')), 'url': m.get('url', '')}
    if kind == 'img':
        from PIL import Image
        big, th = os.path.join(MEDIA, base + '.webp'), os.path.join(MEDIA, base + '-s.webp')
        if '--no-media' not in sys.argv and not (os.path.exists(big) and os.path.exists(th)):
            im = Image.open(f).convert('RGB')
            a = im.copy(); a.thumbnail((1200, 1200)); a.save(big, quality=78, method=6)
            b = im.copy(); b.thumbnail((440, 440)); b.save(th, quality=74, method=6)
        if '--no-media' in sys.argv and not os.path.exists(big):
            return None
        w, h = Image.open(big).size
        out.update(src=f'assets/world/{base}.webp', s=f'assets/world/{base}-s.webp', w=w, h=h)
    else:
        mp3 = os.path.join(MEDIA, base + '.mp3')
        if '--no-media' not in sys.argv and not os.path.exists(mp3):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vn', '-t', '90', '-b:a', '96k', mp3], check=True)
        out.update(src=f'assets/world/{base}.mp3')
    return out


os.makedirs(OUT, exist_ok=True); os.makedirs(MEDIA, exist_ok=True)
for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
IMG = {x['id']: [y for y in (media('img', m) for m in x['images']) if y] for x in items}
AUD = {x['id']: [y for y in (media('snd', m) for m in x['audio']) if y] for x in items}

# ——— карточка → лилы сайта и обратно ———
item_ev, ev_items = {}, collections.defaultdict(list)
for x in items:
    e = []
    for l in x['lilas']:
        k = lila_ev.get(l) or l
        if k in site_ev and k not in e:
            e.append(k)
    item_ev[x['id']] = e
for x in sorted(items, key=lambda x: (len(item_ev[x['id']]), x['id'])):   # сначала то, что относится именно к этой лиле
    for e in item_ev[x['id']]:
        ev_items[e].append(x['id'])
ev_hist = collections.defaultdict(list)
for h in events:
    for e in dict.fromkeys((h.get('lila_links') or []) + (h.get('lila_events') or [])):
        if e in site_ev:
            ev_hist[e].append(h['id'])
art_items = {a['slug']: [LINK[i][0].split('/')[1] for i in a['items'] if i in LINK] for a in articles}
ev_arts = {}
for e, ids in ev_items.items():
    c = collections.Counter({s: sum(1 / max(1, len(item_ev[i])) for i in ids if i in v) for s, v in art_items.items()})
    top = [s for s, n in c.most_common(3) if n > 0]
    if top:
        ev_arts[e] = top
pt_of = {t: x['slug'] for x in portraits for t in PORTRAITS[x['slug']]}
ev_pts = {}
for ep in timeline['episodes']:
    for e in ep['events']:
        l = list(dict.fromkeys(pt_of[t] for t in e.get('persons') or [] if t in pt_of))
        if l:
            ev_pts[e['id']] = l
dump('links', {'things': ev_items, 'history': ev_hist, 'articles': ev_arts, 'portraits': ev_pts, 'people': pt_of, 'full': {**{e: s for e, s in ALSO.items() if any(x['slug'] == s for x in contexts)}, **{x['event']: x['slug'] for x in contexts}}})

RUBRICS = ['home', 'kitchen', 'dress', 'town', 'rites', 'nature', 'travel', 'puri', 'music']
KITCHEN_LEVEL = {'hagiography', 'epoch', 'later-reconstruction'}
recipe_by_card = collections.defaultdict(list)
for r in recipes:
    recipe_by_card[LINK[r['card']][0].split('/')[1] if r['card'] in LINK else r['card']].append(r['id'])
item_arts = collections.defaultdict(list)
for s, v in art_items.items():
    for i in v:
        if s not in item_arts[i]:
            item_arts[i].append(s)

# ——— правители по годам: таблица history/rulers.md, §1 ———
POWERS = [('bengal', 'Бенгалия (Гауда)', 'Bengal (Gauda)'), ('orissa', 'Орисса', 'Orissa'), ('vijayanagara', 'Виджаянагара', 'Vijayanagara'), ('delhi', 'Дели — Агра', 'Delhi — Agra'),
          ('bijapur', 'Биджапур', 'Bijapur'), ('ahmadnagar', 'Ахмаднагар', 'Ahmadnagar'), ('goa', 'Гоа (португальцы)', 'Goa (the Portuguese)')]
R_EN = {'Фатх-шах': 'Fath Shah', 'Барбак (Султан-шахзада)': 'Barbak (Sultan-Shahzada)', 'Сайф-ад-дин Фируз': 'Saif-ud-din Firuz', 'Махмуд-шах III': 'Mahmud Shah III', 'Махмуд-шах II': 'Mahmud Shah II',
        'Музаффар-шах (хабши)': 'Muzaffar Shah (Habshi)', 'Хусейн-шах': 'Husain Shah', 'Нусрат-шах': 'Nusrat Shah', 'Фируз-шах III': 'Firuz Shah III', 'Пурушоттама': 'Purushottama', 'Пратапарудра': 'Prataparudra',
        'Салува Нарасимха': 'Saluva Narasimha', 'Нараса Наяк (регент)': 'Narasa Nayaka (regent)', 'Вира Нарасимха': 'Vira Narasimha', 'Кришнадева Рая': 'Krishnadeva Raya', 'Ачьюта Рая': 'Achyuta Raya',
        'Бахлул Лоди': 'Bahlul Lodi', 'Сикандар Лоди': 'Sikandar Lodi', 'Ибрахим Лоди': 'Ibrahim Lodi', 'Бабур': 'Babur', 'Хумаюн': 'Humayun', 'Бахмани (Махмуд II)': 'Bahmani (Mahmud II)', 'Юсуф Адил-шах': 'Yusuf Adil Shah',
        'Исмаил Адил-шах': 'Ismail Adil Shah', 'Ахмад Низам-шах': 'Ahmad Nizam Shah', 'Бурхан Низам-шах I': 'Burhan Nizam Shah I', 'флоты без губернатора': 'fleets, no governor yet', 'Алмейда': 'Almeida', 'Албукерки': 'Albuquerque',
        'Лопу Соариш': 'Lopo Soares', 'Сикейра': 'Sequeira', 'Д. де Менезеш': 'D. de Menezes', 'Васко да Гама': 'Vasco da Gama', 'Э. де Менезеш': 'H. de Menezes', 'Лопу Ваш де Сампайю': 'Lopo Vaz de Sampaio', 'Нуну да Кунья': 'Nuno da Cunha', '—': '—',
        'Навадвипа': 'Navadvipa', 'Гая': 'Gaya', 'санньяса': 'sannyasa', 'Пури': 'Puri', 'Юг': 'the South', 'Гауда (Рамакели)': 'Gauda (Ramakeli)', 'Вриндаван': 'Vrindavana', 'Праяга': 'Prayaga', 'Каши': 'Kashi', 'сокрытие': 'disappearance'}


def cell(s, lang):
    parts = re.split(r'(\s*(?:→|;|,)\s*)', s.strip())
    return ''.join(p if i % 2 or lang == 'ru' else R_EN[p] for i, p in enumerate(parts))


rulers, sec = {}, open(os.path.join(ROOT, 'material-culture/history/rulers.md'), encoding='utf-8').read().split('## 2.')[0]
for ln in sec.split('\n'):
    m = re.match(r'^\| (\d{4}) \|', ln)
    if m:
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        rulers[int(m.group(1))] = c
assert sorted(rulers) == list(range(1486, 1535)), sorted(rulers)

FEAST_NOTE = {}
MONTHS = {'ru': 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split(),
          'en': 'January February March April May June July August September October November December'.split()}


def ymd(s, lang, year=False):
    y, m, d = s[:10].split('-')
    r = f'{int(d)} {MONTHS[lang][int(m) - 1]}'
    return r + (f' {int(y)}' if year else '')


def hdate(d, lang):
    y = str(d['year'])
    if d.get('precision') == 'range' and d.get('to'):
        to = str(d['to'].get('year') if isinstance(d['to'], dict) else d['to'])[:4]
        return y if to == y else f'{y}–{to}'
    if d.get('precision') == 'circa':
        return ('ок. ' if lang == 'ru' else 'c. ') + y
    if d.get('month') and d.get('day'):
        return f'{d["day"]} {MONTHS[lang][d["month"] - 1]} {y}'
    return y


def tag_name(tag, lang):
    p = site_persons.get(tag) or site_places.get(tag)
    return ((p.get('name_en') if lang == 'en' else None) or p['name']) if p else None


HP_BY = {}
for p in persons:
    HP_BY['hp:' + p['id']] = p
    if p.get('same_as'):
        HP_BY[p['same_as']] = p

ECL_T = {'total': ('полное', 'total'), 'partial': ('частное', 'partial'), 'penumbral': ('полутеневое', 'penumbral'), 'annular': ('кольцеобразное', 'annular'), 'hybrid': ('гибридное', 'hybrid')}
WD = dict(zip('понедельник вторник среда четверг пятница суббота воскресенье'.split(), 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()))
ecl_core = [x for x in eclipses if x['core'] and x['visible']]

TEXTS = [('chandi-mangal', f, os.path.join(ROOT, 'material-culture/primary/chandimangal', f)) for f in
         ('01-kitchen.md', '02-market.md', '03-baromasya.md', '04-city.md', '05-voyage.md', '06-rites.md', '07-intro.md')] + \
        [('shunya-purana', '01-rice.md', os.path.join(ROOT, 'material-culture/primary/shunya-purana/01-rice.md'))]
T_TITLE = {'01-kitchen.md': ('Кухня и трапезы', 'Kitchen and meals'), '02-market.md': ('Рынок, деньги, цены', 'Market, money, prices'), '03-baromasya.md': ('Двенадцать месяцев бедной жены', 'The twelve months of a poor wife'),
           '04-city.md': ('Новый город и его ремёсла', 'The new town and its crafts'), '05-voyage.md': ('Плавание купца по Ганге и к морю', 'A merchant’s voyage down the Ganga to the sea'),
           '06-rites.md': ('Свадьба и домашние обряды', 'Wedding and household rites'), '07-intro.md': ('Поклон Шри Чайтанье и бегство поэта', 'Homage to Sri Chaitanya and the poet’s flight'), '01-rice.md': ('Пахота и рождение риса', 'Ploughing and the birth of rice')}


def split_langs(md, lang):
    """Двуязычный перевод: абзац = русские строки, затем *английские* курсивом; заголовки «рус / eng»."""
    out, fn = [], []
    blocks = re.split(r'\n\s*\n', md.split('\n---\n', 1)[1] if '\n---\n' in md else md)
    for b in blocks:
        lines = b.strip().split('\n')
        if not lines[0]:
            continue
        if lines[0].startswith('[^'):
            continue   # рабочие сноски двуязычны и служебны — не переносим
        if lines[0].startswith('#'):
            lv, t = lines[0].split(' ', 1)
            page = re.search(r'\((?:с|pp?)\.[^)]*\)\s*$', t)
            two = t.split(' / ')
            t = two[-1] if lang == 'en' and len(two) > 1 else two[0]
            if lang == 'ru' and page and not re.search(r'\(с\.', t):
                t += ' ' + page.group(0).replace('pp.', 'с.').replace('p.', 'с.')
            if lang == 'en':
                t = re.sub(r'\(с\.', '(p.', t)
            out.append(lv + ' ' + t)
            continue
        i = next((i for i, x in enumerate(lines) if x.startswith('*') and not x.startswith('**') and len(CYR.findall(x)) < 4), None)
        ru, en = (lines, []) if i is None else (lines[:i], lines[i:])
        num = re.match(r'^\*\*с\. ([\d.–-]+)\*\*\s*', ru[0]) if ru else None
        if lang == 'ru':
            txt = ' '.join(ru)
        else:
            txt = ' '.join(en).strip()
            if not txt or (CYR.search(txt) and len(CYR.findall(txt)) > 12):
                continue
            txt = re.sub(r'^\*|\*$', '', txt)
            if num:
                txt = f'**p. {num.group(1)}** ' + txt
        out.append(re.sub(r'\[\^[^\]]+\]', '', txt))
    return '\n\n'.join(out)


for lang in LANGS:
    ru = lang == 'ru'
    g = lambda o: o[lang] if isinstance(o, dict) else o  # noqa: E731
    # предметы и явления — по рубрикам
    idx_items, by = [], collections.defaultdict(dict)
    for x in items:
        i = x['id']
        img = IMG[i]
        rec = {'id': i, 'r': x['rubric'], 't': re.sub(r'\*', '', g(x['title'])), 'p': plain(g(x['text']), 130)}
        if img: rec['i'] = img[0]['s']
        if x['kind'] == 'highlight': rec['h'] = 1
        if AUD[i]: rec['a'] = 1
        idx_items.append(rec)
        by[x['rubric']][i] = {
            't': rec['t'], 'html': ''.join(f'<p>{inl(p, lang)}</p>' for p in re.split(r'\n\s*\n', g(x['text']))),
            'ev': x['evidence']['level'], 'note': inl((x['evidence'].get('note') or {}).get(lang) or '', lang),
            'refs': refs(x['hagiography'], lang), 'src': refs(x['sources'], lang),
            'lilas': item_ev[i], 'see': [LINK[s][0].split('/')[1] for s in x['see'] if s in LINK],
            'img': img, 'aud': AUD[i], 'arts': item_arts[i], 'rec': recipe_by_card[i]}
    for r, d in by.items():
        dump(f'things-{r}.{lang}', d)
    # статьи
    idx_art, used = [], set()
    for a in articles:
        md = clean_md = a['markdown'][lang]
        md = '\n'.join(clean(l, lang) if not l.startswith('    ') else '    ' + clean(l, lang) for l in clean_md.split('\n'))
        title, h = mdhtml.render(md, lang=lang)
        first = re.search(r'^\*([^*].*?)\*\s*$', re.sub(r'<!--.*?-->', '', a['markdown'][lang], flags=re.S), re.S | re.M)
        lead = re.sub(r'\s+', ' ', first.group(1)) if first else plain(re.sub(r'<[^>]+>', ' ', re.sub(r'<sup.*?</sup>', '', h)), 200)
        cards = art_items[a['slug']]
        pics = [m['s'] for c in cards for m in IMG.get(c, [])]
        im = next((x for x in pics if x not in used), None)   # одна картинка — одной статье
        used.add(im)
        idx_art.append({'s': a['slug'], 't': a['title'][lang], 'p': plain(lead, 260), 'n': round(len(re.sub('<[^>]+>', '', h)) / (1100 if ru else 1200)), **({'i': im} if im else {})})
        figs = []
        for c in cards:
            for m in IMG.get(c, [])[:1]:
                if len(figs) < 3 and m['src'] not in [f['src'] for f in figs]:
                    figs.append({**m, 'card': c})
        dump(f'article-{a["slug"]}.{lang}', {'t': title or a['title'][lang], 'html': linkify(h, lang), 'things': cards, 'img': figs})
    # портреты и разборы лил
    idx_pts, idx_lc = [], []
    for kind, idx, xs in (('portrait', idx_pts, portraits), ('lila', idx_lc, contexts)):
        for x in xs:
            md = '\n'.join(clean(l, lang) for l in x['markdown'][lang].split('\n'))
            title, h = mdhtml.render(md, lang=lang)
            lead = re.sub(r'\s+', ' ', re.search(r'(?sm)^\*([^*].*?)\*\s*$', x['markdown'][lang]).group(1))
            idx.append({'s': x['slug'], 't': x['title'][lang], 'p': plain(lead, 260), 'n': round(len(re.sub('<[^>]+>', '', h)) / (1100 if ru else 1200))})
            dump(f'{kind}-{x["slug"]}.{lang}', {'t': title or x['title'][lang], 'html': linkify(h, lang), 'tags': [[tag_name(i, lang), i] for i in x['ids'] if i[0] == '@' and tag_name(i, lang)],
                                                'things': [LINK[i][0].split('/')[1] for i in x['ids'] if i.startswith('mc-') and i in LINK], 'hist': [i for i in x['ids'] if i[:3] in ('hv-', 'hp-') and i in LINK],
                                                **({'ev': x['event']} if kind == 'lila' else {})})
    # история
    hv, hp = {}, {}
    for e in events:
        who = []
        for p in e['persons']:
            q = HP_BY.get(p) or HP_BY.get('hp:' + p) or next((y for y in persons if y['id'] == p), None)
            nm = tag_name(p, lang) or (q and q[lang].split(' (')[0])
            if nm: who.append([nm, ('history/' + q['id']) if q else ('@' + p[1:] if p in site_persons else '')])
        where = [[tag_name(p, lang), p] for p in e['places'] if tag_name(p, lang)]
        hv[e['id']] = {'y': e['date']['year'], 'd': hdate(e['date'], lang), 'l': e['layer'], 'k': e['kind'], 'g': e['region'] if isinstance(e['region'], list) else [e['region']],
                       't': re.sub(r'\*', '', g(e['title'])), 'html': f'<p>{inl(g(e["text"]), lang)}</p>', 'disp': inl(g(e['disputed']), lang) if e.get('disputed') else '',
                       'src': refs(e['sources'], lang) or refs(e['sources'], 'ru'), 'refs': refs(e['hagiography'], lang), 'lilas': [x for x in dict.fromkeys((e.get('lila_links') or []) + e['lila_events']) if x in site_ev],
                       'who': who, 'where': where, 'see': [LINK[s][0].split('/')[1] for s in e['items'] if s in LINK]}
        if hv[e['id']]['y'] and isinstance(e['date'].get('to'), (int, dict, str)):
            to = e['date']['to']; hv[e['id']]['to'] = int(str(to.get('year') if isinstance(to, dict) else to)[:4])
    for p in persons:
        life = p['life'] or ''
        if not ru:
            for a, b in (('около 8 месяцев', 'about 8 months'), ('около трёх месяцев', 'about three months'), ('последнего десятилетия XVI — второго десятилетия XVII в\\.', 'the 1590s–1610s'), ('в последней четверти XV в\\.', 'in the last quarter of the 15th c.'), ('монеты наследника с 1515', 'coins as heir from 1515'),
                         ('погиб при Панипате', 'killed at Panipat'), ('на службе в Гауде до 1514', 'served at Gauda until 1514'), ('по преданию', 'by tradition'), ('по Уэсткотту', 'after Westcott'), ('легендарный основатель', 'legendary founder'), ('VII–VIII в\\.', '7th–8th c.'), ('губернатор [Пп]ортугальской Индии', 'governor of Portuguese India'),
                         ('в Малакке', 'at Malacca'), ('на Востоке', 'in the East'), ('в Бенгалии', 'in Bengal'), ('в Виджаянагаре', 'at Vijayanagara'), ('падишах Индостана', 'padishah of Hindustan'), ('падишах', 'padishah'), ('с 1556', 'from 1556'), ('поэма', 'poem'), ('встреча с Господом', 'met the Lord'), ('набег на Пури', 'raid on Puri'), ('надпись', 'inscription'),
                         ('казнён', 'executed'), ('убит в', 'killed in'), ('убит', 'killed'), ('низложен', 'deposed'), ('наместник Чакарии', 'governor of Chakaria'), ('правил Ориссой', 'ruled Orissa'), ('правил Араканом', 'ruled Arakan'), ('правил Ахмаднагаром', 'ruled Ahmadnagar'), ('правил Бенгалией', 'ruled Bengal'), ('правил Биджапуром', 'ruled Bijapur'), ('правил Дели', 'ruled Delhi'), ('правил Меваром', 'ruled Mewar'),
                         ('в Голконде', 'at Golconda'), ('в Джаунпуре', 'at Jaunpur'), ('в Трипуре', 'in Tripura'), ('царевич при Сухунгмунге', 'prince under Suhungmung'), ('царь ахомов', 'king of the Ahoms'), ('23 января 1565', '23 January 1565'), ('кон\\. XV – XVI в\\.', 'late 15th–16th c.'), ('кон\\. XV — нач\\. XVI в\\.', 'late 15th–early 16th c.'), ('кон\\. XV — сер\\. XVI в\\.', 'late 15th–mid-16th c.'),
                         ('кон\\.', 'late'), ('сер\\.', 'mid-'), ('нач\\.', 'early'), ('XVII в\\.', '17th c.'), ('XVI в\\.', '16th c.'), ('XV в\\.', '15th c.'), ('1490-х', 'the 1490s'), ('правил(?:а|и)?', 'ruled'), ('ок\\.', 'c.'), ('ум\\.', 'd.'), ('род\\.', 'b.'), ('до', 'until'), ('после', 'after'), ('с', 'from'), ('и', 'and'), ('г\\.', ''), ('гг\\.', ''), ('в\\.', 'c.'), ('нач\\.', 'early'), ('упом\\.', 'mentioned'), ('упомянут', 'mentioned'), ('регент', 'regent'), ('жил', 'lived'), ('возможно', 'perhaps')):
                life = re.sub(rf'(?<![А-Яа-яё]){a}(?![А-Яа-яё])', b, life)
            if CYR.search(life): print('годы без перевода:', life); life = ''
        hp[p['id']] = {'t': p[lang], 'l': p['layer'], 'life': life, 'role': g(p['role']), 'html': f'<p>{inl(g(p["summary"]), lang)}</p>', 'src': refs(p['sources'], lang) or refs(p['sources'], 'ru'), 'ev': [x for x in p['events'] if x in hv],
                       **({'tag': p['same_as']} if p.get('same_as') in site_persons else {}), **({'pt': PT_HP[p['id']]} if p['id'] in PT_HP else {})}
    dump(f'history.{lang}', {'events': hv, 'persons': hp})
    # годы: где Господь, кто правил, праздники, затмения
    years = {}
    for y, c in rulers.items():
        prev = rulers.get(y - 1)
        years[y] = {'at': cell(c[1].replace('**', ''), lang), 'r': [[cell(x.replace('**', ''), lang), int('**' in x)] for x in c[2:]],
                    'f': [[(f['date_julian']), f['feast'], f['ru' if ru else 'en'], ymd(f['date_julian'], lang), f['weekday_ru' if ru else 'weekday_en']] for f in calendar['feasts'] if f['year'] == y],
                    'm': [a['month_ru'] if ru else a['month'] for a in calendar['adhika_months'] if a['start_julian'].startswith(str(y))]}
        years[y]['e'] = []
        for e in ecl_core:
            if not e['local_date_navadvipa'].startswith(str(y)):
                continue
            n = e['local']['navadvipa']; ct = n.get('contacts_lmt') or {}
            seen = n.get('visible_umbral_lmt') or n.get('visible_penumbral_lmt') or []
            years[y]['e'].append({'k': e['kind'], 't': ECL_T.get(e['type'], (e['type'],) * 2)[0 if ru else 1], 'd': ymd(e['local_date_navadvipa'], lang), 'max': (ct.get('max') or '')[-5:], 'seen': seen[0] if seen and len(seen[0]) == 2 else None,
                                  'st': n['status'], 'hv': e.get('history_event') or '', 'lilas': [x for x in (e.get('lila_events') or []) if x in site_ev]})
    dump(f'years.{lang}', {'powers': [p[1 if ru else 2] for p in POWERS], 'years': years})
    # кухня
    rc = {}
    for r in recipes:
        def lst(o):
            v = o.get(lang) if isinstance(o, dict) else o
            return v if isinstance(v, list) else [v] if v else []
        rc[r['id']] = {'t': re.sub(r'\*', '', g(r['title'])), 'served': [[ref(s['ref'], lang), inl(g(s), lang)] for s in r['served']], 'from': inl(g(r['from_hagiography']), lang),
                       'ing': [[inl(q[lang], lang), qty(q.get('qty') or '', lang)] for q in r['ingredients']],
                       'how': [inl(s, lang) for s in lst(r['method'])], 'src': inl(r['source_of_method'], lang) if ru else '', 'ours': inl(g(r['method_ours']), lang) if r.get('method_ours') else '',
                       'offer': inl(g(r['offering']), lang) if r.get('offering') else '', 'notes': inl(g(r['notes']), lang) if r.get('notes') else '', 'card': LINK[r['card']][0].split('/')[1] if r['card'] in LINK else ''}
        im = IMG.get(rc[r['id']]['card'])
        if im: rc[r['id']]['i'] = im[0]
    dump(f'kitchen.{lang}', rc)
    # свидетельства эпохи
    idx_txt = []
    for book, f, path in TEXTS:
        md = clean(split_langs(open(path, encoding='utf-8').read(), lang).replace('\n\n', '\x02'), lang).replace('\x02', '\n\n')
        _, h = mdhtml.render(md, lang=lang)
        slug = f'{book}-{re.sub(r"^[0-9]+-|[.]md$", "", f)}'
        idx_txt.append({'s': slug, 'b': book, 't': T_TITLE[f][0 if ru else 1]})
        dump(f'text-{slug}.{lang}', {'t': T_TITLE[f][0 if ru else 1], 'b': book, 'html': linkify(h, lang)})
    dump(f'index.{lang}', {'things': idx_items, 'rubrics': [[r, next(g(x['rubric_title']) for x in items if x['rubric'] == r)] for r in RUBRICS], 'articles': idx_art, 'portraits': idx_pts, 'lilas': idx_lc, 'texts': idx_txt,
                           'n': {'things': len(items), 'articles': len(articles), 'portraits': len(portraits), 'lila': sum(e['layer'] == 'lila' for e in events), 'context': sum(e['layer'] == 'context' for e in events), 'persons': len(persons), 'kitchen': len(recipes)}})
assert set(x['rubric'] for x in items) == set(RUBRICS)
dump('units', units)
if qty_left:
    print('количества без перевода:', dict(qty_left))
if missing:
    print('нет цели для ссылок:', dict(missing))
tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print(f'{len(os.listdir(OUT))} файлов данных, {tot / 1e6:.1f} МБ; медиа {sum(os.path.getsize(os.path.join(MEDIA, f)) for f in os.listdir(MEDIA)) / 1e6:.1f} МБ; лил с окружением — {len(ev_items)}')
if leaks:
    sys.exit('служебные ссылки в: ' + ', '.join(leaks))
