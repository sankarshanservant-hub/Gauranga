# «Как это было» — материальная культура эпохи Шри Чайтаньи

Картотека раздела **GauraLila** (контекст: предметы, явления, события вокруг Гаура-лилы) на сайте и в приложении.
База проверяемых карточек о быте Бенгалии и Ориссы конца XV — первой трети XVI в. Назначение: кликабельные предметы
игры «Гаура-лила» (кодекс «Быт»), сайт, комментарии к житиям. Задание — `TASK.md`.

## Устройство

- `items/*.yaml` — карточки (39 файлов; поле `rubric` — одна из: home, kitchen, dress, rites, town, music, nature, puri,
  travel). `primary/` — переводы первоисточников; `articles/` — статьи; `history/` — события и лица 1480–1540;
  `QUESTIONS.md` — вопросы к специалистам.
- `SOURCES.md` — библиография; `SEARCH-LOG.md` — журнал поиска (и тупики); `research/` — выписки исполнителей
  (`pd-texts.md` — факты из книг в общественном достоянии; `images.md` — изображения и лицензии).
- `img/` — только свободные изображения (PD, CC0, CC-BY, CC-BY-SA, Open Access), до 2 МБ.
- `tools/hgrep.py` — поиск реалий в наших переводах житий; `tools/check.py` — проверка карточек
  (`--json` → `export/items.json`).

## Формат карточки

```yaml
- id: mc-banana-leaf-plate        # не меняется
  title: {ru: "…", en: "…"}
  rubric: kitchen
  era_evidence: hagiography       # epoch | later-reconstruction | hagiography — главный тип свидетельства
  evidence_note: {ru: "…", en: "…"}   # что именно засвидетельствовано и чем; что реконструкция
  text: {ru: "2–5 фраз своими словами", en: "…"}
  hagiography: ["ЧЧ Мадхья 3.43–44", …]   # по нашим переводам
  sources: ["…"]                   # PD-книги (стр.), музеи (номер экспоната)
  images: [{file: "material-culture/img/…", license: "CC0", author: "…", url: "…"}]
  game: {model: "…", where: ["mishra-house/kitchen"], codex: hs_handi, notes: "…"}
  see: [mc-…]                      # связанные карточки (фасеты одной темы — в обе стороны)
  aliases: [mc-…]                  # прежние id слитых сюда карточек (не должны совпадать с действующими id)
  todo: "что проверить"            # необязательно; вопросы к специалисту — в QUESTIONS.md
```

**era_evidence**: `epoch` — есть свидетельство самой эпохи помимо житий (надписи, датированные памятники,
современные тексты вроде «Манаса-мангала» 1494 г.); `hagiography` — известно из житий (указать, раннее или позднее);
`later-reconstruction` — восстановлено по данным XVII–XIX вв. и этнографии. Смешанные случаи разбираются в
`evidence_note`.

**game.codex** — ключ предмета в черновом кодексе игры (`game/web/data/codex.json` на ветке игры), который карточка
заменяет/проверяет. **game.where** — места на карте (`mishra-house/courtyard|kitchen|sutika-ghar|thakur-ghar|
cowshed|backyard|pond|fence|lane`, `ganga-ghat`, `navadvipa/...`).

## Правила

Взгляд изнутри эпохи: как тогда считали и во что верили — без оценок современной науки (решение пользователя,
2026-12-05). Сводные карточки и «удивительные факты» — `items/highlights.yaml` (`kind: highlight`, поле `see` — связанные карточки).

Свои слова; современные книги не цитировать. Гаудия-вайшнавский взгляд: быт — служение, Божество — не «статуя».
Не переносить поздние реалии (чхана-сандеш, перец чили, картофель, блузка-чоли к сари и т. п.) на эпоху без пометки.

## Отчёт (на 2026-12-05)

**Карточек — 588** (`python3 material-culture/tools/check.py`; 0 ошибок, все со ссылками на источник), из них 60 сводных
«Знаете ли вы?» (`kind: highlight`: 55 в `items/highlights.yaml`, 4 в `smarta.yaml`, 1 в `habib.yaml`). Карточки — в 39
файлах `items/*.yaml`; при чистке 2026-12-05 слиты 7 пар дублей (прежние id сохранены в поле `aliases`, выгрузка —
`export/gauralila/aliases.json`), фасеты одной темы связаны полем `see` в обе стороны. Сборник рецептов «Кухня
Махапрабху» — 40 рецептов (`recipes/`). Справочник мер и денег с калькулятором — `units.yaml`, `UNITS.md`. Разобраны
книги: Пиреш т. I–II, Ачая (оба), «The Cult of Jagannath», Das Gupta 1914, Habib (атлас), McCutchion, Michell,
«Хари-бхакти-виласа», «Смрити-таттва» Рагхунанданы, Bhaduri (`research/<код>-facts.md`, всего 58 файлов в `research/`);
первоисточники эпохи — `research/epoch-log.md`. Выгрузка для сайта и приложения — `export/gauralila/`
(`tools/export_gauralila.py`, формат — `export/gauralila/FORMAT.md`). Рубрикатор того, что должно быть кликабельно, и
степень покрытия — `TOPICS.md`. **Вопросы к специалистам** — `QUESTIONS.md`.

Файлы карточек по разобранным источникам: `hbv.yaml` (ХБВ), `smriti.yaml` (Рагхунандана), `smarta.yaml` (смарты и
вайшнавы), `shunya.yaml` («Шунья-пурана»), `chandimangal.yaml` (Мукундарам), `dasgupta.yaml`, `habib.yaml`,
`mccutchion.yaml`, `michell.yaml`, `socform.yaml`, `pires.yaml`, `achaya.yaml`, `costumes.yaml`, `cult.yaml`,
`epoch.yaml`.

**Переводы первоисточников** (`primary/`, только перевод RU + EN): Мукундарам, «Чанди-мангал», изд. 1868 — 7 частей
(`primary/chandimangal/01-kitchen.md` … `07-intro.md`; ссылки в карточках — по печатной нумерации, см. README перевода);
«Шунья-пурана», изд. 1907 — 3 части (`primary/shunya-purana/01-rice.md`, `02-dharma-rites.md`, `03-rushma.md`).
**Статьи:** `articles/smarta-vaishnava.ru.md` / `.en.md` — «Поминальное блюдо для Харидаса» (смарты и вайшнавы). **История:** `history/` — 85 событий
1480–1540 и 40 лиц (`events.yaml`, `persons.yaml`).

| Рубрика | Карточек | epoch / hagiography / later-reconstruction | Файлы |
|---|---|---|---|
| rites — обряды, поклонение, этикет | 148 | 47 / 80 / 21 | rites, worship, etiquette, hbv, smriti, smarta, shunya, chandimangal, dasgupta, life, mccutchion, michell, highlights |
| town — общество, деньги, учёба, здоровье, жизнь | 126 | 51 / 56 / 19 | town, society, health, life, epoch, socform, pires, habib, dasgupta, smriti, smarta, shunya, chandimangal, mccutchion, michell, highlights |
| kitchen — кухня, блюда, рецепты | 81 | 14 / 56 / 11 | kitchen, food, achaya, hbv, smriti, shunya, epoch, puri, highlights |
| nature — флора, фауна, погода | 67 | 7 / 50 / 10 | nature, flora, fauna, weather, habib, socform, smriti, shunya, highlights |
| home — дом, семья, тело, климат | 57 | 10 / 38 / 9 | home, household, body, life, pires, smriti, shunya, chandimangal, highlights |
| dress — одежда, ткани | 49 | 16 / 24 / 9 | dress, dress2, costumes, hbv, dasgupta, epoch, smriti, shunya, chandimangal, highlights |
| travel — путь, регионы | 34 | 11 / 21 / 2 | travel, transport, regions, epoch, habib, pires, socform, smriti, puri, food, chandimangal, highlights |
| puri | 19 | 6 / 11 / 2 | puri, cult, epoch, habib, food, smarta, highlights |
| music | 7 | 1 / 4 / 2 | music, michell, epoch, puri, shunya, highlights |

**Изображения — 50 файлов** в `img/` (≤ 2 МБ), 64 привязки к карточкам: PD (Public Domain Mark Wellcome и PD по сроку) — 38,
CC0 — 14, CC BY — 3, CC BY-SA — 9. Полные сведения (автор, учреждение, шифр, URL, эпоха) — `research/images.md`.
Эпохи: современники Махапрабху — бронзовый Нрисимха Ориссы XV в., фриз XVI в. с паланкином, памятники Гауды (на гравюрах
ок. 1800); ближайшее бенгальское — храмы Бишнупура 1643 и 1655 гг.; остальное — 1786–1900 (реконструкция) и
современные фото традиционных предметов.

**Звуки — 8 файлов** в `audio/` (`research/audio.md`): 7 — radio aporee через archive.org (PD Mark, одна — CC BY-SA 3.0),
1 — Commons (PD). Прослушать на современный шум: гроза (жестяная крыша), гхат Варанаси, майны Дели.

**Расхождения переводов житий с оригиналом** — `research/translation-flags.md` (13 пунктов, для редакторов ЧЧ и ЧБ; сведены и в `QUESTIONS.md`).

**Не найдено / тупики:**
- изображения: трапеза на банановом листе, кансовая посуда, лампада-прадип отдельно, бенгалка в сари на исторической
  гравюре, терракотовые панели с бытом; Met Museum (CC0) — сервер изображений не отдаёт автоматически, 7 предметов
  записаны ссылками (скачать вручную);
- звуки: кукушка-кокила, шакал, бюльбюль, цикада — записи на Commons найдены и лицензии проверены, но Wikimedia
  отвечает 429 (лимит) — скачать вручную по списку в `research/audio.md`; xeno-canto и freesound требуют ключ API;
- тексты: время появления прессованного сандеша; дхенки, шил-нора, кула — только по данным XIX в.; размеры колесниц
  Ратха-ятры; бумага или пальмовый лист в Бенгалии ок. 1500 г.; москитные пологи, отхожие места, игрушки, прачки,
  кузнецы; описание Варанаси XVI в.

**Вопросы к специалистам** (историк Бенгалии, санскритист, бенгалист, знаток ория, специалист по вайшнавской практике,
этнограф) — собраны из `todo` карточек, журналов `research/` и статей в `QUESTIONS.md`, по темам.

**Источники вне житий:** каталог первоисточников эпохи (36 источников, 143 факта) — `research/primary-*.md`;
аннотированная библиография исследований (~60 позиций, 180 фактов, книги по событиям 1480–1540, что купить) —
`research/scholarship*.md`; сводка — `SOURCES.md`.

**Дальше:** ответы специалистов по `QUESTIONS.md`; продолжение переводов «Чанди-мангала» и «Шунья-пураны» (`primary/`);
пополнение базы исторических событий 1480–1540 (`history/`, см. `TOPICS.md` §13 и `research/scholarship.md`).
