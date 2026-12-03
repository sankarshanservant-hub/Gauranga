# Часть 1 списка «Лица и NPC Навадвипы» (game/CAST-navadvipa.md): python3 -I game/tools/cast_navadvipa.py <папка lila-db/export> > part1.md
# Лилы с местами Навадвипы (без мест — периоды P01–P07); счёт — по записям периодов до санньясы.
import json, collections, sys
D = sys.argv[1]
L = json.load(open(f'{D}/lilas.json')); P = {p['id']: p for p in json.load(open(f'{D}/persons.json'))}; PL = json.load(open(f'{D}/places.json'))
NAV = {p['id'] for p in PL if any(w in ((p.get('note') or '') + p['ru']) for w in ('Навадвип', 'Майяпур')) or p['id'] == '#navadvipa'} - \
      {'#bamunpara', '#bahirkhanda', '#akai-hat', '#lalitapura', '#saligrama', '#atisara', '#vidyanagara-bengal'}
EARLY = {'P00', 'P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08'}
def isnav(l):
    pl = set(l.get('places') or [])
    return bool(pl & NAV) or ((not pl) and l.get('period') in ('P01', 'P02', 'P03', 'P04', 'P05', 'P07'))
nl = [l for l in L if isnav(l)]
early = collections.Counter(); late = collections.Counter(); ex = collections.defaultdict(list)
# пересказы поздних авторов (обход мест лил Шринивасой, Нароттамой и Нарахари в «Бхакти-ратнакаре», слово автора о себе)
# не делают их участниками лил Навадвипы: такие записи считаем «поздними»
LATER_GUIDES = {'@srinivasa-acharya', '@narahari-chakravarti', '@narottama-dasa'}
for l in sorted(nl, key=lambda l: (l['period'], l.get('order', 0))):
    retold = l.get('kind') == 'author' or bool(LATER_GUIDES & set(l.get('persons') or []))
    for p in l.get('persons') or []:
        if l['period'] in EARLY and not retold:
            early[p] += 1
            t = l['title'].strip()
            if t not in ex[p] and len(ex[p]) < 3 and l['source'] in ('cb', 'cc', 'mur', 'lcm', 'kcm'): ex[p].append(t)
        else: late[p] += 1
# авторы житий и поэты следующих поколений: в лилах Навадвипы они рассказчики, а не участники
AUTHORLIKE = lambda p: any(w in (P[p].get('note') or '') + P[p]['ru'] for w in ('автор', 'поэт')) and not any(k in p for k in ('ghosh', 'murari', 'narahari-sarakara', 'vasudeva-datta', 'mukunda', 'ishana-nagara', 'paramananda-gupta'))
for p in list(early):
    if AUTHORLIKE(p): late[p] += early.pop(p)
ALLEG = {'@kali-personified', '@adharma', '@bhakti-devi', '@viraga', '@maitri', '@prema-bhakti'}
FOES = {'@chand-kazi', '@gopala-chapala', '@gauda-sultan'}
CELEST_EXTRA = {'@aditi', '@surabhi', '@ratnakara', '@brihaspati', '@jahnu-muni', '@durvasa', '@bharadvaja-muni', '@pippalada', '@prahlada'}
SKIP_SECTION = {'Господь и Его формы'}
def note(p): n = (P[p].get('note') or '').strip(); return (n[:150] + '…') if len(n) > 150 else n
def line(p, c, with_ex=False):
    s = f"- **{P[p]['ru']}** ({P[p]['en']}) — {note(p) or '—'} · лил в Навадвипе: {c}" + (f" (и позже: {late[p]})" if late[p] else '') + f" · `{p}`"
    if with_ex and ex[p]: s += '\n  ' + '; '.join('«' + (t if len(t) <= 110 else t[:108].rstrip() + '…') + '»' for t in ex[p])
    return s
out = []
def sec(title, ids, with_ex=False, intro=''):
    ids = [p for p in ids if p in P]
    if not ids: return
    out.append(f'\n### {title} — {len(ids)}\n'); intro and out.append(intro + '\n')
    for p in ids: out.append(line(p, early[p], with_ex))
by = lambda pred: [p for p, c in early.most_common() if pred(p)]
fam = by(lambda p: P[p]['section'] == 'Семья')
lord = by(lambda p: P[p]['section'] == 'Господь и Его формы' and not any(w in P[p]['ru'] for w in ('Божество', 'Вриндаван')))
celest = by(lambda p: P[p]['section'] == 'Небожители и мудрецы' or p in CELEST_EXTRA)
alleg = by(lambda p: p in ALLEG)
foes = by(lambda p: p in FOES or 'jagai' in p or 'devananda' in p or 'keshava-kashmiri' in p)
people = by(lambda p: P[p]['section'] in ('Спутники', 'Аллегорические лица') and p not in ALLEG | FOES | CELEST_EXTRA and p not in foes
             and 'Божество' not in P[p]['ru'])
main = [p for p in people if early[p] >= 20]; mid = [p for p in people if 5 <= early[p] < 20]; ep = [p for p in people if early[p] < 5]
later_only = [p for p, c in late.most_common() if early[p] == 0 and P[p]['section'] in ('Спутники', 'Аллегорические лица', 'Семья') and p not in ALLEG and 'Божество' not in P[p]['ru']]
sec('Господь и Его облики, явленные в Навадвипе', lord, intro='Облики, которые Господь являл в Навадвипе (в махапракаше, в бхавах — Вепрь, Нрисимха, Баларама и др.), и Кришна с Радхой в Его видениях и словах.')
sec('Семья', fam, True)
sec('Главные спутники (20 и более лил)', main, True)
sec('Заметные лица (5–19 лил)', mid, True)
sec('Эпизодические лица (1–4 лилы)', ep)
sec('Противники и те, кто потом обратился', foes, True, 'Кази, Джагай и Мадхай, Гопала Чапала, Девананда, дигвиджайи — в житиях почти все они в конце получают милость.')
sec('Небожители, мудрецы и святые других юг', celest, True, 'Небесный план игры: кто приходит в Навадвипу сам, в облике людей или в видениях.')
sec('Олицетворения (аллегорические лица)', alleg, False, 'Из аллегорических сцен (Карнапура, «Чайтанья-чандродая» и др.): Кали со свитой — естественный противник небесного плана.')
sec('Навадвипа после ухода Господа (только поздние лилы)', later_only[:60], False, 'Шриниваса, Нароттама, Нарахари Чакраварти и другие обходят Навадвипу и места лил (Бхакти-ратнакара, таранга 12 и др.) — для будущих глав; показаны первые 60.')
print(f'<!-- собрано {len(nl)} лил с местами Навадвипы; лиц: {len(early)} в лилах до санньясы -->')
print('\n'.join(out))
