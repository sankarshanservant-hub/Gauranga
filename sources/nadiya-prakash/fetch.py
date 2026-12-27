#!/usr/bin/env python3
"""Скачать сканы и распознанный текст газеты с archive.org по manifest.tsv, сверяя размер и md5.
Запуск: python3 fetch.py <папка> [pdf|txt|all]. Готовые файлы не качает повторно, оборванные докачивает."""
import csv, hashlib, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

out, kind = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "all")
os.makedirs(out, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "manifest.tsv")), delimiter="\t"))


def good(path, md5):
    if not os.path.exists(path):
        return False
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest() == md5


def get(row):
    ext = row["file"][-3:]
    path = os.path.join(out, f"{row['id']}.{ext}")
    for _ in range(5):
        if good(path, row["md5"]):
            return path, True
        if os.path.exists(path) and os.path.getsize(path) >= int(row["bytes"]):
            os.remove(path)
        subprocess.run(["curl", "-fsSL", "--retry", "3", "-C", "-", "-o", path,
                        f"https://archive.org/download/{row['id']}/{quote(row['file'])}"])
    return path, good(path, row["md5"])


jobs = [r for r in rows if kind == "all" or r["file"].endswith("." + kind)]
with ThreadPoolExecutor(5) as pool:
    results = list(pool.map(get, jobs))
bad = [p for p, ok in results if not ok]
print(f"готово {len(results) - len(bad)} из {len(results)}")
sys.exit("не скачано: " + ", ".join(bad) if bad else 0)
