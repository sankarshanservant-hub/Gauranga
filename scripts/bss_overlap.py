#!/usr/bin/env python3
"""Сличение распознанных бенгальских книг: какая доля каждой уже есть в других (sources/chaitanya-darshane/OVERLAP.md).

    python3 scripts/bss_overlap.py переведённые.txt [ещё.txt …] -- новая1.txt [новая2.txt …]

Тексты — слой archive.org (_djvu.txt) или tesseract -l ben. Новые книги идут по порядку: каждая сличается со всеми прежними."""
import re, sys, unicodedata
from pathlib import Path

K, L, T = 9, 300, .12   # длина сочетания, длина куска, порог совпадения


def norm(t):   # только буквы: огласовки распознавание путает
    return re.sub(r'[^\u0985-\u09b9]', '', unicodedata.normalize('NFD', t))


def grams(n): return {n[i:i + K] for i in range(len(n) - K)}


def compare(n, idx):
    out = []
    for i in range(0, max(0, len(n) - L // 2), L):
        c = n[i:i + L]; g = [c[j:j + K] for j in range(len(c) - K)]
        best = max(idx, key=lambda b: sum(x in idx[b] for x in g), default=None)
        out.append(best if best and sum(x in idx[best] for x in g) / len(g) >= T else None)
    return out


def main(a):
    k = a.index('--'); idx = {}
    for f in a[:k]: idx[Path(f).stem] = grams(norm(Path(f).read_text('utf-8', 'ignore')))
    done = set(idx)
    for f in a[k + 1:]:
        t = Path(f).read_text('utf-8', 'ignore'); n = norm(t); r = compare(n, idx); w = len(re.findall(r'[\u0980-\u09ff]{2,}', t)); c = max(1, len(r))
        old, new = sum(x in done for x in r), sum(x is None for x in r)
        print(f'{Path(f).stem[:40]:40} слов {w:7}  переведено {100 * old // c}%  повтор {100 * (c - old - new) // c}%  новое {100 * new // c}% ≈ {w * new // c}')
        idx[Path(f).stem] = grams(n)


if __name__ == '__main__': main(sys.argv[1:]) if '--' in sys.argv else sys.exit(__doc__)
