#!/usr/bin/env python3
"""Карта пересечений сюжетных линий для сериала о Шри Чайтанье.

Читает выгрузки базы лил (lila-db/export) и истории эпохи (material-culture/export/gauralila)
и строит: линии героев по периодам, узлы пересечений (события, где сходятся несколько линий),
первые общие события героев с Господом, исторический фон по периодам.

    python3 series/tools/crossmap.py [--data КАТАЛОГ_С_JSON]

Без --data берёт файлы из репозитория. Пишет series/data/crossmap.json и series/CROSSMAP.md.
"""
import argparse, collections, json, pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]

# Линии сериала: код -> (название, теги героев). Состав — рабочий, правится здесь.
LINES = [
    ("elders", "Старшие: те, кто ждал", ["@madhavendra-puri", "@ishvara-puri", "@advaita", "@sita-thakurani",
                                         "@haridasa-thakura", "@srivasa", "@malini", "@pundarika-vidyanidhi"]),
    ("house", "Дом Мишры", ["@jagannatha-mishra", "@shachi", "@vishvarupa", "@lakshmipriya", "@vishnupriya",
                           "@ishana-navadvipa"]),
    ("navadvipa", "Навадвипа: друзья и город", ["@gadadhara-pandita", "@murari-gupta", "@mukunda-datta",
                                                "@chandrashekhara-acharya", "@vakreshvara", "@narahari-sarakara",
                                                "@shivananda-sena", "@shridhara", "@narayani", "@jagai-madhai",
                                                "@chand-kazi", "@keshava-kashmiri"]),
    ("nityananda", "Нитьянанда и его дом", ["@nityananda", "@gauridasa-pandita", "@abhirama", "@jahnava",
                                           "@virabhadra"]),
    ("puri", "Пури и Орисса", ["@keshava-bharati", "@sarvabhauma", "@ramananda-raya", "@prataparudra",
                              "@kashi-mishra", "@svarupa-damodara", "@paramananda-puri", "@jagadananda-pandita",
                              "@damodara-pandita", "@govinda-servant"]),
    ("court", "Двор Гауды, Каши, Вриндаван", ["@gauda-sultan", "@rupa-gosvami", "@sanatana-gosvami",
                                             "@raghunatha-dasa", "@gopala-bhatta", "@raghunatha-bhatta",
                                             "@lokanatha", "@jiva-gosvami", "@prakashananda-sarasvati",
                                             "@vallabha-bhatta"]),
    ("heirs", "Наследники: книги и Кхетури", ["@srinivasa-acharya", "@narottama-dasa", "@shyamananda",
                                             "@ramachandra-kaviraja", "@vira-hambira", "@rasikananda"]),
    ("authors", "Летописцы", ["@vrindavana-dasa", "@kavi-karnapura", "@lochana-dasa", "@krishnadasa-kaviraja"]),
]
PERIODS = [("P00", "До явления", ""), ("P01", "Предки, явление", "до 1486"), ("P02", "Младенчество", "1486–87"),
           ("P03", "Детство", "1487–91"), ("P04", "Отрочество", "1491–96"), ("P05", "Юность", "1496–1508"),
           ("P06", "Гая", "1508"), ("P07", "Санкиртана", "1509–10"), ("P08", "Санньяса", "1510"),
           ("P09", "Путь в Пури", "1510"), ("P10", "Сарвабхаума", "1510"), ("P11", "Юг", "1510–12"),
           ("P12", "Пури, Ратха-ятра", "1512–14"), ("P13", "Гауда, Вриндаван", "1514–16"),
           ("P14", "Антья-лила", "1516–33"), ("P15", "После ухода", "1533 и позже")]
# Годы периодов для мирового календаря (событие попадает во все периоды, чьи годы его накрывают)
SPAN = {"P01": (1450, 1486), "P02": (1486, 1487), "P03": (1487, 1491), "P04": (1491, 1496), "P05": (1496, 1508),
        "P06": (1508, 1509), "P07": (1509, 1510), "P08": (1510, 1510), "P09": (1510, 1510), "P10": (1510, 1510),
        "P11": (1510, 1512), "P12": (1512, 1514), "P13": (1514, 1516), "P14": (1516, 1533), "P15": (1533, 1600)}
PIDX = {p[0]: i for i, p in enumerate(PERIODS)}
GAURA = "@mahaprabhu"
# С какого периода герой действует сам. Раньше этого он в записях — поэт с подписью под падой или
# рассказчик, а не участник; такие упоминания в линии не идут.
SINCE = {"@srinivasa-acharya": "P14", "@narottama-dasa": "P15", "@shyamananda": "P15", "@ramachandra-kaviraja": "P15",
         "@vira-hambira": "P15", "@rasikananda": "P15", "@vrindavana-dasa": "P15", "@lochana-dasa": "P15",
         "@krishnadasa-kaviraja": "P15", "@kavi-karnapura": "P12", "@jiva-gosvami": "P13", "@virabhadra": "P14",
         "@jahnava": "P14"}


NEVER = {"@madhavendra-puri"}   # ушёл до явления Господа: общих событий нет


def acts(tag, period):
    return PIDX[period] >= PIDX[SINCE.get(tag, "P00")]


def load(data, name, *repo_path):
    p = (pathlib.Path(data) / name) if data else ROOT.joinpath(*repo_path, name)
    return json.loads(p.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data")
    a = ap.parse_args()
    lilas = load(a.data, "lilas.json", "lila-db", "export")
    events = load(a.data, "events.json", "lila-db", "export")
    persons = {p["id"]: p for p in load(a.data, "persons.json", "lila-db", "export")}
    try:
        hist = load(a.data, "history_events.json", "material-culture", "export", "gauralila")
    except FileNotFoundError:
        hist = []

    line_of, key = {}, []
    for code, _, tags in LINES:
        for t in tags:
            if t not in persons:
                raise SystemExit(f"нет тега {t} в persons.json")
            line_of[t] = code
            key.append(t)
    L = {x["id"]: x for x in lilas}

    # присутствие героя по периодам: число записей (без слова автора о себе)
    presence = {t: [0] * len(PERIODS) for t in key}
    for x in lilas:
        if x.get("kind") == "author" or x["period"] not in PIDX:
            continue
        for t in x.get("persons", []):
            if t in presence and acts(t, x["period"]):
                presence[t][PIDX[x["period"]]] += 1

    evs = []
    for e in events:
        if e["period"] not in PIDX:
            continue
        ps, with_lord, best = set(), set(), "D"
        for i in e.get("entries", []):
            x = L.get(i)
            if not x or x.get("kind") == "author":
                continue
            ps.update(x.get("persons", []))
            if GAURA in x.get("persons", []):
                with_lord.update(x["persons"])
            best = min(best, x.get("authority", "D"))
        kp = [t for t in key if t in ps and acts(t, e["period"])]
        lines = sorted({line_of[t] for t in kp}, key=[c for c, _, _ in LINES].index)
        evs.append({"id": e["id"], "t": e["title"], "p": e["period"], "o": e.get("order", 0),
                    "g": GAURA in ps, "k": kp, "l": lines, "a": best, "s": e.get("sources", []),
                    "w": [t for t in kp if t in with_lord], "n": len(e.get("entries", []))})
    evs.sort(key=lambda v: (PIDX[v["p"]], v["o"]))

    # первое общее событие героя с Господом (вне P00) и первые пары героев из разных линий
    first, pair = {}, {}
    for v in evs:
        if v["p"] == "P00":
            continue
        for t in v.pop("w"):
            # до явления рядом с Господом только родители; перечни «кто низошёл» встречей не считаем
            if t in first or t in NEVER or v["p"] == "P15" or (v["p"] == "P01" and line_of[t] != "house"):
                continue
            # мимолётное упоминание встречей не считаем: герой должен быть заметен в этом периоде
            if presence[t][PIDX[v["p"]]] >= max(2, 0.15 * max(presence[t])):
                first[t] = v["id"]
        for i, x in enumerate(v["k"]):
            for y in v["k"][i + 1:]:
                if line_of[x] != line_of[y]:
                    pair.setdefault(x + "|" + y, v["id"])
    by_id = {v["id"]: v for v in evs}
    for v in evs:
        v["f"] = [t for t in v["k"] if first.get(t) == v["id"]]      # впервые рядом с Господом
        v.pop("w", None)
        v["m"] = sum(1 for k, i in pair.items() if i == v["id"])      # сколько пар сходится впервые

    hs = []
    for h in hist:
        if h.get("period") in PIDX:
            r = h.get("region")
            hs.append({"id": h["id"], "y": h["date"].get("year"), "t": h["title"]["ru"], "p": h["period"],
                       "layer": h["layer"], "r": r if isinstance(r, list) else [r], "k": h.get("kind", "")})
    hs.sort(key=lambda h: (h["y"] or 0))

    world = []
    wf = ROOT / "series" / "world" / "events.yaml"
    for e in (yaml.safe_load(wf.read_text(encoding="utf-8")) if wf.exists() else []):
        a0, a1 = e["year"], e.get("to", e["year"])
        world.append({"id": e["id"], "y": e["year"], "to": e.get("to"), "t": e["title"]["ru"], "x": e["text"],
                      "r": e["region"], "th": e["theme"], "p": [p for p, (b0, b1) in SPAN.items() if a0 <= b1 and a1 >= b0]})

    out = {"periods": [{"id": p, "name": n, "years": y} for p, n, y in PERIODS],
           "lines": [{"id": c, "name": n, "persons": [{"id": t, "name": persons[t]["ru"], "presence": presence[t],
                                                      "first": first.get(t)} for t in tags]} for c, n, tags in LINES],
           "events": [v for v in evs if v["k"]], "history": hs, "world": world,
           "stats": {"events_total": len(evs), "lilas_total": len(lilas), "history_total": len(hs), "world_total": len(world)}}
    d = ROOT / "series" / "data"
    d.mkdir(parents=True, exist_ok=True)
    (d / "crossmap.json").write_text("[\n" + json.dumps(out, ensure_ascii=False) + "\n]\n", encoding="utf-8")
    write_md(out, by_id, persons)
    print(f"событий с героями линий: {len(out['events'])}; узлов (3+ линии): "
          f"{sum(1 for v in out['events'] if len(v['l']) >= 3)}; истории: {len(hs)}")


def write_md(out, by_id, persons):
    name = {p["id"]: p["name"] for l in out["lines"] for p in l["persons"]}
    lname = {l["id"]: l["name"] for l in out["lines"]}
    w = ["# Карта пересечений сюжетных линий", "",
         "Собрано скриптом `series/tools/crossmap.py` из базы лил и истории эпохи; руками не править.",
         "Линия — группа героев (состав в скрипте). Узел — событие базы, где сходятся герои трёх и более линий.",
         "«Впервые с Господом» — первая по порядку базы запись, где герой назван вместе с Махапрабху, в периоде, где герой уже заметен; это подсказка, а не установленная первая встреча: проверять по житию.", ""]
    w += ["## Линии: когда герой входит в повествование", "", "| Линия | Герой | Записей по периодам (P00…P15) | Первое общее событие с Господом |", "|---|---|---|---|"]
    for l in out["lines"]:
        for p in l["persons"]:
            f = by_id.get(p["first"])
            w.append(f"| {l['name']} | {p['name']} | {' '.join(str(n) if n else '·' for n in p['presence'])} | "
                     f"{f['p'] + ': ' + f['t'] if f else '—'} |")
    w += ["", "## Узлы по периодам", ""]
    for per in out["periods"]:
        nodes = [v for v in out["events"] if v["p"] == per["id"] and len(v["l"]) >= 3]
        hist = [h for h in out["history"] if h["p"] == per["id"]]
        wld = [x for x in out["world"] if per["id"] in x["p"]]
        if not nodes and not hist and not wld:
            continue
        w += [f"### {per['id']} · {per['name']}" + (f" ({per['years']})" if per["years"] else ""), ""]
        for v in sorted(nodes, key=lambda v: -len(v["l"]))[:12]:
            fst = f" Впервые с Господом: {', '.join(name[t] for t in v['f'])}." if v["f"] else ""
            w.append(f"- **{v['t']}** — линий {len(v['l'])}: {', '.join(lname[c] for c in v['l'])}. "
                     f"Герои: {', '.join(name[t] for t in v['k'])}.{fst} `{v['id']}`")
        if hist:
            w += ["", "В стране и в мире: " + "; ".join(f"{h['y']} — {h['t']}" for h in hist[:14])
                  + (f" … (всего {len(hist)})" if len(hist) > 14 else "")]
        if wld:
            w += ["", "За пределами Индии: " + "; ".join(f"{x['y']} — {x['t']}" for x in wld)]
        w.append("")
    (ROOT / "series" / "CROSSMAP.md").write_text("\n".join(w) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
