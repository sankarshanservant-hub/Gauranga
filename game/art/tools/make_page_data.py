# Данные для страницы промптов (артефакт): python3 game/art/tools/make_page_data.py <out.json>
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M
cards, errs = M.load()
assert not errs, errs
for i, c in enumerate(cards): c['_order'] = i
GORD = {'lord': 0, 'pancha-tattva': 0, 'family': 1, 'associate': 2, 'celestial': 3, 'npc': 4}
FILE = {'pancha-tattva.yaml': 'Панча-таттва', 'family.yaml': 'Семья и ближайшие', 'associates.yaml': 'Спутники и современники',
        'celestials.yaml': 'Небожители и пролог', 'npc.yaml': 'Жители мира'}
out = []
for c in sorted(cards, key=lambda c: (list(FILE).index(c['_file']), c.get('priority', 2), c['_order'])):
    vs = []
    for v in c['variants']:
        pal = [m.group(0) for p in v.get('palette') or [] for m in [re.search(r'#[0-9a-fA-F]{6}', str(p))] if m]
        vs.append({'k': v['key'], 'when': v.get('when', ''), 'age': v.get('age'), 'pal': pal[:5],
                   'p': [{'kind': k, 'file': M.fname(c, v, k), 'text': t} for k, t in M.prompts(c, v)]})
    out.append({'id': c['id'], 'ru': c['name']['ru'], 'en': c['name']['en'], 'g': FILE[c['_file']], 'r': c['render'],
                'pr': c.get('priority', 2), 'first': c.get('first_lila', ''), 'note': (c.get('notes_ru') or '').strip(), 'v': vs})
style = open(os.path.join(M.ART, 'STYLE-GPT.md'), encoding='utf-8').read()
proj = style.split('## Instructions for the Project (paste as is)')[1].split('\n---')[0].strip()
json.dump({'project': proj, 'cards': out}, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), sum(len(p['p']) for c in out for p in c['v']))
