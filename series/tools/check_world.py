#!/usr/bin/env python3
"""Сверка мирового календаря: у каждого события статья английской Википедии должна содержать строку check (год).

    python3 series/tools/check_world.py            # формат и повторы id
    python3 series/tools/check_world.py --fetch    # ещё и сверка по сети, итог — series/world/CHECK.md
"""
import pathlib, sys, time, urllib.parse, urllib.request, yaml

W = pathlib.Path(__file__).resolve().parents[1] / "world"
REGIONS = {"europe", "ottoman", "persia-central-asia", "east-asia", "americas", "russia", "sea"}
THEMES = {"faith", "man", "power", "sea", "book", "art", "science"}
ev = yaml.safe_load((W / "events.yaml").read_text(encoding="utf-8"))
bad, seen = [], set()
for e in ev:
    if e["id"] in seen: bad.append(f"повтор id {e['id']}")
    seen.add(e["id"])
    if e["region"] not in REGIONS or e["theme"] not in THEMES: bad.append(f"{e['id']}: region/theme")
    if not (1450 <= e["year"] <= 1600) or not e["title"].get("ru") or not e["title"].get("en") or not e.get("text"):
        bad.append(f"{e['id']}: год или текст")
print(f"событий: {len(ev)}; ошибок формата: {len(bad)}", *bad, sep="\n")
if "--fetch" in sys.argv:
    cache, rows = {}, []
    for e in ev:
        t = e["wiki"]
        if t not in cache:
            url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_")) + "?action=raw"
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "calendar-check/1.0 (research script)"})
                cache[t] = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            except Exception as x:
                cache[t] = f"!{x}"
            time.sleep(1.2)
        txt = cache[t]
        st = "нет статьи" if txt.startswith("!") else "перенаправление" if txt[:9].upper() == "#REDIRECT" else \
             "да" if e["check"] in txt else "НЕТ"
        rows.append((e["year"], e["title"]["ru"], t, e["check"], st))
    (W / "CHECK.md").write_text("# Сверка мирового календаря по английской Википедии\n\n"
        "Скрипт `series/tools/check_world.py --fetch`: в тексте статьи ищется год события.\n\n"
        "| Год | Событие | Статья | Искали | Найдено |\n|---|---|---|---|---|\n"
        + "\n".join(f"| {y} | {r} | {t} | {c} | {s} |" for y, r, t, c, s in rows) + "\n", encoding="utf-8")
    print("не подтверждено:", *[r for r in rows if r[4] != "да"], sep="\n")
sys.exit(1 if bad else 0)
