"""Проверка портретов: сноски определены/использованы и совпадают в ru и en, id и slug существуют,
цитаты (блоки «>» и строки в кавычках) находятся в наших переводах. Запуск: python3 check_portraits.py [-q]"""
import re, os, glob, json, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
j = lambda *a: os.path.join(R, *a)
rd = lambda p: open(p, encoding='utf-8').read()

ids = {p['id'] for p in json.load(open(j('lila-db/export/persons.json'), encoding='utf-8'))}
hist = set(re.findall(r'id: ((?:hp|hv)-[\w-]+)', rd(j('material-culture/history/persons.yaml')) + rd(j('material-culture/history/events.yaml'))))
cards = set()
for f in glob.glob(j('material-culture/items/*.yaml')): cards |= set(re.findall(r'id: (mc-[\w-]+)', rd(f)))
slugs = {os.path.basename(f)[:-6] for f in glob.glob(j('material-culture/articles/*.ru.md')) + glob.glob(D + '/*.ru.md') + glob.glob(j('material-culture/lila-context/*.ru.md'))}

def norm(s):
    s = re.sub(r'\[\^[^\]]+\]', '', s).lower().replace('ё', 'е')
    s = s.replace('r̥', 'ri').replace('ṛ', 'ri').replace('ṣ', 's').replace('ś', 's').replace('ṁ', 'm').replace('ṅ', 'n').replace('ñ', 'n')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c) or c == '\u0306').replace('sh', 's').replace('ch', 'c')
    return ' '.join(re.findall(r'[a-zа-я0-9й]+', unicodedata.normalize('NFC', s)))

def corpus(lang):
    fs = (glob.glob(j('chaitanya-bhagavata/ed/*.md')) + glob.glob(j('chaitanya-charitamrita/ed/vcd-rev/*.md')) + glob.glob(j('chaitanya-charitamrita/ed/ru/*.md'))
          if lang == 'ru' else glob.glob(j('chaitanya-charitamrita/ed/en-rev/*.md')) + glob.glob(j('chaitanya-charitamrita/ed/en/*.md')))
    for d in ('jayananda', 'lochana', 'murari-gupta', 'bhakti-ratnakara', 'karnapura-mahakavya', 'chaitanya-chandrodaya', 'prema-vilasa',
              'gaura-krishnodaya', 'jagannatha-vallabha', 'sarvabhauma-shataka', 'prema-vivarta', 'oriya-pilot', 'divakara-jagannatha-charitamrita',
              'padas', 'stotras', 'vaishnava-lilamrita', 'advaita-prakash', 'gaura-ganoddesha', 'chaitanya-chandramrita'):
        fs += glob.glob(j(d, lang, '**/*.md'), recursive=True) + glob.glob(j(d, f'*-{lang}.md'))
    # строки-стихи склеиваем, строки оригинала (бенг./транслит) и номера стихов выбрасываем
    out = []
    for f in fs:
        t = re.sub(r'^[>\s]*(\*\*[\d–\- ,]+\.?\*\*|\([\d–\- ,]+\))', ' ', rd(f), flags=re.M)
        out.append(norm(t))
    return ' '.join(out)

bad = 0
C = {l: corpus(l) for l in ('ru', 'en')}
for ru in sorted(glob.glob(D + '/*.ru.md')):
    n = os.path.basename(ru)[:-6]; T = {'ru': rd(ru), 'en': rd(ru[:-6] + '.en.md')}
    F = {}
    for l, t in T.items():
        body = re.sub(r'^\[\^\w+\]:.*$', '', t, flags=re.M)
        used = re.findall(r'\[\^(\w+)\]', body); defs = re.findall(r'^\[\^(\w+)\]:', t, flags=re.M); F[l] = defs
        if set(used) != set(defs) or len(defs) != len(set(defs)): bad += 1; print(n, l, 'сноски:', set(used) ^ set(defs))
        first = list(dict.fromkeys(used))
        if first != sorted(first, key=int): print(n, l, 'порядок сносок:', first)
        for i in re.findall(r'(?<![\w/])@[\w-]+', t):
            if i not in ids: bad += 1; print(n, l, 'нет лица', i)
        for i in re.findall(r'\b(?:hp|hv|mc)-[\w-]+', t):
            if i not in hist | cards: bad += 1; print(n, l, 'нет id', i)
        for i in re.findall(r'`([a-z][\w-]+)`', t):
            if not i.startswith(('mc-', 'hv-', 'hp-')) and i not in slugs: bad += 1; print(n, l, 'нет slug', i)
        txt = re.sub(r'<!--.*?-->', '', t, flags=re.S)
        words = len(re.findall(r'\w+', re.sub(r'^\[\^\w+\]:.*$', '', txt, flags=re.M)))
        q = [' '.join(x.lstrip('> ') for x in b.split('\n')) for b in re.findall(r'(?:^>.*\n?)+', t, flags=re.M)]
        q = [y for x in q for y in re.split(r'  +|\s*<br>\s*', x) if y.strip()]
        body1 = re.sub(r'(?:^>.*\n?)+', '', body, flags=re.M)
        if l == 'ru': q += re.findall(r'«([^»]{25,})»', body1.replace('\n', ' '))
        else: q += [x for par in re.split(r'\n\s*\n|\n- ', body1) for x in re.split(r'["“”]', par.replace('\n', ' '))[1::2] if len(x) >= 25]
        miss = [x for x in q if not all(norm(p) in C[l] for p in re.split(r'(?<=[.?!…])\s+|…|\.\.\.', x))]
        print(f'{n} {l}: слов {words}, цитат {len(q)}, не найдено дословно {len(miss)}')
        if '-q' not in sys.argv:
            for m in miss: print('    ?', m[:160])
    if F['ru'] != F['en']: bad += 1; print(n, 'сноски ru/en различаются')
    tail = lambda t: re.findall(r'^(?:Лица и карточки|People and cards): ((?:.+\n)+)', t, flags=re.M)
    a, b = tail(T['ru']), tail(T['en'])
    if not a or not b or a[0].split() != b[0].split(): bad += 1; print(n, 'карточки ru/en различаются')
print('ошибок:', bad)
