# GauraLila — история ок. 1100–1570: события и лица

Часть картотеки GauraLila (контекст вокруг Гаура-лилы). Историческая база — **события 1450–1570** (отдельные — позже), с 2026-12-30 — и предыстория **ок. 1100–1450** и **исторические лица**
Бенгалии, Ориссы и соседних земель (Северная и Южная Индия, португальцы) как фон жизни Шри Чайтаньи (1486–1533/34)
и Его спутников. Исполнитель history, 2026-12-05 (этап 1, этап 2 — расширение, этап 3 — слои, затмения, календарь, теги lila-db). Журнал поиска, тупики и спорные даты — `LOG.md`.

## Файлы
- `events.yaml` — события (`hv-…`), 187 записей (36 — слой `lila`, 151 — `context`); порядок — по ходу времени и
  темам, сортировать по `date`.
- `persons.yaml` — исторические лица (`hp-…`), 133 записи (16 — `lila`, 117 — `context`). Лица, которых нет в
  `lila-db/PERSONS.md`, — полные справки; лица с тегом — **исторические справки** со ссылкой `same_as: "@тег"` (житийная
  биография в них не повторяется: только должности, годы, надписи, хроники).
- `rulers.md` — кто правил в каждой области пути Махапрабху по годам 1486–1534, прочие державы и места маршрута.
- `eclipses.md` — **расчётные затмения** 1450–1570, видимые из Навадвипы и Пури (таблицы, метод, источники); данные —
  `data/eclipses.json`, скрипт — `tools/eclipses.py`.
- `calendar.md` — **расчётный календарь праздников** 1486–1534 (юлианские даты); данные — `data/calendar.json`,
  скрипт — `tools/festivals.py` (общее — `tools/astro.py`; нужен `pip install ephem`).
- `check_history.py` — проверка: `python3 material-culture/history/check_history.py` (0 ошибок).
- `LOG.md` — журнал (источники, тупики, спорные даты, спорные решения о слоях).

## Слои: `lila` и `context`
Каждое событие и каждое лицо имеет поле `layer` (обязательно; проверяет `check_history.py`):
- **`lila`** — сама Гаура-лила: событие, в котором участвует Господь или Его спутники и которое описано в житиях или
  связано с лилой базы через `lila_events` (явление и затмение 1486, Рамакели, темница Санатаны, Чхатрабхога, Пичхалда,
  Гопинатха Паттанаяк, сокрытие Господа, книги Госвами по колофонам, войны Пратапарудры в изложении орийских житий и
  т. п.); лицо — участник лил: имеет тег lila-db и само действует в лилах (Хусейн-шах — `@gauda-sultan`, Рупа и Санатана
  как сановники, Чанд Кази, Пратапарудра, Исмаил Гази, Рамачандра Хан и др.).
- **`context`** — фон эпохи (отдельная тема на сайте): султаны и их перевороты, войны и надписи, португальцы, соседние
  державы, учёные и поэты вне житий. Если фон соприкасается с лилой — связь сохраняется: у событий — `lila_events`, у
  лиц — `lila_links` (события lila-db, где лицо упомянуто или с которыми связаны его события).
Спорные случаи и принятые решения — `LOG.md` («Слои: спорные случаи»). На сайт: `history_events.json` /
`history_persons.json` (все, с полем `layer`), `lila_events_history.json`, `context_events.json`, `lila_persons.json`,
`context_persons.json` (`material-culture/export/gauralila/FORMAT.md`).

## Формат события
```yaml
- id: hv-1509-ismail-gazi-raid      # hv-<год>-<латиница>; не меняется
  layer: lila | context              # слой (см. «Слои»)
  layer: lila | context              # слой (см. «Слои»)
  date: {year: 1509, month: 7, day: 17, precision: exact|year|circa|range, to: 1510}
  title: {ru: "…", en: "…"}
  text: {ru: "3–6 фраз своими словами, изнутри эпохи", en: "…"}
  kind: political | war | religious | cultural | economic | natural | foreign | building
  region: bengal | orissa | north-india | south-india | sea | other     # или список
  persons: ["@prataparudra", hp-husain-shah]   # тег lila-db/PERSONS.md, иначе id из persons.yaml
  places: ["#puri"]                            # только теги lila-db/PLACES.md
  sources: ["Книга, год, страница (через research/<файл> № N — если взято из уже собранных выписок)"]
  hagiography: ["ЧЧ Мадхья 19.17–31"]          # стихи наших переводов; сверено hgrep.py
  lila_events: [ev-…]                          # события lila-db/export/events.json
  items: [mc-…]                                # карточки быта material-culture/items/
  period: P00–P15 | PX                         # по lila-db/PERIODS.md (до 1486 — P01; после 1533 — P15)
  evidence: epoch-source | later-chronicle | scholarship | hagiography | computed
  disputed: {ru: "варианты дат/версий", en: "…"}   # если есть расхождения
```
**evidence:** `epoch-source` — надписи, монеты, датированные постройки и тексты эпохи (Пиреш, Барбоза, Вартема, Бабур,
Виджай Гупта); `later-chronicle` — поздние хроники («Рияз ас-салатин» 1788, «Мадала-панджи», Фириштá через Стюарта
1813, орийские жития); `scholarship` — сводки историков (Sarkar 1948, Banerji 1930, Campos 1919, Eaton 1993) без прямого
первоисточника под рукой; `hagiography` — событие известно прежде всего из житий; `computed` — астрономический расчёт
(затмения; `eclipses.md`).

## Формат лица
```yaml
- id: hp-husain-shah
  layer: lila | context        # участник лил (тег lila-db и действует в лилах) | фон эпохи
  ru: "…"; en: "…"
  life: "годы жизни/правления"
  role: {ru: "…", en: "…"}
  summary: {ru: "3–5 фраз", en: "…"}
  sources: ["…"]
  same_as: "@gauda-sultan"      # тег PERSONS.md: лицо уже есть в базе лил — запись лишь историческая справка
  events: [hv-…]                # заполняется по events.yaml
  lila_links: [ev-…]            # у лиц фона: события lila-db, с которыми лицо связано
```

## Правила
- Свои слова; охраняемые книги (Sarkar HB II 1948, Eaton 1993, Bhaduri 2001, Kulke 1978, Pires 1944) — только факты
  через уже сделанные выписки `research/*-facts.md`, со страницей. PD-книги (Stewart 1813, Campos 1919, Banerji 1930,
  Babur-nama 1922, Riyaz 1902–04) сверены по OCR archive.org (см. `LOG.md`).
- Взгляд изнутри эпохи; о мусульманских правителях — спокойно, по фактам; гаудия-вайшнавский взгляд в местах,
  связанных с Господом и Божеством (Божество не «статуя»; уход Господа — вхождение в вечную лилу).
- Теги лиц и мест — из `lila-db/PERSONS.md`/`PLACES.md`; новые теги для истории внесены туда 2026-12-05 с одобрения
  пользователя (ведущего lila-db) — разделы «Исторические лица эпохи» и «Места исторических событий» в конце реестров.
  Если у лица есть тег, в `persons` событий ставится тег (а не `hp-…`); запись `hp-…` остаётся исторической справкой.
- Лицо со `same_as` считается «упомянутым», если в событиях стоит его тег `@…` (так `check_history.py`).
- Этап 2 (PD-источники, OCR archive.org): Blochmann 1873 (надписи), Gait 1906 (Ассам), Phayre 1883 (Аракан),
  Sewell 1900 (Виджаянагара, Паиш, Нуниш), Erskine 1854, Macauliffe 1909 (Нанак), Westcott 1907 (Кабир); колофоны
  вайшнавских книг — по переводам проекта и `parshadas/facts/*.md`.

## Теги в lila-db (внесены 2026-12-05, решение пользователя)
Лица (раздел PERSONS.md «Исторические лица эпохи»): `@fath-shah`, `@nusrat-shah`, `@govinda-vidyadhara`,
`@gopinath-basu`, `@kalapahar`, `@mukunda-deva-harichandana`, `@nanak`, `@shankaradeva`, `@babur`, `@rana-sanga`,
`@sikandar-lodi`, `@suhungmung`, `@turbak`, `@vira-narasimha`, `@achyuta-raya`, `@ismail-adil-shah`,
`@raghunandana-smarta`, `@sarala-dasa`. Отдельного `@husain-shah` нет: Хусейн-шах — это `@gauda-sultan` (столбец
«Также» уточнён); «владыка Гауды» до явления у Джаянанды (`jcm-0016`) перетегирован в `@fath-shah` (предположительно,
по Бхадури). `@mukundadeva-gangamata` и `@mukunda-deva-harichandana` — разные лица (пометки в обеих строках).
Места (раздел PLACES.md «Места исторических событий»): `#mandaran`, `#ekdala`, `#pandua`, `#teliagarhi`, `#chausa`,
`#panipat`, `#kahalgaon`, `#goa`, `#malacca`, `#calicut`, `#udayagiri-nellore`, `#kondapalle`, `#kamata`, `#bagerhat`,
`#koch-bihar`, `#dimapur`, `#mrauk-u`, `#raichur`, `#maghar`, `#saiyidpur`, `#kharid`, `#barpeta`, `#kamakhya`,
`#khanwa`, `#chakaria`. Не заводились (уже есть): `#simhachalam` → `#simhachala`, `#triveni` → `#saptagrama`,
`#mahaban` → `#gokula` (Махавана). В лилах проставлено: `#mandaran` — `jcm-0084` (путь Господа в Гауду через
«Мандарану»), `@fath-shah` — `jcm-0016`; остальные лица и места в переведённых житиях не встречаются (поиск по
`lila-db/lilas/*.yaml` и переводам) — их теги служат истории и сайту.

## Указатель

### События (187, по датам)

| Дата | id | Событие | Слой | Тип | Регион | Свид. |
|---|---|---|---|---|---|---|
| ок. 1112 | `hv-1112-chodaganga-puri-temple` | Чодаганга строит храм Джаганнатхи в Пури | context | building | orissa | epoch-source |
| ок. 1160 | `hv-1160-vallala-sena-kulinism` | Валлала Сена и чины знатности — кулинизм | context | cultural | bengal | later-chronicle |
| ок. 1185 | `hv-1185-jayadeva-sena-court` | Джаядева и поэты Лакшманы Сены | context | cultural | bengal | hagiography |
| ок. 1190 | `hv-1190-halayudha-brahmana-sarvasva` | Халаюдха, министр-книжник, учит брахманов Ведам | context | cultural | bengal | scholarship |
| ок. 1199 | `hv-1199-bihar-monasteries-fall` | Гибель монастырей Бихара | context | war | north-india | epoch-source |
| ок. 1204 | `hv-1204-nadia-taken` | Восемнадцать всадников: падение Надии | context | war | bengal | epoch-source |
| ок. 1206 | `hv-1206-bakhtiyar-tibet` | Поход в Тибет и смерть Бахтияра | context | war | bengal, other | epoch-source |
| 1243–1255 | `hv-1243-narasimha-besieges-gauda` | Нарасимха Ганга у стен Гауды; храм Солнца в Конарке | context | war | orissa, bengal | epoch-source |
| 1255 | `hv-1255-yuzbak-nadia` | Монета с именем Надии: Юзбак закрепляет город | context | political | bengal | epoch-source |
| ок. 1281 | `hv-1281-tughril-balban` | Мятеж Тугрила и месть Балбана | context | political | bengal | later-chronicle |
| 1298 | `hv-1298-satgaon-triveni` | Саптаграма и Тривени под властью мусульман | context | war | bengal | epoch-source |
| 1303 | `hv-1303-sylhet-shah-jalal` | Шах Джалал и взятие Силхета | context | war | bengal | later-chronicle |
| ок. 1336 | `hv-1336-vijayanagara-founded` | Рождается Виджаянагара | context | political | south-india | scholarship |
| ок. 1346 | `hv-1346-ibn-battuta-bengal` | Ибн Баттута в Бенгалии: «ад, полный благ» | context | foreign | bengal | epoch-source |
| 1342–1352 | `hv-1352-ilyas-shah-unites-bengal` | Шамс-ад-дин Илйас собирает Бенгалию | context | political | bengal | later-chronicle |
| 1353–1354 | `hv-1353-ekdala-siege` | Осада Экдалы: Дели уходит ни с чем | context | war | bengal | later-chronicle |
| 1360–1361 | `hv-1360-firuz-raids-orissa` | Фируз Туглук в Ориссе: первый удар по храму Джаганнатхи | context | war | orissa | later-chronicle |
| 1364–1374 | `hv-1364-adina-mosque` | Адина в Пандуа: мечеть из камней храмов | context | building | bengal | epoch-source |
| 1398.12 | `hv-1398-timur-delhi` | Тимур в Дели | context | war | north-india | scholarship |
| 1390–1410 | `hv-1400-ghiyasuddin-azam` | Гияс-ад-дин Азам: султан перед судьёй | context | political | bengal | later-chronicle |
| ок. 1415 | `hv-1415-ma-huan-bengal` | Китайские корабли и глаза Ма Хуаня | context | foreign | bengal | epoch-source |
| 1410–1418 | `hv-1415-raja-ganesha` | Раджа Ганеша: индус у трона Гауды | context | political | bengal | later-chronicle |
| ок. 1418 | `hv-1418-jalaluddin-jadu` | Джаду становится султаном Джалал-ад-дином | context | political | bengal | later-chronicle |
| 1400–1450 | `hv-1420-vidyapati-chandidasa` | Видьяпати и Чандидас поют о Радхе и Кришне | context | cultural | north-india, bengal | scholarship |
| 1420–1470 | `hv-1420-krittivasa-ramayana` | Криттиваса из Пхулии пересказывает «Рамаяну» по-бенгальски | context | cultural | bengal | scholarship |
| 1434–1435 | `hv-1434-kapilendra-accession` | Капилендра занимает трон Ориссы | context | political | orissa | epoch-source |
| ок. 1437 | `hv-1437-ilyas-shahi-restored` | Дом Илйаса возвращается на трон | context | political | bengal | later-chronicle |
| ок. 1450 | `hv-1450-sarala-mahabharata` | Сарала Дас слагает орийскую «Махабхарату» | context | cultural | orissa | scholarship |
| 1450.04.12 | `hv-1450-kapilendra-gita-govinda-order` | Указ Капилендры о танцах и «Гита-говинде» в храме Джаганнатхи | context | religious | orissa | epoch-source |
| 1459 | `hv-1459-barbak-shah` | Барбак-шах на престоле Гауды; абиссинцы при дворе | context | political | bengal | later-chronicle |
| 1459 | `hv-1459-khan-jahan-bagerhat` | Кончина Хан Джахана — расчистителя Сундарбанов | context | religious | bengal | later-chronicle |
| ок. 1459 | `hv-1459-arakan-chittagong` | Аракан занимает Читтагонг | context | war | bengal, other | later-chronicle |
| ок. 1466 | `hv-1466-kapilendra-ornaments` | Капилендра подносит Джаганнатхе утварь и украшения | context | religious | orissa | epoch-source |
| 1467–1470 | `hv-1467-purushottama-accession` | Смерть Капилендры; на трон Ориссы восходит Пурушоттама | context | political | orissa | epoch-source |
| ок. 1474 | `hv-1474-yusuf-shah` | Юсуф-шах — султан-законовед | context | political | bengal | later-chronicle |
| ок. 1476 | `hv-1476-jaunpur-bahlul` | Бахлул Лоди соединяет Джаунпур с Дели | context | war | north-india | epoch-source |
| ок. 1480 | `hv-1480-srihatta-plague` | Мор в Шрихатте: переселенцы идут в Навадвипу | lila | natural | bengal | hagiography |
| ок. 1480 | `hv-1480-purushottama-kanchi` | Поход Пурушоттамы на Канчи; Сакши-гопала и самоцветный трон в Ориссе | lila | war | orissa, south-india | hagiography |
| ок. 1481 | `hv-1481-fath-shah` | Фатх-шах: тревога в Навадвипе перед явлением | lila | political | bengal | later-chronicle |
| 1486.02 | `hv-1486-drought-advent` | Засуха и дождь в год явления Господа | lila | natural | bengal | hagiography |
| 1486.02.18 | `hv-1486-lunar-eclipse-advent` | Полное лунное затмение в ночь явления Господа | lila | natural | bengal, orissa | computed |
| 1487 | `hv-1487-shahzada-coup` | Евнух Барбак убивает Фатх-шаха и садится на трон | context | political | bengal | later-chronicle |
| 1487 | `hv-1487-saifuddin-firuz` | Малик Андиль становится Сайф-ад-дином Фируз-шахом | context | political | bengal | later-chronicle |
| ок. 1489 | `hv-1489-firuz-minar` | Фируз-минар над Гаудой | context | building | bengal | epoch-source |
| 1489 | `hv-1489-sikandar-lodi` | Сикандар Лоди — султан Дели | context | political | north-india | scholarship |
| 1489–1490 | `hv-1490-deccan-sultanates` | Распад державы Бахмани: Биджапур и Ахмаднагар | context | political | south-india | scholarship |
| ок. 1490 | `hv-1490-mahmud-shah-ii` | Махмуд-шах II: султан без власти | context | political | bengal | later-chronicle |
| ок. 1491 | `hv-1491-muzaffar-shah` | Музаффар-шах — абиссинец-тиран | context | political | bengal | later-chronicle |
| 1493 | `hv-1493-husain-shah-accession` | Воцарение Ала-ад-дина Хусейн-шаха | context | political | bengal | epoch-source |
| ок. 1494 | `hv-1494-plunder-paiks-habshis` | Хусейн-шах наводит порядок: казнь грабителей, роспуск пайков, изгнание абиссинцев | context | political | bengal | later-chronicle |
| ок. 1494 | `hv-1494-ekdala-residence` | Ставка в Экдале: крепость на острове | context | building | bengal | scholarship |
| ок. 1494 | `hv-1494-vijay-gupta-manasa` | Виджай Гупта слагает «Манаса-мангал» | context | cultural | bengal | epoch-source |
| ок. 1495 | `hv-1495-sharqi-refuge-barh-treaty` | Беглый султан Джаунпура в Бенгалии; договор у Барха | context | political | bengal, north-india | scholarship |
| ок. 1495 | `hv-1495-bipradas-manasa-vijaya` | Бипрадас Пиплай: «Манаса-виджая» и путь купца по Ганге | context | cultural | bengal | epoch-source |
| 1495 | `hv-1495-sikandar-jaunpur-kabir` | Сикандар Лоди в Джаунпуре; суд над Кабиром | context | religious | north-india | later-chronicle |
| ок. 1497 | `hv-1497-prataparudra-accession` | Воцарение Пратапарудры | context | political | orissa | epoch-source |
| 1497–1503 | `hv-1502-husain-shah-bihar` | Хусейн-шах в Бихаре: надписи в Монгхире, Бонхаре и Черане | context | political | bengal, north-india | epoch-source |
| 1497 | `hv-1497-suhungmung-accession` | Сухунгмунг — царь ахомов, «Сварга-Нараяна» | context | political | other | later-chronicle |
| 1498–1502 | `hv-1498-kamata-conquest` | Хусейн-шах берёт Камату; неудача в Ассаме | context | war | other | scholarship |
| 1498.05 | `hv-1498-vasco-da-gama` | Васко да Гама в Каликуте | context | foreign | sea, south-india | scholarship |
| 1499.07.17 | `hv-1499-gita-govinda-decree` | Указ Пратапарудры: в храме петь только «Гита-говинду» | context | religious | orissa | epoch-source |
| 1500–1514 | `hv-1500-hindu-officials-court` | Индусы при дворе Хусейн-шаха: Рупа, Санатана и другие | lila | political | bengal | scholarship |
| 1500–1519 | `hv-1500-chhota-sona-masjid` | Малая Золотая мечеть (Чхота-Сона-масджид) | context | building | bengal | epoch-source |
| ок. 1500 | `hv-1500-haridasa-mulukpati` | Харидаса бьют на двадцати двух базарах | lila | religious | bengal | hagiography |
| 1501–1502 | `hv-1502-malda-madrasa-kamata` | Медресе в Малде в память о покорении Камрупа и Каматы | context | building | bengal, other | epoch-source |
| 1501.12.03 | `hv-1501-machain-mosque` | Соборная мечеть в Мачайне (Дакка): надпись Хусейн-шаха | context | building | bengal | epoch-source |
| 1503–1509 | `hv-1505-vira-narasimha-tuluva` | Тулува у власти в Виджаянагаре: Нараса и Вира Нарасимха | context | political | south-india | later-chronicle |
| ок. 1504 | `hv-1504-gauda-orissa-war-begins` | Начало войны Гауды с Ориссой: монеты «покорителя Джаджнагара» | context | war | bengal, orissa | epoch-source |
| ок. 1505 | `hv-1505-varthema-bengal` | Вартема описывает «Бангеллу» | context | foreign | bengal, sea | epoch-source |
| 1505–1512 | `hv-1505-ramananda-governor` | Рамананда Рай — наместник Пратапарудры на Годавари | lila | political | orissa, south-india | hagiography |
| ок. 1505 | `hv-1505-navya-nyaya-didhiti` | Навья-ньяя в Навадвипе: Сарвабхаума и «Дидхити» Рагхунатхи Широмани | context | cultural | bengal | scholarship |
| 1505 | `hv-1505-shah-jalal-sylhet` | Постройка при святилище Шах Джалала в Силхете | context | building | bengal | epoch-source |
| 1505 | `hv-1505-malda-jami-mosque` | Соборная мечеть в Малде | context | building | bengal | epoch-source |
| ок. 1505 | `hv-1505-hijli-taj-khan` | Мусульманская округа в Хиджли у устья Хугли | context | political | bengal, orissa | later-chronicle |
| 1505.07.05 | `hv-1505-kabul-agra-earthquake` | Землетрясение от Кабула до Агры | context | natural | north-india, other | epoch-source |
| ок. 1506 | `hv-1506-nanak-at-puri` | Гуру Нанак у Джаганнатхи (по сикхскому преданию) | context | religious | orissa, north-india | hagiography |
| 1507–1508 | `hv-1508-yusuf-zulaikha-miniatures` | Персидская миниатюра в Гауде: «Юсуф и Зулейха» | context | cultural | bengal | scholarship |
| 1509 | `hv-1509-krishnadeva-accession` | Кришнадева Рая — царь Виджаянагары | context | political | south-india | scholarship |
| 1509 | `hv-1509-ismail-gazi-raid` | Набег Исмаила Гази на Пури; Божества укрыты у Чилики | lila | war | orissa | later-chronicle |
| 1509–1510 | `hv-1509-chand-kazi-kirtan` | Кази Навадвипы запрещает киртан; шествие к его дому | lila | religious | bengal | hagiography |
| ок. 1510 | `hv-1510-mandaran-siege` | Осада Мандарана и измена Говинды Видьядхары | lila | war | bengal, orissa | later-chronicle |
| 1510 | `hv-1510-akhi-sirajuddin-tomb` | Врата гробницы шейха Ахи Сирадж-ад-дина в Гауде | context | building | bengal | epoch-source |
| 1510–1511 | `hv-1510-kavali-plates` | Медные пластины из Кавали: Пратапарудра — «победитель царя Гауды» | context | political | orissa, south-india | epoch-source |
| 1510 | `hv-1510-horses-for-vijayanagara` | Кони для Виджаянагары: посольства португальцев | context | foreign | south-india, sea | later-chronicle |
| ок. 1510 | `hv-1510-chhatrabhoga-border` | Закрытая граница у Чхатрабхоги: Рамачандра Кхан переправляет Господа | lila | war | bengal, orissa | hagiography |
| 1510.11 | `hv-1510-goa-taken` | Португальцы берут Гоа | context | foreign | sea, south-india | scholarship |
| 1511.08 | `hv-1511-malacca-taken` | Падение Малакки; бенгальские купцы теряют рынок | context | foreign | sea | epoch-source |
| ок. 1512 | `hv-1512-golconda-rises` | Голконда — третий сильный сосед Ориссы | context | political | south-india | scholarship |
| 1512 | `hv-1512-gauda-fort-gate` | Новые ворота крепости Гауды | context | building | bengal | epoch-source |
| 1513 | `hv-1513-udayagiri-fall` | Кришнадева Рая берёт Удаягири | context | war | south-india, orissa | epoch-source |
| ок. 1513 | `hv-1513-tripura-chittagong` | Войны с Типперой: запруды на Гумти и потеря Читтагонга | context | war | bengal, other | later-chronicle |
| 1513–1523 | `hv-1513-ahom-chutiya-war` | Ахомы покоряют царство чутиев | context | war | other | later-chronicle |
| 1513–1515 | `hv-1513-udayagiri-balakrishna` | Божество Бала-Кришны из Удаягири в Виджаянагаре | context | religious | south-india, orissa | epoch-source |
| 1513–1565 | `hv-1520-vitthala-temple-hampi` | Храм Виттхалы в Виджаянагаре | context | building | south-india | epoch-source |
| ок. 1513 | `hv-1513-pichhalda-truce` | Перемирие на границе: мусульманский правитель везёт Господа через реку | lila | war | bengal, orissa | hagiography |
| ок. 1513 | `hv-1513-ramakeli-sultan-order` | Махапрабху в Рамакели; султан велит не чинить Ему препятствий | lila | religious | bengal | hagiography |
| 1514–1515 | `hv-1514-sanatana-imprisoned` | Султан у постели Санатаны; поход на Ориссу и темница | lila | political | bengal, orissa | hagiography |
| 1514–1515 | `hv-1514-hajipur-horse-trade` | Кони для султана: Шриканта в Хаджипуре | lila | economic | bengal, north-india | hagiography |
| ок. 1515 | `hv-1515-orissa-famine` | Голод в Ориссе в годы войны | lila | natural | orissa | later-chronicle |
| ок. 1515 | `hv-1515-nusrat-heir` | Царевич Нусрат чеканит монету как наследник | context | political | bengal | epoch-source |
| ок. 1515 | `hv-1515-biswa-singha-koch` | Возвышение Коча: Бишва Сингха | context | political | other | later-chronicle |
| 1515.06.23 | `hv-1515-kondavidu-fall` | Падение Кондавиду; царевич Вирабхадра в плену | lila | war | south-india, orissa | epoch-source |
| ок. 1516 | `hv-1516-barbosa-bengal-orissa` | Барбоза: Орисса воинов и Бенгалия купцов | context | foreign | bengal, orissa, sea | epoch-source |
| 1516–1533 | `hv-1516-gopinatha-pattanayaka-debt` | Долг Гопинатхи Паттанаяка орийской казне | lila | economic | orissa | hagiography |
| 1516–1533 | `hv-1525-ramachandra-khan-ruined` | Разорение Рамачандры Хана за недоимку | lila | economic | bengal | hagiography |
| ок. 1517 | `hv-1517-silveira-chittagong` | Первый португальский флот у Читтагонга: Жуан да Силвейра | context | foreign | bengal, sea | scholarship |
| ок. 1517 | `hv-1517-chittagong-recovered-paragal` | Нусрат и Парагал-хан возвращают Читтагонг; «Махабхарата» по-бенгальски | context | cultural | bengal | scholarship |
| 1517–1519 | `hv-1517-krishnadeva-peace` | Кондапалле, столп в Симхачаламе и мир с Виджаянагарой | lila | war | south-india, orissa | epoch-source |
| ок. 1517 | `hv-1517-rupa-vrindavana` | Рупа Госвами поселяется во Вриндаване | lila | religious | north-india | hagiography |
| ок. 1518 | `hv-1518-kabir-maghar` | Кабир покидает мир в Магхаре | context | religious | north-india | scholarship |
| ок. 1519 | `hv-1519-husain-shah-death` | Смерть Хусейн-шаха; на трон восходит Нусрат-шах | context | political | bengal | epoch-source |
| ок. 1520 | `hv-1520-saptagrama-revenue-farm` | Откуп Саптаграма: двадцать лакхов, двенадцать — в казну | lila | economic | bengal | hagiography |
| ок. 1520 | `hv-1520-saiyidpur` | Бабур разоряет Сайидпур; плач Нанака | context | war | north-india | hagiography |
| 1520.05.19 | `hv-1520-raichur` | Битва при Райчуре: Кришнадева разбивает Исмаила Адил-шаха | context | war | south-india | later-chronicle |
| ок. 1520 | `hv-1520-paes-vijayanagara` | Паиш в Виджаянагаре: праздник Маханавами | context | foreign | south-india | epoch-source |
| ок. 1522 | `hv-1522-golconda-raid` | Набег Голконды на южную Ориссу | context | war | south-india, orissa | scholarship |
| 1523–1524 | `hv-1524-mangalkot-mosque` | Соборная мечеть в Мангалкоте | context | building | bengal | epoch-source |
| ок. 1524 | `hv-1524-nusrat-tirhut-hajipur` | Нусрат-шах берёт Тирхут, Хаджипур и Монгхир | context | war | bengal, north-india | later-chronicle |
| ок. 1526 | `hv-1526-bara-sona-masjid` | Большая Золотая мечеть в Гауде | context | building | bengal | epoch-source |
| 1526 | `hv-1526-babur-rulers-of-hindustan` | Бабур перечисляет государей Индостана | context | political | north-india, bengal, south-india | epoch-source |
| 1526 | `hv-1526-afghans-around-mathura` | Мятежные афганцы вокруг Агры и Матхуры | context | political | north-india | epoch-source |
| 1526 | `hv-1526-ruy-vaz-pereira` | Ежегодный корабль в Бенгалию: Руй Ваш Перейра в Читтагонге | context | foreign | bengal, sea | later-chronicle |
| 1526.04.21 | `hv-1526-panipat` | Панипат: Бабур разбивает Ибрахима Лоди; афганцы бегут в Бенгалию | context | war | north-india | epoch-source |
| ок. 1526 | `hv-1526-ahom-kachari-dimapur` | Поход ахомов на Димапур — кирпичную столицу качари | context | war | other | later-chronicle |
| 1527–1531 | `hv-1527-ahom-gauda-war` | Ахомы отбивают войска Гауды на Брахмапутре | context | war | bengal, other | later-chronicle |
| 1527.03.17 | `hv-1527-khanwa` | Битва при Кханве: Бабур разбивает Рану Сангу | context | war | north-india | epoch-source |
| 1527.04.29 | `hv-1527-sikandarpur-kharid` | Мечеть в Сикандарпуре: Нусрат-шах на Гхагре | context | political | bengal, north-india | epoch-source |
| 1528–1529 | `hv-1528-melo-captivity` | Мартин Афонсу де Мелу в плену у бенгальского наместника | context | foreign | bengal, sea | scholarship |
| 1529–1530 | `hv-1530-achyuta-accession` | Смерть Кришнадевы; на трон Виджаянагары восходит Ачьюта | context | political | south-india | later-chronicle |
| 1529.05.06 | `hv-1529-ghaghra` | Битва на Гогре и мир Бабура с Нусрат-шахом | context | war | bengal, north-india | epoch-source |
| ок. 1530 | `hv-1530-kadam-rasul` | Кадам-расул: след стопы Пророка в Гауде | context | building | bengal | epoch-source |
| 1530 | `hv-1530-saptagram-mosque` | Соборная мечеть Нусрат-шаха в Саптаграме | context | building | bengal | epoch-source |
| 1530.12 | `hv-1530-babur-death` | Смерть Бабура; на престол восходит Хумаюн | context | political | north-india | later-chronicle |
| 1531 | `hv-1531-min-bin-arakan` | Мин Бин на троне Аракана; первые европейские корабли | context | political | other, sea | later-chronicle |
| 1532 | `hv-1532-nusrat-death` | Нусрат-шах убит у гробницы отца | context | political | bengal | later-chronicle |
| 1532 | `hv-1532-vidagdha-madhava` | Рупа Госвами завершает «Видагдха-мадхаву» в Гокуле | lila | cultural | north-india | epoch-source |
| 1532–1564 | `hv-1550-vijaya-manikya-tripura` | Трипура при Виджая Маникье | context | political | bengal, other | later-chronicle |
| 1532–1533 | `hv-1532-turbak-invasion` | Поход Турбака в Ассам и его гибель | context | war | bengal, other | later-chronicle |
| ок. 1533 | `hv-1533-melo-embassy-seized` | Посольство Мелу схвачено в Читтагонге | context | foreign | bengal, sea | scholarship |
| ок. 1533 | `hv-1533-kalna-inscription` | Надпись Фируз-шаха III в Калне | context | building | bengal | epoch-source |
| ок. 1533 | `hv-1533-govinda-first-temple` | Первый храм Говинды во Вриндаване | lila | building | north-india | scholarship |
| ок. 1533 | `hv-1533-mahaprabhu-disappearance` | Сокрытие Махапрабху в Пури | lila | religious | orissa | hagiography |
| ок. 1534 | `hv-1534-chittagong-burned` | Португальцы жгут Читтагонг | context | foreign | bengal, sea | scholarship |
| ок. 1534 | `hv-1534-surajgarh` | Шер-хан громит бенгальское войско в Бихаре | context | war | bengal, north-india | later-chronicle |
| ок. 1535 | `hv-1535-teliagarhi-portuguese` | Португальцы обороняют проходы Телиагархи | context | war | bengal, sea | scholarship |
| ок. 1535 | `hv-1535-chaitanya-bhagavata` | Вриндаван Дас пишет «Чайтанья-бхагавату» | lila | cultural | bengal | scholarship |
| 1536–1537 | `hv-1536-portuguese-customs-houses` | Первые поселения португальцев: таможни Читтагонга и Саптаграма | context | foreign | bengal, sea | scholarship |
| 1537 | `hv-1537-lalita-madhava` | «Лалита-мадхава» завершена в Бхадраване | lila | cultural | north-india | epoch-source |
| 1538 | `hv-1538-humayun-jannatabad` | Хумаюн в Гауде: «город рая» и три месяца праздности | context | political | bengal | later-chronicle |
| 1538.04.06 | `hv-1538-gauda-falls` | Падение Гауды: Шер-хан берёт столицу | context | war | bengal | scholarship |
| 1539.06 | `hv-1539-chausa` | Чауса: Шер-хан разбивает Хумаюна | context | war | north-india | later-chronicle |
| ок. 1539 | `hv-1539-nanak-death` | Кончина Гуру Нанака в Картарпуре | context | religious | north-india | scholarship |
| ок. 1540 | `hv-1540-prataparudra-death` | Кончина Пратапарудры | lila | political | orissa | scholarship |
| ок. 1540 | `hv-1540-naranarayana-koch` | Нара-Нараяна и Чиларай: расцвет Коча | context | political | other | later-chronicle |
| 1540–1568 | `hv-1550-shankaradeva-barpeta` | Шанкарадева проповедует бхакти в Ассаме | context | religious | other | scholarship |
| ок. 1541 | `hv-1541-govinda-vidyadhara-usurps` | Говинда Видьядхара истребляет род Пратапарудры | context | political | orissa | later-chronicle |
| ок. 1541 | `hv-1541-hari-bhakti-vilasa` | «Хари-бхакти-виласа» — вайшнавская смрити | lila | religious | north-india | scholarship |
| 1541 | `hv-1541-bhakti-rasamrita-sindhu` | «Бхакти-расамрита-синдху» завершена в Гокуле | lila | cultural | north-india | epoch-source |
| 1541–1545 | `hv-1541-sher-shah-road` | Шер-шах строит большую дорогу от Сонаргаона до Инда | context | economic | bengal, north-india | later-chronicle |
| ок. 1542 | `hv-1542-satgaon-sur` | Саптаграм под властью Суров | context | economic | bengal | scholarship |
| 1542 | `hv-1542-sadashiva-rama-raya` | Садашива на троне, Рама Рая у власти | context | political | south-india | scholarship |
| ок. 1542 | `hv-1542-karnapura-mahakavya` | Кави Карнапура завершает «Чайтанья-чарита-махакавью» | context | cultural | bengal | epoch-source |
| 1545–1546 | `hv-1545-golconda-orissa-raghu-bhanja` | Голконда на юге, мятеж Рагху Бханджи на севере | context | war | orissa, south-india | later-chronicle |
| 1545.05 | `hv-1545-sher-shah-death` | Гибель Шер-шаха под Калинджаром | context | political | north-india | later-chronicle |
| 1546 | `hv-1546-radha-kunda-excavation` | Радха-кунда и Шьяма-кунда обретают берега и воду | lila | building | north-india | scholarship |
| 1549–1559 | `hv-1557-bhoi-strife` | Смуты династии Бхои: Чакрапратапа, Нарасимха и Рагхурама Джена | context | political | orissa | later-chronicle |
| ок. 1550 | `hv-1550-ganga-shifts-east` | Ганга уходит на восток: мелеет Бхагиратхи, растёт Падма | context | natural | bengal | scholarship |
| 1554 | `hv-1554-brihad-vaishnava-toshani` | Санатана завершает «Вайшнава-тошани» на Десятую песнь | lila | cultural | north-india | later-chronicle |
| ок. 1555 | `hv-1555-raghunandana-tattva` | Рагхунандана составляет «Аштавимшати-таттву» | context | religious | bengal | scholarship |
| 1556.01 | `hv-1556-akbar-accession` | Воцарение Акбара | context | political | north-india | later-chronicle |
| ок. 1559 | `hv-1559-mukunda-deva` | Мукунда-дева Харичандана — последний независимый царь Ориссы | context | political | orissa | epoch-source |
| 1560 | `hv-1560-sur-jajpur-mint` | Суры Бенгалии доходят до Джаджпура; гхат Мукунды в Тривени | context | war | bengal, orissa | epoch-source |
| 1565 | `hv-1565-kamakhya-rebuilt` | Храм Камакхьи на Нилачале восстановлен | context | building | other | epoch-source |
| 1565–1568 | `hv-1565-akbar-govinda-grants` | Дары Акбара храму Говинды и фирман Дживе Госвами | lila | religious | north-india | scholarship |
| 1565.01.23 | `hv-1565-talikota` | Битва при Талликоте и гибель Виджаянагары | context | war | south-india | later-chronicle |
| 1568 | `hv-1568-kalapahar-orissa-falls` | Падение Ориссы; Калапахар в Пури | context | war | orissa | later-chronicle |
| 1572 | `hv-1572-chaitanya-chandrodaya` | Кави Карнапура завершает драму «Чайтанья-чандродая» | context | cultural | bengal, orissa | epoch-source |
| 1580–1600 | `hv-1580-books-stolen-vishnupura` | Книги Госвами похищены в Вишнупуре; царь Вира Хамбир становится вайшнавом | lila | religious | bengal | hagiography |
| 1580–1600 | `hv-1580-kheturi-festival` | Великий праздник в Кхетури | lila | religious | bengal | hagiography |
| 1590 | `hv-1590-govindadeva-temple` | Ман Сингх возводит храм Говинда-девы | context | building | north-india | epoch-source |
| 1590 | `hv-1590-vira-hambira-akbarnama` | Вира Хамбир в «Акбар-наме» | context | war | bengal, orissa | epoch-source |
| 1608–1613 | `hv-1608-vira-hambira-submits` | Вира Хамбир покоряется шейху Камалу | context | political | bengal | epoch-source |
| 1622–1665 | `hv-1622-bishnupur-temples` | Храмы Бишнупура: от Маллешвара до Мадана-гопалы (1622–1665) | context | building | bengal | epoch-source |
| 1669 | `hv-1669-govindadeva-leaves-vrindavana` | Говинда-дева покидает Вриндаван | context | religious | north-india | scholarship |
| 1694–1758 | `hv-1694-bishnupur-temples-late` | Поздние храмы Бишнупура и цари-поэты (1694–1758) | context | building | bengal | epoch-source |
| 1740–1749 | `hv-1740-maratha-raids-bishnupur` | Набеги маратхов-барги на Бишнупур; предание о Мадана-мохане | context | war | bengal | later-chronicle |
| 1765 | `hv-1765-holwell-bishnupur` | Холвелл насчитывает 360 храмов Бишнупура | context | cultural | bengal | epoch-source |

### Лица (133)

| id | Лицо | Годы | Роль | Слой | same_as |
|---|---|---|---|---|---|
| `hp-barbak-shah` | Рукн-ад-дин Барбак-шах | правил ок. 1459–1474 | султан Бенгалии из дома Илйас-шахов | context |  |
| `hp-yusuf-shah` | Шамс-ад-дин Юсуф-шах | правил ок. 1474–1481 | султан Бенгалии, сын Барбак-шаха | context |  |
| `hp-fath-shah` | Джалал-ад-дин Фатх-шах | правил ок. 1481–1487; убит в 1487 | султан Бенгалии; правил в годы перед явлением Господа | context | @fath-shah |
| `hp-sultan-shahzada` | Султан Шахзада (евнух Барбак) | правил 1487, около 8 месяцев | старший евнух, захвативший трон Гауды | context |  |
| `hp-saifuddin-firuz` | Сайф-ад-дин Фируз-шах (Малик Андиль) | правил 1487–ок. 1490 | абиссинский полководец, султан Бенгалии | context |  |
| `hp-mahmud-shah-ii` | Насир-ад-дин Махмуд-шах II | правил ок. 1490–1491 | номинальный султан Бенгалии | context |  |
| `hp-muzaffar-shah` | Шамс-ад-дин Музаффар-шах (Сиди Бадр «Дивана») | правил ок. 1491–1493 | последний абиссинский султан Бенгалии | context |  |
| `hp-husain-shah` | Ала-ад-дин Хусейн-шах (Сейид Хусейн; в житиях — Хусейн Хан, «Набоб Хусейн Шах», «владыка Гауды») | правил 1493/94–1519 | султан Бенгалии при Махапрабху, основатель династии Хусейн-шахи | lila | @gauda-sultan |
| `hp-prince-daniyal` | Царевич Даниял | кон. XV — нач. XVI в. | сын Хусейн-шаха, полководец и посол | context |  |
| `hp-nilambar-kamata` | Ниламбар, раджа Камата | правил в последней четверти XV в.; низложен ок. 1498–1502 | последний царь Камата из рода кхенов | context |  |
| `hp-vijay-gupta` | Виджай Гупта | кон. XV в.; поэма — ок. 1494 | бенгальский поэт из Барисала, автор «Манаса-мангала» («Падма-пураны») | context |  |
| `hp-bipradas-piplai` | Бипрадас Пиплай | кон. XV в.; поэма — 1495 | бенгальский поэт, автор «Манаса-виджаи» | context |  |
| `hp-sikandar-lodi` | Сикандар Лоди | правил 1489–1517 | афганский султан Дели | context | @sikandar-lodi |
| `hp-husain-sharqi` | Хусейн-шах Шарки | правил в Джаунпуре 1458–1479; ум. ок. 1505 в Бенгалии | последний султан Джаунпура, беглец при дворе Гауды | context |  |
| `hp-vasco-da-gama` | Васко да Гама | ок. 1469–1524 | португальский мореплаватель, открывший морской путь в Индию | context |  |
| `hp-albuquerque` | Афонсу де Албукерки | ок. 1453–1515; губернатор португальской Индии 1509–1515 | строитель португальской морской державы на Востоке | context |  |
| `hp-tome-pires` | Томе Пиреш | ок. 1465 – ок. 1540; в Малакке 1512–1515 | португальский аптекарь и счетовод, автор «Сума ориенталь» | context |  |
| `hp-varthema` | Лодовико ди Вартема | ок. 1470 – 1517; на Востоке 1503–1508 | итальянский путешественник | context |  |
| `hp-quli-qutb-shah` | Султан Кули Кутб-шах | правил в Голконде ок. 1512–1543 | основатель династии Кутб-шахов Голконды | context |  |
| `hp-govinda-vidyadhara` | Говинда Видьядхара | ум. ок. 1549; правил Ориссой ок. 1541–1549 | министр и полководец Пратапарудры, основатель династии Бхои | context | @govinda-vidyadhara |
| `hp-gopinath-basu` | Гопинатх Басу (Пурандар-хан) | кон. XV — нач. XVI в. | визирь Хусейн-шаха, каястх | context | @gopinath-basu |
| `hp-nusrat-shah` | Насир-ад-дин Нусрат-шах (Насрат-шах) | правил 1519–1532 (монеты наследника с 1515) | султан Бенгалии, сын Хусейн-шаха | context | @nusrat-shah |
| `hp-dhanya-manikya` | Дханья Маникья | правил в Трипуре ок. 1490–1515 | царь Трипуры (Типперы) | context |  |
| `hp-paragal-khan` | Парагал-хан | нач. XVI в. | полководец Хусейн-шаха, наместник Читтагонга, покровитель бенгальской «Махабхараты» | context |  |
| `hp-joao-de-silveira` | Жуан да Силвейра | нач. XVI в.; в Бенгалии 1517–1518 | португальский капитан, первая посланная в Бенгалию экспедиция | context |  |
| `hp-duarte-barbosa` | Дуарте Барбоза | ок. 1480 – 1521 | португальский писец и переводчик в Кананоре, автор «Книги» об индийских берегах | context |  |
| `hp-makhdum-i-alam` | Махдум-и-Алам | ум. ок. 1533 | зять Нусрат-шаха, наместник Хаджипура | context |  |
| `hp-firuz-shah-iii` | Ала-ад-дин Фируз-шах (III) | правил 1532–1533, около трёх месяцев | султан Бенгалии, сын Нусрат-шаха | context |  |
| `hp-mahmud-shah-iii` | Гияс-ад-дин Махмуд-шах (III) | правил 1533–1538; ум. 1538 | последний независимый султан Бенгалии из Хусейн-шахи | context |  |
| `hp-babur` | Захир-ад-дин Мухаммад Бабур | 1483–1530; падишах Индостана 1526–1530 | основатель империи Великих Моголов, автор записок «Бабур-наме» | context | @babur |
| `hp-humayun` | Насир-ад-дин Хумаюн | 1508–1556; падишах 1530–1540 и 1555–1556 | второй Великий Могол | context |  |
| `hp-ibrahim-lodi` | Ибрахим Лоди | правил 1517–1526; погиб при Панипате | последний султан Дели из династии Лоди | context |  |
| `hp-mahmud-lodi` | Махмуд Лоди | ум. ок. 1542 | брат Ибрахима Лоди, вождь афганцев после Панипата | context |  |
| `hp-sher-shah` | Шер-шах Сур (Шер-хан) | ок. 1486–1545; падишах 1540–1545 | афганский правитель Бихара, завоеватель Бенгалии и Индостана | context |  |
| `hp-martim-afonso-de-melo` | Мартин Афонсу де Мелу (Жузарте) | в Бенгалии 1528–1529 и 1533–1536 | португальский капитан, пленник и затем советник бенгальского султана | context |  |
| `hp-islam-shah-sur` | Ислам-шах Сур (Салим-шах) | правил 1545–1553 | падишах из династии Суров, сын Шер-шаха | context |  |
| `hp-akbar` | Джалал-ад-дин Акбар | 1542–1605; падишах с 1556 | третий Великий Могол | context | @akbar |
| `hp-sulaiman-karrani` | Сулейман Каррани | правил Бенгалией 1563/65–1572 | афганский султан Бенгалии, завоеватель Ориссы | context |  |
| `hp-kalapahar` | Калапахар | ум. ок. 1583 | афганский военачальник Сулеймана Каррани | context | @kalapahar |
| `hp-mukunda-deva-harichandana` | Мукунда-дева Харичандана | правил ок. 1557/59–1568 | последний независимый царь Ориссы | context | @mukunda-deva-harichandana |
| `hp-rupa-dabir-khas` | Рупа (Дабир Кхас, «личный секретарь») | ок. 1489/93 – ок. 1564 (по преданию); на службе в Гауде до 1514 | дабир-и-хас — личный секретарь султана Хусейн-шаха; позднее Рупа Госвами | lila | @rupa-gosvami |
| `hp-sanatana-sakar-mallik` | Санатана (Сакар Маллик) | ок. 1488 – ок. 1558 (по преданию); на службе в Гауде до 1514 | сановник Хусейн-шаха с титулом «сакар маллик»; позднее Санатана Госвами | lila | @sanatana-gosvami |
| `hp-mukunda-physician` | Мукунда Дас — лекарь султана | кон. XV — нач. XVI в. | личный лекарь (вайдья) Хусейн-шаха из Шрикханды | lila | @mukunda-dasa |
| `hp-keshava-chhatri` | Кешава Чхатри (Кешава Хан) | кон. XV — нач. XVI в. | начальник телохранителей Хусейн-шаха | lila | @keshava-vasu |
| `hp-anup-mint` | Ануп — глава монетного двора | нач. XVI в. | индус, ведавший монетным двором Хусейн-шаха | context |  |
| `hp-gaur-mallik` | Гаур Маллик | нач. XVI в. | полководец Хусейн-шаха, индус | context |  |
| `hp-ismail-gazi` | Исмаил Гази («Сурастхана» орийской хроники) | нач. XVI в.; набег на Пури — 1509 | полководец Хусейн-шаха, разоритель Пури | lila | @ismail-gazi |
| `hp-khan-jahan-ali` | Хан Джахан (Хан Джахан Али) | ум. 1459 | воин-подвижник, расчиститель Сундарбанов, святой Багерхата | context |  |
| `hp-khalis-khan` | Халис-хан | нач. XVI в.; надпись 1505 | хранитель гардероба султана, полководец и вазир Муаззамабада (Силхет) | context |  |
| `hp-taj-khan-hijli` | Тадж-хан Маснад-и-Али | ок. 1505 | основатель мусульманского владения в Хиджли | context |  |
| `hp-chand-kazi-hist` | Чанд Кази — кази Навадвипы | кон. XV — нач. XVI в. | кази (судья и блюститель порядка) Навадвипы при Хусейн-шахе | lila | @chand-kazi |
| `hp-hiranya-majumdar` | Хиранья Маджумдар | кон. XV — сер. XVI в. | откупщик податей Саптаграма (маджумдар), дядя Рагхунатхи Даса | lila | @hiranya-majumdar |
| `hp-govardhana-majumdar` | Говардхана Маджумдар | кон. XV — сер. XVI в. | откупщик податей Саптаграма, отец Рагхунатхи Даса Госвами | lila | @govardhana-majumdar |
| `hp-buddhimanta-khan` | Буддхиманта Кхан | кон. XV — нач. XVI в. | богатый горожанин Навадвипы с султанским титулом «хан» | lila | @buddhimanta-khan |
| `hp-ramachandra-khan-chhatrabhoga-hist` | Рамачандра Хан — правитель Чхатрабхоги | нач. XVI в.; встреча с Господом — 1510 | индус-наместник султана на пограничной переправе Чхатрабхога | lila | @ramachandra-khan-chhatrabhoga |
| `hp-ramachandra-khan-benapol` | Рамачандра Хан из Бенапола | нач. XVI в. | заминдар Бенапола (Джессор), разорённый за недоимку | lila | @ramachandra-khan |
| `hp-pichhalda-governor` | Мусульманский правитель пограничья (до Пичхалды) | ок. 1513 | наместник Гауды на южной границе с Ориссой | lila | @yavana-governor-pichhalda |
| `hp-suhungmung` | Сухунгмунг (Сварга-Нараяна, «Дихингия-раджа») | правил 1497–1539 | царь ахомов (Верхний Ассам) | context | @suhungmung |
| `hp-suklenmung` | Суклен (Сукленмунг) | царевич при Сухунгмунге; царь ахомов 1539–1552 | сын и преемник Сухунгмунга, полководец | context |  |
| `hp-turbak` | Турбак | ум. 1533 | полководец Гауды, вторгшийся в землю ахомов | context | @turbak |
| `hp-biswa-singha` | Бишва Сингха (Бишу) | правил ок. 1515 – ок. 1540 | основатель царства Коч (Коч-Бихар) | context |  |
| `hp-naranarayana` | Нара-Нараяна (Малла-дев) | правил ок. 1540–1587 | царь Коча, покровитель учёных и Шанкарадевы | context |  |
| `hp-chilarai` | Чиларай (Шукладхваджа) | ум. ок. 1571 | главнокомандующий Коча, брат Нара-Нараяны | context |  |
| `hp-shankaradeva` | Шанкарадева | по преданию 1449–1569 | вайшнавский проповедник и поэт Ассама | context | @shankaradeva |
| `hp-min-bin` | Мин Бин (Мен Бенг) | правил 1531–1554 | царь Аракана в Мраук-У | context |  |
| `hp-kapilendra-hist` | Капилендра-дева (Капилешвара) | правил ок. 1435–1467 | основатель династии Сурьяванши в Ориссе | context | @kapilendra |
| `hp-prataparudra-hist` | Пратапарудра-дева | правил 1497–1540 | гаджапати Ориссы | lila | @prataparudra |
| `hp-sarala-dasa` | Сарала Дас | сер. XV в. | поэт, автор орийской «Махабхараты» | context | @sarala-dasa |
| `hp-chakrapratapa` | Чакрапратапа | правил ок. 1549–1557 | второй царь Ориссы из династии Бхои | context |  |
| `hp-raghu-bhanja` | Рагху Бханджа Чхота Рая | сер. XVI в. | князь из рода Бханджа, мятежник | context |  |
| `hp-ghiyasuddin-jalal-shah-sur` | Гияс-ад-дин Джалал-шах Сур | правил Бенгалией ок. 1560–1563 | султан Бенгалии из афганского рода Суров | context |  |
| `hp-krishnadeva-hist` | Кришнадева Рая | правил 1509–1529/30 | царь Виджаянагары из династии Тулува | context | @krishnadeva-raya |
| `hp-saluva-narasimha-hist` | Салува Нарасимха | ум. ок. 1490–93 | правитель Виджаянагары, основатель династии Салува | context | @saluva-narasimha |
| `hp-vira-narasimha` | Вира Нарасимха (Тулува) | правил ок. 1503–1509 | царь Виджаянагары, старший брат Кришнадевы | context | @vira-narasimha |
| `hp-achyuta-raya` | Ачьюта Рая | правил 1529/30–1542 | царь Виджаянагары, брат Кришнадевы | context | @achyuta-raya |
| `hp-rama-raya` | Рама Рая (Арвиду) | ум. 23 января 1565 | фактический правитель Виджаянагары при Садашиве | context |  |
| `hp-yusuf-adil-shah` | Юсуф Адил-шах | правил Биджапуром 1489–1510 | основатель султаната Биджапур | context |  |
| `hp-ismail-adil-shah` | Исмаил Адил-шах | правил Биджапуром 1510–1534 | султан Биджапура | context | @ismail-adil-shah |
| `hp-mahmud-shah-bahmani` | Махмуд-шах II Бахмани | правил 1482/83–1518 | последний значимый султан Бахмани | context |  |
| `hp-ahmad-nizam-shah` | Ахмад Низам-шах | правил Ахмаднагаром 1490–1508 | основатель султаната Ахмаднагар | context |  |
| `hp-domingos-paes` | Домингуш Паиш | в Виджаянагаре ок. 1520–22 | португальский путешественник | context |  |
| `hp-fernao-nuniz` | Фернан Нуниш | в Виджаянагаре ок. 1535–37 | португальский торговец конями, хронист Виджаянагары | context |  |
| `hp-bahlul-lodi` | Бахлул Лоди | правил Дели 1451–1489 | султан Дели, основатель династии Лоди | context |  |
| `hp-kabir-hist` | Кабир | ок. 1440 – ок. 1518 (по Уэсткотту) | святой-поэт из Каши, ткач | context | @kabir |
| `hp-bodhan` | Бодхан (Джодхан), пандит | казнён ок. 1490-х | брахман, казнённый Сикандаром Лоди | context |  |
| `hp-nanak` | Гуру Нанак | 1469 – 1538/39 | основатель сикхской традиции | context | @nanak |
| `hp-rana-sanga` | Рана Санга (Санграма Сингх) | правил Меваром 1508–1528 | раджпутский государь Читора | context | @rana-sanga |
| `hp-muzaffar-shah-gujarat` | Музаффар-шах II Гуджаратский | правил 1511–1526 | султан Гуджарата | context |  |
| `hp-mahmud-khilji-malwa` | Махмуд II Хилджи Малвский | правил 1511–1531 | султан Малвы (Манду) | context |  |
| `hp-joao-coelho` | Жуан Коэлью | в Бенгалии ок. 1516–1518 | португальский посланец, первым достигший Читтагонга | context |  |
| `hp-lopo-soares` | Лопу Соариш ди Албергария | губернатор Португальской Индии 1515–1518 | губернатор, пославший Силвейру в Бенгалию | context |  |
| `hp-ruy-vaz-pereira` | Руй Ваш Перейра | в Бенгалии 1526 | капитан ежегодного корабля в Бенгалию | context |  |
| `hp-shihabuddin-merchant` | Ходжа Шихаб-ад-дин | в Бенгалии ок. 1526–1533 | персидский купец Читтагонга | context |  |
| `hp-khuda-bakhsh-khan` | Худа-Бахш-хан (Кодавашкан) | наместник Чакарии ок. 1528 | наместник Чакарии к югу от Читтагонга | context |  |
| `hp-nuno-da-cunha` | Нуну да Кунья | губернатор Португальской Индии 1529–1538 | губернатор, при котором португальцы утвердились в Бенгалии | context |  |
| `hp-antonio-da-silva-menezes` | Антониу да Силва Менезеш | в Бенгалии 1534 | капитан карательного флота | context |  |
| `hp-diogo-rebelo` | Диогу Ребелу | в Бенгалии 1535–36 | португальский капитан, первым поднявшийся по Хугли | context |  |
| `hp-maladhar-basu` | Малладхар Басу (Гунараджа-хан) | XV в.; поэма — 1473–1480 | поэт из Кулинаграмы, автор «Шри Кришна-виджаи» | context | @gunaraja-khan |
| `hp-raghunatha-shiromani-hist` | Рагхунатха Широмани | кон. XV – XVI в. | логик Навадвипы, автор «Дидхити» | context | @raghunatha-shiromani |
| `hp-raghunandana-smarta` | Рагхунандана Бхаттачарья (смарта) | XVI в. | законовед Навадвипы, автор «Двадцати восьми таттв» | context | @raghunandana-smarta |
| `hp-basoahpyu` | Басоахпью (Калима-шах) | правил Араканом с ок. 1459 | царь Аракана, захвативший Читтагонг | context |  |
| `hp-vijaya-manikya` | Виджая Маникья | XVI в.; правил ок. 1532–1564 | царь Трипуры | context |  |
| `hp-vira-hambira-hist` | Вира Хамбир (Харичарана Дас) | правил ок. последнего десятилетия XVI — второго десятилетия XVII в. | царь Малла в Вишнупуре (Маллабхум), ученик Шринивасы Ачарьи | lila | @vira-hambira |
| `hp-hemalata-hist` | Хемалата Тхакурани | XVII в. | дочь Шринивасы Ачарьи, глава его общины | lila | @hemalata |
| `hp-adi-malla` | Ади Малла | легендарный основатель (по преданию VII–VIII в.) | родоначальник царей Малла | context |  |
| `hp-raghunatha-singh-malla` | Рагхунатх Сингх I | правил ок. 1627–1656 | царь Малла, сын Виры Хамбира | context |  |
| `hp-gopala-singh-malla` | Гопал Сингх | правил 1713–1752 | царь Малла, поэт-вайшнав | context |  |
| `hp-chaitanya-singh-malla` | Чайтанья Сингх | правил 1752/53–1802 | царь Малла, сочинитель киртанов | context |  |
| `hp-man-singh` | Ман Сингх I Качхваха | 1550–1614 | раджа Амбера, военачальник Акбара | context |  |
| `hp-holwell` | Джон Зефания Холвелл | 1711–1798 | чиновник Ост-Индской компании, автор сочинений об индусах | context |  |
| `hp-vallala-sena` | Валлала Сена (Баллал Сен) | правил ок. 1159–1179 | царь Бенгалии из дома Сенов | context |  |
| `hp-lakshmana-sena-hist` | Лакшмана Сена | правил ок. 1179–1206 | царь Бенгалии; последний, кто держал двор в Навадвипе | context | @lakshmana-sena |
| `hp-halayudha-sena` | Халаюдха, министр Лакшманы Сены | кон. XII в. | министр и главный судья, знаток Вед | context |  |
| `hp-bakhtiyar-khalji` | Мухаммад Бахтияр Халджи | ум. 1206 | тюркский военачальник, завоеватель Бихара и Гауды | context |  |
| `hp-chodaganga` | Анантаварман Чодаганга | правил 1078 – ок. 1147 | царь из дома Восточных Гангов, строитель храма Джаганнатхи | context |  |
| `hp-narasimha-i-ganga` | Нарасимха I (Лангула Нарасимха) | правил ок. 1238–1264 | царь Ориссы, строитель Конарка | context |  |
| `hp-yuzbak` | Мугис-ад-дин Юзбак | ум. 1257 | наместник Гауды, объявивший себя султаном | context |  |
| `hp-tughril` | Тугрил (султан Мугис-ад-дин) | убит ок. 1281 | наместник Бенгалии, восставший против Дели | context |  |
| `hp-balban` | Гияс-ад-дин Балбан | правил 1266–1287 | султан Дели | context |  |
| `hp-shah-jalal` | Шах Джалал | ум. ок. 1346 | дервиш, чтимый как святой Силхета | context |  |
| `hp-ibn-battuta` | Ибн Баттута | 1304 – ок. 1369 | марокканский путешественник | context |  |
| `hp-ma-huan` | Ма Хуань | ок. 1380 – ок. 1460 | китайский толмач-мусульманин в плаваниях Чжэн Хэ | context |  |
| `hp-ilyas-shah` | Шамс-ад-дин Илйас-шах | правил ок. 1342–1358 | первый султан всей Бенгалии | context |  |
| `hp-firuz-tughluq` | Фируз-шах Туглук | правил 1351–1388 | султан Дели | context |  |
| `hp-sikandar-shah-bengal` | Сикандар-шах | правил ок. 1358–1390 | султан Бенгалии, строитель Адины | context |  |
| `hp-ghiyasuddin-azam` | Гияс-ад-дин Азам-шах | правил ок. 1390–1410 | султан Бенгалии | context |  |
| `hp-timur` | Тимур (Тамерлан) | 1336–1405 | эмир Самарканда, предок Бабура | context |  |
| `hp-harihara-bukka` | Харихара I и Букка I | XIV в. | братья, основатели Виджаянагары | context |  |
| `hp-raja-ganesha` | Раджа Ганеша (Канс) | ум. ок. 1418 | заминдар Северной Бенгалии, хозяин трона Гауды | context | @raja-ganesha |
| `hp-jalaluddin-jadu` | Джалал-ад-дин Мухаммад-шах (Джаду) | правил ок. 1415–1431 | султан Бенгалии, сын раджи Ганеши | context |  |
| `hp-nur-qutb-alam` | Шейх Нур Кутб-и-Алам | ум. ок. 1415 | суфийский шейх Пандуа | context |  |
| `hp-krittivasa` | Криттиваса Оджха | XV в. | поэт, автор бенгальской «Рамаяны» | context |  |
| `hp-nasiruddin-mahmud` | Насир-ад-дин Махмуд-шах I | правил ок. 1437–1459 | султан Бенгалии, восстановивший дом Илйаса | context |  |

**Статистика:** слои — lila 36, context 151 (лица: lila 16, context 117); по типам — political 54, war 43, building 23, religious 21, cultural 19, foreign 15, natural 6, economic 6;
по свидетельству — epoch-source 68, later-chronicle 56, scholarship 41, hagiography 21, computed 1;
по регионам (событие может относиться к нескольким) — bengal 108, orissa 40, north-india 38, south-india 24, other 17, sea 14;
по периодам — P01 41, P03 6, P04 8, P05 22, P07 3, P08 1, P09 2, P10 1, P11 3, P12 6, P13 8, P14 37, P15 46, PX 3;
54 событий со ссылками на стихи житий, 46 — со связями `lila_events`; лиц со `same_as` (историческая справка к тегу lila-db) — 43; лиц фона с `lila_links` — 17.
