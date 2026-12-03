# Промпты для GPT и таблица хода работ из карточек персонажей.
# python3 game/art/tools/make_prompts.py            — собрать game/art/prompts/*.md и game/art/TRACKER.md
# python3 game/art/tools/make_prompts.py --check    — только проверить карточки (формат и похожесть)
# Формат карточек — game/art/CARD-SCHEMA.md.
import collections, glob, os, re, sys
import yaml

ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
GROUPS = ['lord', 'pancha-tattva', 'family', 'associate', 'celestial', 'npc']
RENDER = {'3d', 'portrait', 'painting'}
SHAPES = {'oval', 'round', 'long', 'square', 'heart', 'diamond', 'broad'}
GROUP_RU = {'lord': 'Господь', 'pancha-tattva': 'Панча-таттва', 'family': 'Семья', 'associate': 'Спутники и современники',
            'celestial': 'Небожители и пролог', 'npc': 'Жители мира (NPC)'}


def load():
    cards, errs = [], []
    for f in sorted(glob.glob(os.path.join(ART, 'cast', '*.yaml'))):
        try:
            data = yaml.safe_load(open(f, encoding='utf-8')) or []
        except yaml.YAMLError as e:
            errs.append(f'{os.path.basename(f)}: YAML: {e}'); continue
        for c in data:
            c['_file'] = os.path.basename(f); cards.append(c)
    return cards, errs


def check(cards):
    errs, warn = [], []
    ids = collections.Counter(c.get('id') for c in cards)
    for i, n in ids.items():
        if n > 1: errs.append(f'повтор id {i}')
    looks = collections.defaultdict(list); pal = collections.defaultdict(list)
    for c in cards:
        w = f"{c['_file']}:{c.get('id')}"
        for k in ('id', 'name', 'group', 'render', 'variants'):
            if not c.get(k): errs.append(f'{w}: нет поля {k}')
        if c.get('group') not in GROUPS: errs.append(f'{w}: группа {c.get("group")}')
        if c.get('render') not in RENDER: errs.append(f'{w}: render {c.get("render")}')
        if not re.fullmatch(r'[a-z0-9-]+', str(c.get('id', ''))): errs.append(f'{w}: id не латиницей')
        for v in c.get('variants') or []:
            vw = f"{w}/{v.get('key')}"
            for k in ('key', 'look_en', 'dress_en'):
                if not v.get(k): errs.append(f'{vw}: нет {k}')
            if re.search(r'[А-Яа-яЁё]', ' '.join(str(v.get(k, '')) for k in v if k.endswith('_en'))):
                errs.append(f'{vw}: кириллица в *_en')
            fc = v.get('face') or {}
            if c.get('render') != 'painting' and c.get('group') != 'celestial':
                if fc.get('shape') not in SHAPES: warn.append(f'{vw}: face.shape {fc.get("shape")}')
            age = v.get('age')
            band = 'child' if isinstance(age, int) and age < 13 else 'young' if isinstance(age, int) and age < 30 else \
                   'mid' if isinstance(age, int) and age < 55 else 'old' if isinstance(age, int) else str(age)
            key = (c.get('social'), band, fc.get('shape'), str(fc.get('skin')), fc.get('build'))
            if c.get('group') != 'npc': looks[key].append(vw)
            for p in v.get('palette') or []:
                pal[str(p).split()[0].lower()].append(vw)
    for k, vs in looks.items():
        if len(vs) > 1: warn.append(f'похожие облики {k}: ' + ', '.join(vs))
    return errs, warn


def fname(c, v, kind):
    vs = c['variants']
    return f"{kind}_{c['id']}" + (f"_{v['key']}" if len(vs) > 1 else '') + '.png'


def desc(c, v):
    fc = v.get('face') or {}
    face = ', '.join(x for x in [f"{fc['shape']} face" if fc.get('shape') else '',
                                 f"skin tone {fc['skin']} of 6 (1 light wheat, 6 dark brown)" if isinstance(fc.get('skin'), int) else
                                 (f"{fc['skin']} complexion" if fc.get('skin') else ''),
                                 f"{fc['build']} build" if fc.get('build') else '', fc.get('hair', '')] if x)
    age = v.get('age'); age = (f'about {age} year old' if age == 1 else f'about {age} years old') if isinstance(age, int) else (age or '')
    parts = [f"{c['name']['en']}" + (f' ({v["key"]})' if len(c['variants']) > 1 else '') + (f', {age}' if age else '') + '.',
             v.get('look_en', ''), face and f'Face and body: {face}.', v.get('dress_en') and f"Clothing: {v['dress_en']}",
             v.get('marks_en') and f"Marks and ornaments: {v['marks_en']}", v.get('props_en') and f"Props: {v['props_en']}",
             v.get('expression_en') and f"Expression: {v['expression_en']}",
             v.get('palette') and 'Colours: ' + '; '.join(str(p) for p in v['palette']) + '.',
             c.get('avoid_en') and f"Avoid: {c['avoid_en']}"]
    return ' '.join(p if p.endswith(('.', '!', '?')) else p + '.' for p in (x.strip() for x in parts if x and x.strip()))


def prompts(c, v):
    d = desc(c, v); out = []
    if c['render'] == 'painting':
        out.append(('painting', 'Painting in the style of a Bengali and Rajput devotional miniature, rich mineral colours, gold leaf, '
                    'luminous, landscape 16:9. ' + d + (' Scene: ' + v['scene_en'] if v.get('scene_en') else '')))
        return out
    out.append(('portrait', 'Portrait (3:4): ' + d))
    if c['render'] == '3d':
        pose = v.get('pose_en') or 'neutral A-pose, arms slightly away from the body'
        out.append(('sheet', f"Now the character sheet of the same person (16:9): front, side and back views, full body, {pose}, "
                             'barefoot unless stated, plain light grey background, same face and clothes as the portrait.'))
    return out


def build(cards):
    by = collections.defaultdict(list)
    for c in cards: by[c['_file'][:-5]].append(c)
    os.makedirs(os.path.join(ART, 'prompts'), exist_ok=True)
    rows = []
    for g, cs in by.items():
        cs.sort(key=lambda c: (c.get('priority', 2), c['_order']))
        lines = [f'# Промпты GPT — {g}\n', 'Сначала в Проект ChatGPT вставлены инструкции из `game/art/STYLE-GPT.md`. '
                 'Один персонаж — один чат: вставить блоки по порядку, дождаться картинки, сохранить под указанным именем.\n']
        for c in cs:
            lines.append(f"\n## {c['name']['ru']} — {c['name']['en']}  \n`{c['id']}` · {c.get('render')} · приоритет {c.get('priority', 2)}"
                         + (f" · с {c['first_lila']}" if c.get('first_lila') else ''))
            if c.get('notes_ru'): lines.append(f"\n{c['notes_ru'].strip()}")
            for v in c['variants']:
                if len(c['variants']) > 1: lines.append(f"\n**{v['key']}** — {v.get('when', '')}")
                for kind, text in prompts(c, v):
                    fn = fname(c, v, kind)
                    lines.append(f'\n`{fn}`\n```text\n{text}\n```')
                    rows.append((GROUP_RU.get(c['group'], c['group']), c['name']['ru'], v['key'], kind, fn, c.get('priority', 2)))
        open(os.path.join(ART, 'prompts', f'{g}.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    rows.sort(key=lambda r: (r[5], r[0]))
    t = ['# Ход работ: картинки GPT → модели\n', 'Отмечать `x` по мере готовности. Картинки класть в `game/ref/` под указанным именем.\n',
         '| ✓ | Приоритет | Группа | Персонаж | Облик | Что | Файл |', '|---|---|---|---|---|---|---|']
    for g, n, k, kind, fn, p in rows: t.append(f'| [ ] | {p} | {g} | {n} | {k} | {kind} | `{fn}` |')
    open(os.path.join(ART, 'TRACKER.md'), 'w', encoding='utf-8').write('\n'.join(t) + '\n')
    return len(rows)


if __name__ == '__main__':
    cards, errs = load()
    for i, c in enumerate(cards): c['_order'] = i
    e2, warn = check(cards); errs += e2
    for w in warn: print('предупреждение:', w)
    for e in errs: print('ОШИБКА:', e)
    print(f'карточек {len(cards)}, ошибок {len(errs)}, предупреждений {len(warn)}')
    if '--check' not in sys.argv and not errs:
        print('промптов', build(cards))
    sys.exit(1 if errs else 0)
