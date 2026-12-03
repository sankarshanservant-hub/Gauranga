# Задание-файл для ChatGPT (подписка, без API): GPT сам идёт по персонажам по порядку и после каждых 5 спрашивает владельца.
#   python3 game/art/tools/make_gpt_task.py            → game/art/GPT-TASK-1.md (первые 30 по ORDER), GPT-TASK-2.md (остальные)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M

# первые 30 — главные лица и первая сцена, по хронологии и важности
ORDER = ['mahaprabhu', 'nityananda', 'advaita', 'srivasa', 'gadadhara-pandita',
         'shachi', 'jagannatha-mishra', 'vishvarupa', 'haridasa-thakura', 'sita-thakurani',
         'madhavendra-puri', 'ishvara-puri', 'ishana-navadvipa', 'nilambara-chakravarti', 'narada',
         'npc-child-thieves', 'npc-rama-devotee-brahmin', 'npc-sadhu-astrologer', 'npc-neighbor-women', 'npc-birth-women',
         'malini', 'chandrashekhara-acharya', 'murari-gupta', 'shri-thakurani', 'lakshmipriya',
         'padmavati', 'hadai-pandita', 'brahma', 'shiva', 'ganga-devi']
EXISTING = {'shachi': 'mother — matches the attached earlier portrait of Shachi', 'jagannatha-mishra': 'father — matches the earlier portrait of Jagannatha Mishra',
            'mahaprabhu': 'child — matches the earlier portraits of the child Nimai', 'vishvarupa': 'youth — matches the earlier portrait of Vishvarupa'}

HEAD = """# Task for ChatGPT: character art for the game "The Unseen Guest" ({part})

Read this whole file first. It is a queue of characters for a devotional RPG about Sri Chaitanya Mahaprabhu (Bengal, about 1490 AD).
Work through it **strictly in order**. Make as many images per reply as you can, one after another, without asking me anything
between them. If you can make only one image per reply, I will just answer «дальше» / "go on", and you make the next one in
the queue. You stop and wait for my opinion only at the checkpoints.

## How to work
1. For each character variant make the images listed under it, in order: first the **portrait** (vertical 3:4), then the
   **character sheet** (horizontal 16:9) of the same person — same face, age, body and clothes as the portrait you just made.
   A *painting* is one horizontal 16:9 image.
2. Under each image write one line: the file name given in the queue (e.g. `portrait_shachi_bride.png`), so I can save it
   under that name.
3. **Checkpoint after every 5 characters** (marked "CHECKPOINT"): stop and ask me: "Batch N is done. Do you like them? What
   should I redo?" Redo what I ask (keep everything else), and continue only when I say "next" / «дальше».
4. If you are stopped by a limit, tell me where you stopped (the last file name); when I say "continue", resume from there.
5. Keep every person an individual: never reuse a face from an earlier character. Variants of the same person (e.g. bride and
   mother) keep the same face at a different age.

## Style and rules (apply to every image)
{style}

## Queue
"""


def block(c, n):
    out = [f"\n### {n}. {c['name']['en']} ({c['name']['ru']})"]
    if c['id'] in EXISTING:
        out.append(f"\nAn earlier portrait of this character exists ({EXISTING[c['id']]}); if I attach it, keep that face and clothes.")
    for v in c['variants']:
        if len(c['variants']) > 1: out.append(f"\n**Variant: {v['key']}**" + (f" — {v['when']}" if v.get('when') else ''))
        for kind, text in M.prompts(c, v):
            out.append(f"\n`{M.fname(c, v, kind)}`\n\n{text}")
    return '\n'.join(out)


def write(path, part, cards):
    st = open(os.path.join(M.ART, 'STYLE-GPT.md'), encoding='utf-8').read()
    st = st.split('## Instructions for the Project (paste as is)')[1].split('\n---')[0].strip()
    st = st.replace('**Two kinds of images, always in this order in one chat:**', '**Kinds of images:**')
    t = [HEAD.format(part=part, style=st)]
    for i, c in enumerate(cards, 1):
        t.append(block(c, i))
        if i % 5 == 0 or i == len(cards):
            t.append(f"\n---\n**CHECKPOINT — batch {(i - 1) // 5 + 1} done (characters {(i - 1) // 5 * 5 + 1}–{i}). Stop and ask me.**\n---")
    open(path, 'w', encoding='utf-8').write('\n'.join(t) + '\n')
    return sum(len(M.prompts(c, v)) for c in cards for v in c['variants'])


if __name__ == '__main__':
    cards, errs = M.load(); assert not errs, errs
    by = {c['id']: c for c in cards}
    first = [by[i] for i in ORDER]
    rest = [c for c in sorted(cards, key=lambda c: (c.get('priority', 2), ['pancha-tattva.yaml', 'family.yaml', 'associates.yaml',
            'npc.yaml', 'celestials.yaml'].index(c['_file']))) if c['id'] not in ORDER]
    n1 = write(os.path.join(M.ART, 'GPT-TASK-1.md'), 'part 1: the first 30 characters', first)
    n2 = write(os.path.join(M.ART, 'GPT-TASK-2.md'), 'part 2: the rest of wave 1', rest)
    print(f'GPT-TASK-1.md: {len(first)} персонажей, {n1} картинок; GPT-TASK-2.md: {len(rest)}, {n2}')
