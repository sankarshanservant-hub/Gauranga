# Автоматическая генерация картинок персонажей через OpenAI Images API (вместо ручного копирования в ChatGPT).
#   python3 game/art/tools/gen_images.py --batch 1            — партия 1 (5 персонажей из ORDER), все облики
#   python3 game/art/tools/gen_images.py --ids shachi,narada   — выбранные
#   python3 game/art/tools/gen_images.py --redo shachi:mother --note "лицо мягче, кайма уже"   — переделать с правкой
#   --dry — только показать, что будет сделано; --model, --quality — параметры API
# Ключ API в код и в чат не попадает: запросы идут через прокси среды, который подставляет ключ сам (в заголовке — заглушка).
# Портрет делается генерацией, лист персонажа — правкой по портрету (лицо и одежда совпадают). Если облик уже есть в
# game/ref/ (portrait_<id>.png), он подаётся как образец. Результат — game/ref/gen/<файл>.png, журнал — game/ref/gen/log.jsonl.
import argparse, base64, io, json, os, sys, time
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M

ROOT = os.path.abspath(os.path.join(M.ART, '..'))
OUT = os.path.join(ROOT, 'ref', 'gen')
API = 'https://api.openai.com/v1/images'
# первые 30 — главные лица и первая сцена, по хронологии и важности; партии по 5
ORDER = ['mahaprabhu', 'nityananda', 'advaita', 'srivasa', 'gadadhara-pandita',
         'shachi', 'jagannatha-mishra', 'vishvarupa', 'haridasa-thakura', 'sita-thakurani',
         'madhavendra-puri', 'ishvara-puri', 'ishana-navadvipa', 'nilambara-chakravarti', 'narada',
         'npc-child-thieves', 'npc-rama-devotee-brahmin', 'npc-sadhu-astrologer', 'npc-neighbor-women', 'npc-birth-women',
         'malini', 'chandrashekhara-acharya', 'murari-gupta', 'shri-thakurani', 'lakshmipriya',
         'padmavati', 'hadai-pandita', 'brahma', 'shiva', 'ganga-devi']
EXISTING = {('shachi', 'mother'): 'portrait_shachi.png', ('jagannatha-mishra', 'father'): 'portrait_mishra.png',
            ('mahaprabhu', 'child'): 'portrait_nimai.png', ('vishvarupa', 'youth'): 'portrait_vishvarupa.png'}


def style():
    s = open(os.path.join(M.ART, 'STYLE-GPT.md'), encoding='utf-8').read()
    return s.split('## Instructions for the Project (paste as is)')[1].split('\n---')[0].strip()


def call(kind, prompt, size, model, quality, image=None):
    hdr = {'Authorization': 'Bearer proxy-injects-key'}
    for attempt in range(4):
        try:
            if image is None:
                r = requests.post(f'{API}/generations', headers=hdr, timeout=300, json={
                    'model': model, 'prompt': prompt, 'size': size, 'quality': quality, 'n': 1})
            else:
                files = [('image[]', (os.path.basename(p), open(p, 'rb'), 'image/png')) for p in image]
                r = requests.post(f'{API}/edits', headers=hdr, timeout=300, files=files, data={
                    'model': model, 'prompt': prompt, 'size': size, 'quality': quality, 'n': '1'})
            if r.status_code == 200:
                d = r.json(); return base64.b64decode(d['data'][0]['b64_json']), d.get('usage')
            msg = r.text[:400]
            if r.status_code in (429, 500, 502, 503) and attempt < 3:
                print(f'  {r.status_code}, повтор через {20 * (attempt + 1)} с'); time.sleep(20 * (attempt + 1)); continue
            raise RuntimeError(f'{kind}: HTTP {r.status_code}: {msg}')
        except requests.RequestException as e:
            if attempt == 3: raise
            print('  сеть:', e); time.sleep(15)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--batch', type=int); ap.add_argument('--ids'); ap.add_argument('--redo')
    ap.add_argument('--note', default=''); ap.add_argument('--dry', action='store_true')
    ap.add_argument('--model', default='gpt-image-1'); ap.add_argument('--quality', default='high')
    ap.add_argument('--only', choices=['portrait', 'sheet', 'painting'])
    a = ap.parse_args()
    cards, errs = M.load(); assert not errs, errs
    by = {c['id']: c for c in cards}
    jobs = []  # (card, variant)
    if a.redo:
        cid, _, vk = a.redo.partition(':'); c = by[cid]
        jobs = [(c, v) for v in c['variants'] if not vk or v['key'] == vk]
    else:
        ids = a.ids.split(',') if a.ids else ORDER[(a.batch - 1) * 5: a.batch * 5]
        jobs = [(by[i], v) for i in ids for v in by[i]['variants']]
    os.makedirs(OUT, exist_ok=True)
    st = style(); log = open(os.path.join(OUT, 'log.jsonl'), 'a', encoding='utf-8')
    made = []
    for c, v in jobs:
        ps = M.prompts(c, v); note = f' Correction from the reviewer: {a.note}' if a.note else ''
        portrait = None
        for kind, text in ps:
            if a.only and kind != a.only: continue
            fn = M.fname(c, v, kind); dst = os.path.join(OUT, fn)
            if os.path.exists(dst) and not a.redo: print('есть', fn); portrait = dst if kind == 'portrait' else portrait; continue
            if kind == 'sheet':
                ref = portrait or os.path.join(OUT, M.fname(c, v, 'portrait'))
                prompt = (f'{st}\n\nThe attached image is the approved portrait of this character. {text} '
                          f'Character description for reference: {M.desc(c, v)}{note}')
                size, image = '1536x1024', [ref]
            else:
                ex = EXISTING.get((c['id'], v['key']))
                image = [os.path.join(ROOT, 'ref', ex)] if ex else None
                lead = ('The attached image is an earlier approved portrait of this same character: keep the face, age and '
                        'clothes, repaint it cleanly in the same style. ') if ex else ''
                prompt = f'{st}\n\n{lead}{text}{note}'
                size = '1536x1024' if kind == 'painting' else '1024x1536'
            print(f'→ {fn} ({kind}, {size})')
            if a.dry: continue
            t0 = time.time(); png, usage = call(kind, prompt, size, a.model, a.quality, image)
            open(dst, 'wb').write(png); made.append(dst)
            if kind == 'portrait': portrait = dst
            log.write(json.dumps({'file': fn, 'id': c['id'], 'variant': v['key'], 'kind': kind, 'model': a.model,
                                  'quality': a.quality, 'note': a.note, 'sec': round(time.time() - t0), 'usage': usage,
                                  'at': time.strftime('%Y-%m-%dT%H:%M:%S')}, ensure_ascii=False) + '\n'); log.flush()
            print(f'  готово за {time.time() - t0:.0f} с')
    print('сделано:', len(made))


if __name__ == '__main__':
    main()
