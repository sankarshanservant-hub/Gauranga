#!/usr/bin/env python3
"""Скачать изображения страниц «Прабхупадер патравали» (archive.org) для чтения.
  python3 tools/pages.py <папка> <печ. стр. от> [<до>]   — по печатным номерам страниц
  python3 tools/pages.py <папка> --leaf <лист от> [<до>] — по листам скана (n-номер archive.org = лист − 1)
Файлы: <папка>/p<печ.стр>.jpg или <папка>/n<лист>.jpg (ширина 1400)."""
import json, os, sys, urllib.request
ID = 'YQBK_prabhupadera-patravali-bengali-shrila-bhaktisiddhanta-sarasvati-gosvami'
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'page_numbers.json')))['pages']


def get(n, out):
    if os.path.exists(out): return
    url = f'https://archive.org/download/{ID}/page/n{n}_w1400.jpg'
    with urllib.request.urlopen(url, timeout=120) as r, open(out, 'wb') as f: f.write(r.read())
    print(out)


def main():
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    if sys.argv[2] == '--leaf':
        a = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else a
        for leaf in range(a, b + 1): get(leaf - 1, os.path.join(d, f'n{leaf}.jpg'))
        return
    a = int(sys.argv[2]); b = int(sys.argv[3]) if len(sys.argv) > 3 else a
    for x in P:
        if str(x.get('pageNumber', '')).isdigit() and a <= int(x['pageNumber']) <= b:
            get(x['leafNum'] - 1, os.path.join(d, f"p{int(x['pageNumber']):03d}.jpg"))


if __name__ == '__main__':
    main()
