#!/usr/bin/env python3
"""Рецепты «Кухни Махапрабху» (recipes.yaml) → формат приложения «Прасадам» (HareKrishna, docs/KITCHEN.md).

    python3 material-culture/recipes/export_prasadam.py                 # → export/gauralila/prasadam.json
    python3 material-culture/recipes/export_prasadam.py --into <HareKrishna>/public/apps/prasadam/app/recipes.json

С --into рецепты `gl-*` и меню `gl-menu-*` в каталоге приложения заменяются на свежие, остальное не трогается.
Главы, английские меры и источники берутся из генератора книги (book/build_book.py), чтобы книга и приложение не расходились.
"""
import json, os, re, sys, argparse
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
MC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "book"))
import build_book as B  # noqa: E402

KIND = {"rice": "main", "bitter": "side", "veg": "main", "dal": "soup", "sour": "side",
        "milk": "sweet", "sweets": "sweet", "drinks": "drink"}
KIND_OVERRIDE = {"rc-bari": "savory", "rc-phula-bara": "savory", "rc-kanji-bara": "savory",
                 "rc-shukta-churna": "side", "rc-amra-kasundi": "side", "rc-ama-satta": "sweet",
                 "rc-dadhi-bhat": "main", "rc-ada-lembu": "side", "rc-mudga-ankura": "side",
                 "rc-dadhi-chida": "main", "rc-dugdha-chida": "main", "rc-chhana-sharkara": "sweet"}
# Время (мин) и «за сколько часов начинать» — наша прикидка по шагам рецепта; уточняется по опыту.
TIMES = {  # id: (prep, cook, lead)
    "rc-shali-anna": (15, 35, 0), "rc-shukta": (25, 45, 0), "rc-nimba-begun": (10, 20, 0), "rc-patol-bhaja": (15, 20, 0),
    "rc-shak": (20, 25, 0), "rc-mocha-ghanta": (45, 35, 0), "rc-dugdha-lau": (15, 30, 0), "rc-bari": (30, 20, 48),
    "rc-kushmanda-bari": (15, 30, 0), "rc-mankachu": (20, 30, 0), "rc-mudga-supa": (10, 40, 0), "rc-ada-lembu": (10, 0, 0),
    "rc-phula-bara": (20, 30, 4), "rc-kanji-bara": (20, 30, 24), "rc-madhuramla": (15, 30, 0), "rc-dadhi-bhat": (5, 0, 0),
    "rc-mudga-ankura": (10, 0, 36), "rc-marichera-jhal": (20, 30, 0), "rc-shukta-churna": (20, 15, 48),
    "rc-amra-kasundi": (20, 20, 72), "rc-ama-satta": (30, 15, 72), "rc-ghol": (10, 0, 0), "rc-paramanna": (10, 60, 0),
    "rc-gopinatha-kshira": (10, 75, 0), "rc-ghana-dugdha": (5, 90, 0), "rc-dadhi-chida": (10, 0, 0),
    "rc-dugdha-chida": (10, 15, 0), "rc-chhana-sharkara": (10, 60, 0), "rc-kshira-puli": (40, 50, 0),
    "rc-narikela-puli": (40, 40, 0), "rc-shali-ladu": (20, 30, 0), "rc-chida-ladu": (15, 30, 0), "rc-ukhda": (15, 30, 0),
    "rc-dhaniya-mauri-nadu": (15, 30, 0), "rc-shunthi-nadu": (20, 30, 4), "rc-narikela-khanda": (30, 40, 0),
    "rc-shikharini": (15, 0, 3), "rc-pana": (20, 0, 0), "rc-coconut-water": (5, 0, 0), "rc-khaja": (40, 60, 0),
    "rc-laphra": (25, 40, 0),
}
PORTION = {"main": 250, "side": 100, "soup": 200, "sweet": 100, "drink": 250, "savory": 60}
TONE = {"main": "rice", "side": "tulasi", "soup": "turmeric", "sweet": "saffron", "drink": "fresh", "savory": "turmeric"}

UNITS = [(r"ст\. л\.", "tbsp"), (r"ч\. л\.", "tsp"), (r"шт\.", "pcs"), (r"кг", "kg"), (r"мл", "ml"), (r"г", "g"),
         (r"л", "l"), (r"щепот[ьи]", "pinch"), (r"коробоч(?:ки|ек|ка)", "pcs"), (r"листа?", "pcs"),
         (r"бутона?", "pcs"), (r"кокоса?", "pcs"), (r"горсть", "pcs")]
SALT = re.compile(r"\bсоль|\bsalt", re.I)
SPICE = re.compile(r"куркум|тмин|кардамон|перец|перц|хинг|камфор|пхорон|горчица \(|семена горчицы|горчица \(семя|имбир|"
                   r"лавров|корица|пажитник|гвоздик|кориандр|фенхель|шунтхи|паста горчицы|turmeric|cumin|cardamom|pepper|"
                   r"hing|camphor|phoron|mustard seed|ginger|bay leaf|cinnamon|fenugreek|clove|coriander", re.I)


def plain(s):
    return re.sub(r"\*+", "", str(s or "")).replace("_", "").strip()


def num(s):
    s = s.replace("½", ".5").replace(",", ".")
    if "/" in s:
        a, b = s.split("/")
        return float(a or 0) / float(b) if a else 0.5
    return float(s)


NUM = r"(?:\d*½|\d+(?:[.,]\d+)?(?:/\d+)?)"


def parse_one(q):
    """'60–80 г' → (70, 'g', '60–80 г'); 'по вкусу' → (None, None, 'по вкусу'). Третье — заметка (None, если не нужна)."""
    s = q.strip()
    m = re.match(rf"^(≈\s*|до\s+|по\s+)?({NUM})(?:\s*[–-]\s*({NUM}))?\s*(.*)$", s)
    if not m:
        if re.match(r"^щепоть$", s):
            return 1, "pinch", None
        return None, None, s
    pre, a, b, rest = m.groups()
    v = (num(a) + num(b)) / 2 if b else num(a)
    unit, tail = "pcs", rest.strip()
    for rx, u in UNITS:
        mm = re.match(rf"^{rx}(?![а-яё])\s*(.*)$", tail)
        if mm:
            unit, tail = u, mm.group(1).strip()
            break
    note = None
    if b or (pre and pre.strip() in ("≈", "до")) or tail or (unit == "pcs" and rest and not rest.startswith("шт")):
        note = s
    if unit in ("pcs", "pinch") and b:
        v = int(v)
    if v == int(v):
        v = int(v)
    return round(v, 3) if isinstance(v, float) else v, unit, note


def split_names(name, n):
    """Разбить название на n частей (n=0 — на сколько выйдет, но не меньше двух)."""
    for sep in ("; ", ", ", " и ", " and "):
        parts, depth, cur = [], 0, ""
        for ch in name:
            depth += ch == "("
            depth -= ch == ")"
            cur += ch
            if depth == 0 and cur.endswith(sep):
                parts.append(cur[: -len(sep)])
                cur = ""
        parts.append(cur)
        if len(parts) == n or (n == 0 and len(parts) > 1):
            return [p.strip() for p in parts]
    return None


def ingredients(r):
    out = []
    for it in r["ingredients"]:
        q = str(it.get("qty", ""))
        q = re.sub(r"\s*/\s*(?:to taste|a pinch)$", "", q)
        ru, en = plain(it["ru"]), plain(it["en"])
        each = bool(re.match(r"^по \d", q))
        qs = [x.strip() for x in re.split(r"\s+/\s+|;\s*", q)] if not each else [q[3:]]
        prefix = None
        mr = re.match(r"^(для [^:]+):\s*(.*)$", ru)
        me = re.match(r"^(for [^:]+):\s*(.*)$", en)
        if mr and me:
            prefix = (mr.group(1), me.group(1))
            ru, en = mr.group(2), me.group(2)
        if each:
            nr, ne = split_names(ru, 0), split_names(en, 0)
            if nr and ne and len(nr) == len(ne):
                qs = qs * len(nr)
            else:
                nr, ne = [ru], [en]
        else:
            nr = split_names(ru, len(qs)) if len(qs) > 1 else [ru]
            ne = split_names(en, len(qs)) if len(qs) > 1 else [en]
        if not nr or not ne or len(nr) != len(qs) or len(ne) != len(qs):
            # не разобрали — одной строкой, количество в заметке
            nr, ne, qs = [ru], [en], [q]
            whole = True
        else:
            whole = False
        for k, (a, b, qq) in enumerate(zip(nr, ne, qs)):
            if whole and len(re.split(r"\s+/\s+|;\s*", q)) > 1:
                v, u, note = None, None, q
            elif "+" in qq:
                parts = [parse_one(x) for x in re.split(r"\s*\+\s*", re.sub(r"^≈\s*", "", qq))]
                u0 = parts[0][1]
                v = sum(p[0] or 0 for p in parts) if all(p[1] == u0 for p in parts) else None
                u, note = (u0 if v else None), qq
            else:
                v, u, note = parse_one(qq)
            a = a[0].lower() + a[1:] if a else a
            e = {"name": a, "nameEn": b}
            if prefix:
                e["group"], e["groupEn"] = prefix
            if v:
                e["q"], e["u"] = v, u
                e["scale"] = "salt" if SALT.search(a + " " + b) else "spice" if (SPICE.search(a + " " + b) or u == "pinch") else "lin"
            if note:
                e["note"], e["noteEn"] = note, B.qty(note, "en")
            out.append(e)
    return out


TIME = re.compile(rf"({NUM})(?:\s*[–-]\s*({NUM}))?\s*(мин|час|ч\b)", re.I)


def steps(r):
    ru, en = r["method"]["ru"], r["method"]["en"]
    out, total = [], 0
    for i, t in enumerate(ru):
        s = {"t": plain(t), "tEn": plain(en[i]) if i < len(en) else ""}
        m = TIME.search(t)
        if m and not re.search(r"солнц|дн[ея]|ноч", t):
            v = num(m.group(2) or m.group(1)) * (60 if m.group(3).startswith("ч") else 1)
            if 0 < v <= 240:
                s["timer"] = int(v * 60)
                total += v
        out.append(s)
    return out, total


def lead_hours(r):
    t = " ".join(r["method"]["ru"]).lower()
    if re.search(r"солнц", t) and re.search(r"суш|вял", t):
        return 48
    if re.search(r"на ночь|сутки|за ночь", t):
        return 12
    if re.search(r"замоч|замачива", t):
        return 4
    return 0


def menus(recs, by_rc):
    """Меню по трапезам житий: блюда, поданные в одной главе ЧЧ (Шантипур, Сарвабхаума, Рагхава…)."""
    groups = {}
    for r in recs:
        for s in r.get("served", []):
            m = re.match(r"^(ЧЧ (?:Ади|Мадхья|Антья) \d+)\.", s["ref"])
            if m:
                g = groups.setdefault(m.group(1), {"ids": [], "ru": s["ru"], "en": s["en"]})
                if r["id"] not in g["ids"]:
                    g["ids"].append(r["id"])
    out = []
    for ref, g in groups.items():
        if len(g["ids"]) < 4:
            continue
        place_ru = g["ru"].split(":")[0]
        place_en = g["en"].split(":")[0]
        slug = re.sub(r"\W+", "-", B.ref_en(ref).lower()).strip("-")
        out.append({"id": "gl-menu-" + slug, "title": f"Трапеза Махапрабху · {place_ru}",
                    "titleEn": f"Mahaprabhu’s meal · {place_en}",
                    "temple": "Кухня Махапрабху", "templeEn": "Mahaprabhu’s kitchen",
                    "about": f"Блюда, которые подавали Господу ({ref}).",
                    "aboutEn": f"Dishes served to the Lord ({B.ref_en(ref)}).",
                    "items": [by_rc[i] for i in g["ids"]], "people": 4})
    return sorted(out, key=lambda m: -len(m["items"]))


def convert():
    recs = yaml.safe_load(open(os.path.join(HERE, "recipes.yaml"), encoding="utf-8"))
    chap = {i: c["key"] for c in B.CHAPTERS for i in c["ids"]}
    out, by_rc = [], {}
    for r in recs:
        kind = KIND_OVERRIDE.get(r["id"]) or KIND[chap.get(r["id"], "veg")]
        st, tsum = steps(r)
        served_ru = "; ".join(f"{s['ref']} — {plain(s['ru'])}" for s in r.get("served", []))
        served_en = "; ".join(f"{B.ref_en(s['ref'])} — {plain(s['en'])}" for s in r.get("served", []))
        hag = r.get("from_hagiography") or {}
        story = (plain(hag.get("ru")) + ("\n\nГде и кому подавали: " + served_ru if served_ru else "")).strip()
        storyEn = (plain(hag.get("en")) + ("\n\nWhere and to whom it was served: " + served_en if served_en else "")).strip()
        tips, tipsEn = [], []
        if r.get("method_ours"):
            tips.append("⚠ Способ наш, не проверен на кухне: " + plain(r["method_ours"]["ru"]) + " Сначала приготовьте на пробу.")
            tipsEn.append("⚠ Our method, untested in the kitchen: " + plain(r["method_ours"]["en"]) + " Cook it as a trial first.")
        if r.get("offering"):
            tips.append("Как подносить: " + plain(r["offering"]["ru"]))
            tipsEn.append("Offering: " + plain(r["offering"]["en"]))
        if r.get("notes"):
            tips.append(plain(r["notes"]["ru"]))
            tipsEn.append(plain(r["notes"]["en"]))
        ev = r.get("evidence")
        src = plain(r.get("source_of_method", "")).rstrip(".")
        srcEn = plain(B.SRC_EN.get(r.get("source_of_method", ""), src)).rstrip(".")
        evr = "способ восстановлен нами, не проверен" if r.get("method_ours") else "по житию" if ev == "hagiography" else "житие называет блюдо, способ восстановлен по книге XIX в."
        eve = "method reconstructed by us, untested" if r.get("method_ours") else "from the hagiography" if ev == "hagiography" else "the hagiography names the dish; the method is rebuilt from a 19th-c. cookbook"
        tags = ["feast", "gaura-purnima"]
        if kind == "sweet":
            tags.append("sweet")
        gid = "gl-" + r["id"][3:]
        by_rc[r["id"]] = gid
        e = {
            "id": gid, "base": gid,
            "title": plain(r["title"]["ru"]), "titleEn": plain(r["title"]["en"]),
            "kind": kind, "tags": tags,
            "temple": "Кухня Махапрабху", "templeEn": "Mahaprabhu’s kitchen",
            "city": "Навадвипа · Пури", "cityEn": "Navadvipa · Puri",
            "about": "Блюдо, которое подавали Шри Чайтанье. " + ("Способ восстановлен нами и ещё не проверен на кухне — сначала приготовьте на пробу." if r.get("method_ours") else "Способ — по житию." if ev == "hagiography" else "Способ восстановлен по бенгальской кулинарной книге XIX в."),
            "aboutEn": "A dish served to Sri Chaitanya. " + ("The method is reconstructed by us and not yet kitchen-tested — cook it as a trial first." if r.get("method_ours") else "Method from the hagiography." if ev == "hagiography" else "Method rebuilt from a 19th-century Bengali cookbook."),
            "servings": 4, "portion": PORTION[kind],
            "prep": TIMES.get(r["id"], (20, 0, 0))[0],
            "cook": TIMES[r["id"]][1] if r["id"] in TIMES else (max(15, int(round(tsum / 5.0)) * 5) if tsum else 30),
            "lead": TIMES[r["id"]][2] if r["id"] in TIMES else lead_hours(r),
            "ingredients": ingredients(r), "steps": st,
            "tips": tips, "tipsEn": tipsEn,
            "story": story, "storyEn": storyEn,
            "source": f"«Кухня Махапрабху» (проект «Гауранга»): {src} — {evr}",
            "sourceEn": f"“Mahaprabhu’s Kitchen” (Gauranga project): {srcEn} — {eve}",
            "tone": TONE[kind],
        }
        out.append(e)
    return out, menus(recs, by_rc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--into", help="recipes.json приложения «Прасадам» — заменить в нём рецепты gl-* и меню gl-menu-*")
    a = ap.parse_args()
    recs, mns = convert()
    dst = os.path.join(MC, "export", "gauralila", "prasadam.json")
    json.dump({"recipes": recs, "menus": mns}, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{os.path.relpath(dst, os.path.dirname(MC))}: {len(recs)} рецептов, {len(mns)} меню")
    if a.into:
        d = json.load(open(a.into, encoding="utf-8"))
        d["recipes"] = [r for r in d["recipes"] if not r["id"].startswith("gl-")] + recs
        d["menus"] = [m for m in d.get("menus", []) if not m["id"].startswith("gl-menu-")] + mns
        json.dump(d, open(a.into, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{a.into}: всего {len(d['recipes'])} рецептов, {len(d['menus'])} меню")


if __name__ == "__main__":
    main()
