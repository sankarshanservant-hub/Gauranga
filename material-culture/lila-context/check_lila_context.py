"""Проверка разборов лил: всё, что проверяет ../portraits/check_portraits.py (сноски, id, slug, дословность цитат,
совпадение ru/en), плюс id события в site/data/timeline.json. Запуск: python3 check_lila_context.py [-q]"""
import os, re, glob
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(os.path.dirname(D), 'portraits')
src = open(os.path.join(P, 'check_portraits.py'), encoding='utf-8').read()
# те же проверки, но папка — эта; портреты остаются среди допустимых slug
src = src.replace("glob.glob(j('material-culture/lila-context/*.ru.md'))}", "glob.glob(%r + '/*.ru.md') + glob.glob(j('material-culture/lila-context/*.ru.md'))}" % P)
exec(compile(src, 'check_portraits.py', 'exec'), {'__file__': os.path.abspath(__file__)})
events = set(re.findall(r'"id":\s*"(ev-[\w-]+)"', open(os.path.join(D, '../../site/data/timeline.json'), encoding='utf-8').read()))
for f in sorted(glob.glob(D + '/*.md')):
    miss = {e for e in re.findall(r'\bev-[a-z0-9-]+', open(f, encoding='utf-8').read()) if e not in events}
    print(os.path.basename(f), 'нет события:' if miss else 'события на месте', *sorted(miss))
