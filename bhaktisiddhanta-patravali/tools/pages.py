#!/usr/bin/env python3
"""Скачать изображения страниц «Прабхупадер патравали» (archive.org) для чтения.
  python3 tools/pages.py <папка> --vol <1|2|3> <стр. от> [<до>] — по печатным страницам тома
  python3 tools/pages.py <папка> --leaf <лист от> [<до>]         — по листам скана
Соответствие (проверено по колонтитулам): том 1 — лист = стр. + 12; том 2 — лист = стр. + 92;
том 3 — лист = стр. + 246. n-номер archive.org = лист − 1. Файлы: <папка>/n<лист>.jpg (ширина 1400)."""
import os, sys, urllib.request
ID = 'YQBK_prabhupadera-patravali-bengali-shrila-bhaktisiddhanta-sarasvati-gosvami'
OFFSET = {1: 12, 2: 92, 3: 246}


def get(leaf, d):
    out = os.path.join(d, f'n{leaf}.jpg')
    if os.path.exists(out): return
    url = f'https://archive.org/download/{ID}/page/n{leaf - 1}_w1400.jpg'
    with urllib.request.urlopen(url, timeout=120) as r, open(out, 'wb') as f: f.write(r.read())
    print(out)


def main():
    d, mode = sys.argv[1], sys.argv[2]; os.makedirs(d, exist_ok=True)
    if mode == '--vol':
        off = OFFSET[int(sys.argv[3])]; a = int(sys.argv[4]); b = int(sys.argv[5]) if len(sys.argv) > 5 else a
        a, b = a + off, b + off
    elif mode == '--leaf':
        a = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else a
    else:
        sys.exit(__doc__)
    for leaf in range(a, b + 1): get(leaf, d)


if __name__ == '__main__':
    main()
