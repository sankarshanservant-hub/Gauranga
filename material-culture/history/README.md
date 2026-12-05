# GauraLila — история 1450–1570: события и лица

Часть картотеки GauraLila (контекст вокруг Гаура-лилы). Историческая база — **события 1450–1570** (отдельные — до 1572) и **исторические лица**
Бенгалии, Ориссы и соседних земель (Северная и Южная Индия, португальцы) как фон жизни Шри Чайтаньи (1486–1533/34)
и Его спутников. Исполнитель history, 2026-12-05 (этап 1 и этап 2 — расширение). Журнал поиска, тупики и спорные даты — `LOG.md`.

## Файлы
- `events.yaml` — события (`hv-…`), 145 записей; порядок — по ходу времени и темам, сортировать по `date`.
- `persons.yaml` — исторические лица (`hp-…`), 102 записи. Лица, которых нет в `lila-db/PERSONS.md`, — полные справки;
  лица, у которых тег уже есть, — **исторические справки** со ссылкой `same_as: "@тег"` (житийная биография в них не
  повторяется: только должности, годы, надписи, хроники).
- `rulers.md` — кто правил в каждой области пути Махапрабху по годам 1486–1534, прочие державы и места маршрута.
- `check_history.py` — проверка: `python3 material-culture/history/check_history.py` (0 ошибок).
- `LOG.md` — журнал (источники, тупики, спорные даты).

## Формат события
```yaml
- id: hv-1509-ismail-gazi-raid      # hv-<год>-<латиница>; не меняется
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
  evidence: epoch-source | later-chronicle | scholarship | hagiography
  disputed: {ru: "варианты дат/версий", en: "…"}   # если есть расхождения
```
**evidence:** `epoch-source` — надписи, монеты, датированные постройки и тексты эпохи (Пиреш, Барбоза, Вартема, Бабур,
Виджай Гупта); `later-chronicle` — поздние хроники («Рияз ас-салатин» 1788, «Мадала-панджи», Фириштá через Стюарта
1813, орийские жития); `scholarship` — сводки историков (Sarkar 1948, Banerji 1930, Campos 1919, Eaton 1993) без прямого
первоисточника под рукой; `hagiography` — событие известно прежде всего из житий.

## Формат лица
```yaml
- id: hp-husain-shah
  ru: "…"; en: "…"
  life: "годы жизни/правления"
  role: {ru: "…", en: "…"}
  summary: {ru: "3–5 фраз", en: "…"}
  sources: ["…"]
  same_as: "@gauda-sultan"      # тег PERSONS.md: лицо уже есть в базе лил — запись лишь историческая справка
  events: [hv-…]                # заполняется по events.yaml
```

## Правила
- Свои слова; охраняемые книги (Sarkar HB II 1948, Eaton 1993, Bhaduri 2001, Kulke 1978, Pires 1944) — только факты
  через уже сделанные выписки `research/*-facts.md`, со страницей. PD-книги (Stewart 1813, Campos 1919, Banerji 1930,
  Babur-nama 1922, Riyaz 1902–04) сверены по OCR archive.org (см. `LOG.md`).
- Взгляд изнутри эпохи; о мусульманских правителях — спокойно, по фактам; гаудия-вайшнавский взгляд в местах,
  связанных с Господом и Божеством (Божество не «статуя»; уход Господа — вхождение в вечную лилу).
- Новые теги в `lila-db/PERSONS.md`/`PLACES.md` не добавлялись (чужие файлы) — см. предложения ниже.
- Лицо со `same_as` считается «упомянутым», если в событиях стоит его тег `@…` (так `check_history.py`).
- Этап 2 (PD-источники, OCR archive.org): Blochmann 1873 (надписи), Gait 1906 (Ассам), Phayre 1883 (Аракан),
  Sewell 1900 (Виджаянагара, Паиш, Нуниш), Erskine 1854, Macauliffe 1909 (Нанак), Westcott 1907 (Кабир); колофоны
  вайшнавских книг — по переводам проекта и `parshadas/facts/*.md`.

## Предложения для lila-db (новые теги — на усмотрение ведущего PERSONS.md / PLACES.md)
Лица, которые встречаются в житиях или близко к ним и заслуживают тега:
- `@husain-shah` — либо уточнить столбец «Также» у `@gauda-sultan`: «Ала-ад-дин Хусейн-шах (1493/94–1519); Хусейн Хан
  (ЧЧ Мадхья 25), Набоб Хусейн Шах (ЧЧ Мадхья 19.18)»; Джаянанда и ЧБ Ади 2 говорят о «владыке Гауды» до Хусейна (вероятно,
  Фатх-шах, `hp-fath-shah`) — тогда `@gauda-sultan` в `jcm-0016` лучше заменить на отдельный тег.
- `@nusrat-shah` (`hp-nusrat-shah`) — правил в годы жизни Господа в Пури, строил мечеть в Саптаграме.
- `@govinda-vidyadhara` (`hp-govinda-vidyadhara`) — упоминается в орийских житиях (осада Мадары, смерть Пратапарудры).
- `@gopinath-basu` (Пурандар-хан) — визирь; может встретиться в поздних житиях.
- `@kalapahar` — для лил после 1568 г. (скитания Джаганнатхи) в «Бхакти-ратнакаре» и орийских текстах.
- `@mukunda-deva-harichandana` — отличать от `@mukundadeva-gangamata`.
Места:
- `#mandaran` (Гарх-Мандаран, округ Хугли; «Мадара» «Махабхава-пракаши») — не путать с `#mandara` (гора в Бихаре).
- `#ekdala`, `#pandua`, `#teliagarhi` (проходы у Раджмахала), `#chausa`, `#panipat`, `#kahalgaon`.
- `#goa`, `#malacca`, `#calicut` (португальские события), `#udayagiri-nellore`, `#kondapalle`, `#simhachalam`.
- `#kamata` (Камата-Камрупа; Хаджо) — ср. `#goalpara`.

Этап 2 — ещё кандидаты (лица и места, встречающиеся в событиях этапа 2):
- Лица: `@nanak` (Гуру Нанак — сикхские жития приводят его в Пури к Джаганнатхе, `hv-1506-nanak-at-puri`),
  `@shankaradeva` (ассамский вайшнав-современник), `@babur`, `@rana-sanga`, `@sikandar-lodi` (суд над Кабиром;
  Вриндаван в годы его власти), `@suhungmung`, `@turbak`, `@vira-narasimha`, `@achyuta-raya`, `@ismail-adil-shah`,
  `@raghunandana-smarta` (во избежание путаницы с `@raghunandana` из Шрикханды), `@sarala-dasa`.
- Места: `#bagerhat`, `#kamata` (Хаджо), `#koch-bihar`, `#dimapur`, `#mrauk-u`, `#raichur`, `#udayagiri-nellore`,
  `#kondapalle`, `#simhachalam`, `#goa`, `#maghar`, `#saiyidpur` (Эминабад), `#kharid` (Сикандарпур), `#triveni`
  (гхат Мукунда-девы; ср. `#saptagrama`), `#barpeta`, `#kamakhya`, `#khanwa`, `#chakaria`, `#mahaban` (у Матхуры).

## Указатель

### События (145, по датам)

| Дата | id | Событие | Тип | Регион | Свид. |
|---|---|---|---|---|---|
| ок. 1450 | `hv-1450-sarala-mahabharata` | Сарала Дас слагает орийскую «Махабхарату» | cultural | orissa | scholarship |
| 1450.04.12 | `hv-1450-kapilendra-gita-govinda-order` | Указ Капилендры о танцах и «Гита-говинде» в храме Джаганнатхи | religious | orissa | epoch-source |
| 1459 | `hv-1459-barbak-shah` | Барбак-шах на престоле Гауды; абиссинцы при дворе | political | bengal | later-chronicle |
| 1459 | `hv-1459-khan-jahan-bagerhat` | Кончина Хан Джахана — расчистителя Сундарбанов | religious | bengal | later-chronicle |
| ок. 1459 | `hv-1459-arakan-chittagong` | Аракан занимает Читтагонг | war | bengal, other | later-chronicle |
| ок. 1466 | `hv-1466-kapilendra-ornaments` | Капилендра подносит Джаганнатхе утварь и украшения | religious | orissa | epoch-source |
| 1467–1470 | `hv-1467-purushottama-accession` | Смерть Капилендры; на трон Ориссы восходит Пурушоттама | political | orissa | epoch-source |
| ок. 1474 | `hv-1474-yusuf-shah` | Юсуф-шах — султан-законовед | political | bengal | later-chronicle |
| ок. 1476 | `hv-1476-jaunpur-bahlul` | Бахлул Лоди соединяет Джаунпур с Дели | war | north-india | epoch-source |
| ок. 1480 | `hv-1480-srihatta-plague` | Мор в Шрихатте: переселенцы идут в Навадвипу | natural | bengal | hagiography |
| ок. 1480 | `hv-1480-purushottama-kanchi` | Поход Пурушоттамы на Канчи; Сакши-гопала и самоцветный трон в Ориссе | war | orissa, south-india | hagiography |
| ок. 1481 | `hv-1481-fath-shah` | Фатх-шах: тревога в Навадвипе перед явлением | political | bengal | later-chronicle |
| 1486.02 | `hv-1486-drought-advent` | Засуха и дождь в год явления Господа | natural | bengal | hagiography |
| 1487 | `hv-1487-shahzada-coup` | Евнух Барбак убивает Фатх-шаха и садится на трон | political | bengal | later-chronicle |
| 1487 | `hv-1487-saifuddin-firuz` | Малик Андиль становится Сайф-ад-дином Фируз-шахом | political | bengal | later-chronicle |
| ок. 1489 | `hv-1489-firuz-minar` | Фируз-минар над Гаудой | building | bengal | epoch-source |
| 1489 | `hv-1489-sikandar-lodi` | Сикандар Лоди — султан Дели | political | north-india | scholarship |
| 1489–1490 | `hv-1490-deccan-sultanates` | Распад державы Бахмани: Биджапур и Ахмаднагар | political | south-india | scholarship |
| ок. 1490 | `hv-1490-mahmud-shah-ii` | Махмуд-шах II: султан без власти | political | bengal | later-chronicle |
| ок. 1491 | `hv-1491-muzaffar-shah` | Музаффар-шах — абиссинец-тиран | political | bengal | later-chronicle |
| 1493 | `hv-1493-husain-shah-accession` | Воцарение Ала-ад-дина Хусейн-шаха | political | bengal | epoch-source |
| ок. 1494 | `hv-1494-plunder-paiks-habshis` | Хусейн-шах наводит порядок: казнь грабителей, роспуск пайков, изгнание абиссинцев | political | bengal | later-chronicle |
| ок. 1494 | `hv-1494-ekdala-residence` | Ставка в Экдале: крепость на острове | building | bengal | scholarship |
| ок. 1494 | `hv-1494-vijay-gupta-manasa` | Виджай Гупта слагает «Манаса-мангал» | cultural | bengal | epoch-source |
| ок. 1495 | `hv-1495-sharqi-refuge-barh-treaty` | Беглый султан Джаунпура в Бенгалии; договор у Барха | political | bengal, north-india | scholarship |
| ок. 1495 | `hv-1495-bipradas-manasa-vijaya` | Бипрадас Пиплай: «Манаса-виджая» и путь купца по Ганге | cultural | bengal | epoch-source |
| 1495 | `hv-1495-sikandar-jaunpur-kabir` | Сикандар Лоди в Джаунпуре; суд над Кабиром | religious | north-india | later-chronicle |
| ок. 1497 | `hv-1497-prataparudra-accession` | Воцарение Пратапарудры | political | orissa | epoch-source |
| 1497–1503 | `hv-1502-husain-shah-bihar` | Хусейн-шах в Бихаре: надписи в Монгхире, Бонхаре и Черане | political | bengal, north-india | epoch-source |
| 1497 | `hv-1497-suhungmung-accession` | Сухунгмунг — царь ахомов, «Сварга-Нараяна» | political | other | later-chronicle |
| 1498–1502 | `hv-1498-kamata-conquest` | Хусейн-шах берёт Камату; неудача в Ассаме | war | other | scholarship |
| 1498.05 | `hv-1498-vasco-da-gama` | Васко да Гама в Каликуте | foreign | sea, south-india | scholarship |
| 1499.07.17 | `hv-1499-gita-govinda-decree` | Указ Пратапарудры: в храме петь только «Гита-говинду» | religious | orissa | epoch-source |
| 1500–1514 | `hv-1500-hindu-officials-court` | Индусы при дворе Хусейн-шаха: Рупа, Санатана и другие | political | bengal | scholarship |
| 1500–1519 | `hv-1500-chhota-sona-masjid` | Малая Золотая мечеть (Чхота-Сона-масджид) | building | bengal | epoch-source |
| ок. 1500 | `hv-1500-haridasa-mulukpati` | Харидаса бьют на двадцати двух базарах | religious | bengal | hagiography |
| 1501–1502 | `hv-1502-malda-madrasa-kamata` | Медресе в Малде в память о покорении Камрупа и Каматы | building | bengal, other | epoch-source |
| 1501.12.03 | `hv-1501-machain-mosque` | Соборная мечеть в Мачайне (Дакка): надпись Хусейн-шаха | building | bengal | epoch-source |
| 1503–1509 | `hv-1505-vira-narasimha-tuluva` | Тулува у власти в Виджаянагаре: Нараса и Вира Нарасимха | political | south-india | later-chronicle |
| ок. 1504 | `hv-1504-gauda-orissa-war-begins` | Начало войны Гауды с Ориссой: монеты «покорителя Джаджнагара» | war | bengal, orissa | epoch-source |
| ок. 1505 | `hv-1505-varthema-bengal` | Вартема описывает «Бангеллу» | foreign | bengal, sea | epoch-source |
| 1505–1512 | `hv-1505-ramananda-governor` | Рамананда Рай — наместник Пратапарудры на Годавари | political | orissa, south-india | hagiography |
| ок. 1505 | `hv-1505-navya-nyaya-didhiti` | Навья-ньяя в Навадвипе: Сарвабхаума и «Дидхити» Рагхунатхи Широмани | cultural | bengal | scholarship |
| 1505 | `hv-1505-shah-jalal-sylhet` | Постройка при святилище Шах Джалала в Силхете | building | bengal | epoch-source |
| 1505 | `hv-1505-malda-jami-mosque` | Соборная мечеть в Малде | building | bengal | epoch-source |
| ок. 1505 | `hv-1505-hijli-taj-khan` | Мусульманская округа в Хиджли у устья Хугли | political | bengal, orissa | later-chronicle |
| 1505.07.05 | `hv-1505-kabul-agra-earthquake` | Землетрясение от Кабула до Агры | natural | north-india, other | epoch-source |
| ок. 1506 | `hv-1506-nanak-at-puri` | Гуру Нанак у Джаганнатхи (по сикхскому преданию) | religious | orissa, north-india | hagiography |
| 1507–1508 | `hv-1508-yusuf-zulaikha-miniatures` | Персидская миниатюра в Гауде: «Юсуф и Зулейха» | cultural | bengal | scholarship |
| 1509 | `hv-1509-krishnadeva-accession` | Кришнадева Рая — царь Виджаянагары | political | south-india | scholarship |
| 1509 | `hv-1509-ismail-gazi-raid` | Набег Исмаила Гази на Пури; Божества укрыты у Чилики | war | orissa | later-chronicle |
| 1509–1510 | `hv-1509-chand-kazi-kirtan` | Кази Навадвипы запрещает киртан; шествие к его дому | religious | bengal | hagiography |
| ок. 1510 | `hv-1510-mandaran-siege` | Осада Мандарана и измена Говинды Видьядхары | war | bengal, orissa | later-chronicle |
| 1510 | `hv-1510-akhi-sirajuddin-tomb` | Врата гробницы шейха Ахи Сирадж-ад-дина в Гауде | building | bengal | epoch-source |
| 1510–1511 | `hv-1510-kavali-plates` | Медные пластины из Кавали: Пратапарудра — «победитель царя Гауды» | political | orissa, south-india | epoch-source |
| 1510 | `hv-1510-horses-for-vijayanagara` | Кони для Виджаянагары: посольства португальцев | foreign | south-india, sea | later-chronicle |
| ок. 1510 | `hv-1510-chhatrabhoga-border` | Закрытая граница у Чхатрабхоги: Рамачандра Кхан переправляет Господа | war | bengal, orissa | hagiography |
| 1510.11 | `hv-1510-goa-taken` | Португальцы берут Гоа | foreign | sea, south-india | scholarship |
| 1511.08 | `hv-1511-malacca-taken` | Падение Малакки; бенгальские купцы теряют рынок | foreign | sea | epoch-source |
| ок. 1512 | `hv-1512-golconda-rises` | Голконда — третий сильный сосед Ориссы | political | south-india | scholarship |
| 1512 | `hv-1512-gauda-fort-gate` | Новые ворота крепости Гауды | building | bengal | epoch-source |
| 1513 | `hv-1513-udayagiri-fall` | Кришнадева Рая берёт Удаягири | war | south-india, orissa | epoch-source |
| ок. 1513 | `hv-1513-tripura-chittagong` | Войны с Типперой: запруды на Гумти и потеря Читтагонга | war | bengal, other | later-chronicle |
| 1513–1523 | `hv-1513-ahom-chutiya-war` | Ахомы покоряют царство чутиев | war | other | later-chronicle |
| 1513–1515 | `hv-1513-udayagiri-balakrishna` | Божество Бала-Кришны из Удаягири в Виджаянагаре | religious | south-india, orissa | epoch-source |
| 1513–1565 | `hv-1520-vitthala-temple-hampi` | Храм Виттхалы в Виджаянагаре | building | south-india | epoch-source |
| ок. 1513 | `hv-1513-pichhalda-truce` | Перемирие на границе: мусульманский правитель везёт Господа через реку | war | bengal, orissa | hagiography |
| ок. 1513 | `hv-1513-ramakeli-sultan-order` | Махапрабху в Рамакели; султан велит не чинить Ему препятствий | religious | bengal | hagiography |
| 1514–1515 | `hv-1514-sanatana-imprisoned` | Султан у постели Санатаны; поход на Ориссу и темница | political | bengal, orissa | hagiography |
| 1514–1515 | `hv-1514-hajipur-horse-trade` | Кони для султана: Шриканта в Хаджипуре | economic | bengal, north-india | hagiography |
| ок. 1515 | `hv-1515-orissa-famine` | Голод в Ориссе в годы войны | natural | orissa | later-chronicle |
| ок. 1515 | `hv-1515-nusrat-heir` | Царевич Нусрат чеканит монету как наследник | political | bengal | epoch-source |
| ок. 1515 | `hv-1515-biswa-singha-koch` | Возвышение Коча: Бишва Сингха | political | other | later-chronicle |
| 1515.06.23 | `hv-1515-kondavidu-fall` | Падение Кондавиду; царевич Вирабхадра в плену | war | south-india, orissa | epoch-source |
| ок. 1516 | `hv-1516-barbosa-bengal-orissa` | Барбоза: Орисса воинов и Бенгалия купцов | foreign | bengal, orissa, sea | epoch-source |
| 1516–1533 | `hv-1516-gopinatha-pattanayaka-debt` | Долг Гопинатхи Паттанаяка орийской казне | economic | orissa | hagiography |
| 1516–1533 | `hv-1525-ramachandra-khan-ruined` | Разорение Рамачандры Хана за недоимку | economic | bengal | hagiography |
| ок. 1517 | `hv-1517-silveira-chittagong` | Первый португальский флот у Читтагонга: Жуан да Силвейра | foreign | bengal, sea | scholarship |
| ок. 1517 | `hv-1517-chittagong-recovered-paragal` | Нусрат и Парагал-хан возвращают Читтагонг; «Махабхарата» по-бенгальски | cultural | bengal | scholarship |
| 1517–1519 | `hv-1517-krishnadeva-peace` | Кондапалле, столп в Симхачаламе и мир с Виджаянагарой | war | south-india, orissa | epoch-source |
| ок. 1518 | `hv-1518-kabir-maghar` | Кабир покидает мир в Магхаре | religious | north-india | scholarship |
| ок. 1519 | `hv-1519-husain-shah-death` | Смерть Хусейн-шаха; на трон восходит Нусрат-шах | political | bengal | epoch-source |
| ок. 1520 | `hv-1520-saptagrama-revenue-farm` | Откуп Саптаграма: двадцать лакхов, двенадцать — в казну | economic | bengal | hagiography |
| ок. 1520 | `hv-1520-saiyidpur` | Бабур разоряет Сайидпур; плач Нанака | war | north-india | hagiography |
| 1520.05.19 | `hv-1520-raichur` | Битва при Райчуре: Кришнадева разбивает Исмаила Адил-шаха | war | south-india | later-chronicle |
| ок. 1520 | `hv-1520-paes-vijayanagara` | Паиш в Виджаянагаре: праздник Маханавами | foreign | south-india | epoch-source |
| ок. 1522 | `hv-1522-golconda-raid` | Набег Голконды на южную Ориссу | war | south-india, orissa | scholarship |
| 1523–1524 | `hv-1524-mangalkot-mosque` | Соборная мечеть в Мангалкоте | building | bengal | epoch-source |
| ок. 1524 | `hv-1524-nusrat-tirhut-hajipur` | Нусрат-шах берёт Тирхут, Хаджипур и Монгхир | war | bengal, north-india | later-chronicle |
| ок. 1526 | `hv-1526-bara-sona-masjid` | Большая Золотая мечеть в Гауде | building | bengal | epoch-source |
| 1526 | `hv-1526-babur-rulers-of-hindustan` | Бабур перечисляет государей Индостана | political | north-india, bengal, south-india | epoch-source |
| 1526 | `hv-1526-afghans-around-mathura` | Мятежные афганцы вокруг Агры и Матхуры | political | north-india | epoch-source |
| 1526 | `hv-1526-ruy-vaz-pereira` | Ежегодный корабль в Бенгалию: Руй Ваш Перейра в Читтагонге | foreign | bengal, sea | later-chronicle |
| 1526.04.21 | `hv-1526-panipat` | Панипат: Бабур разбивает Ибрахима Лоди; афганцы бегут в Бенгалию | war | north-india | epoch-source |
| ок. 1526 | `hv-1526-ahom-kachari-dimapur` | Поход ахомов на Димапур — кирпичную столицу качари | war | other | later-chronicle |
| 1527–1531 | `hv-1527-ahom-gauda-war` | Ахомы отбивают войска Гауды на Брахмапутре | war | bengal, other | later-chronicle |
| 1527.03.17 | `hv-1527-khanwa` | Битва при Кханве: Бабур разбивает Рану Сангу | war | north-india | epoch-source |
| 1527.04.29 | `hv-1527-sikandarpur-kharid` | Мечеть в Сикандарпуре: Нусрат-шах на Гхагре | political | bengal, north-india | epoch-source |
| 1528–1529 | `hv-1528-melo-captivity` | Мартин Афонсу де Мелу в плену у бенгальского наместника | foreign | bengal, sea | scholarship |
| 1529–1530 | `hv-1530-achyuta-accession` | Смерть Кришнадевы; на трон Виджаянагары восходит Ачьюта | political | south-india | later-chronicle |
| 1529.05.06 | `hv-1529-ghaghra` | Битва на Гогре и мир Бабура с Нусрат-шахом | war | bengal, north-india | epoch-source |
| ок. 1530 | `hv-1530-kadam-rasul` | Кадам-расул: след стопы Пророка в Гауде | building | bengal | epoch-source |
| 1530 | `hv-1530-saptagram-mosque` | Соборная мечеть Нусрат-шаха в Саптаграме | building | bengal | epoch-source |
| 1530.12 | `hv-1530-babur-death` | Смерть Бабура; на престол восходит Хумаюн | political | north-india | later-chronicle |
| 1531 | `hv-1531-min-bin-arakan` | Мин Бин на троне Аракана; первые европейские корабли | political | other, sea | later-chronicle |
| 1532 | `hv-1532-nusrat-death` | Нусрат-шах убит у гробницы отца | political | bengal | later-chronicle |
| 1532 | `hv-1532-vidagdha-madhava` | Рупа Госвами завершает «Видагдха-мадхаву» в Гокуле | cultural | north-india | epoch-source |
| 1532–1564 | `hv-1550-vijaya-manikya-tripura` | Трипура при Виджая Маникье | political | bengal, other | later-chronicle |
| 1532–1533 | `hv-1532-turbak-invasion` | Поход Турбака в Ассам и его гибель | war | bengal, other | later-chronicle |
| ок. 1533 | `hv-1533-melo-embassy-seized` | Посольство Мелу схвачено в Читтагонге | foreign | bengal, sea | scholarship |
| ок. 1533 | `hv-1533-kalna-inscription` | Надпись Фируз-шаха III в Калне | building | bengal | epoch-source |
| ок. 1533 | `hv-1533-mahaprabhu-disappearance` | Сокрытие Махапрабху в Пури | religious | orissa | hagiography |
| ок. 1534 | `hv-1534-chittagong-burned` | Португальцы жгут Читтагонг | foreign | bengal, sea | scholarship |
| ок. 1534 | `hv-1534-surajgarh` | Шер-хан громит бенгальское войско в Бихаре | war | bengal, north-india | later-chronicle |
| ок. 1535 | `hv-1535-teliagarhi-portuguese` | Португальцы обороняют проходы Телиагархи | war | bengal, sea | scholarship |
| ок. 1535 | `hv-1535-chaitanya-bhagavata` | Вриндаван Дас пишет «Чайтанья-бхагавату» | cultural | bengal | scholarship |
| 1536–1537 | `hv-1536-portuguese-customs-houses` | Первые поселения португальцев: таможни Читтагонга и Саптаграма | foreign | bengal, sea | scholarship |
| 1537 | `hv-1537-lalita-madhava` | «Лалита-мадхава» завершена в Бхадраване | cultural | north-india | epoch-source |
| 1538 | `hv-1538-humayun-jannatabad` | Хумаюн в Гауде: «город рая» и три месяца праздности | political | bengal | later-chronicle |
| 1538.04.06 | `hv-1538-gauda-falls` | Падение Гауды: Шер-хан берёт столицу | war | bengal | scholarship |
| 1539.06 | `hv-1539-chausa` | Чауса: Шер-хан разбивает Хумаюна | war | north-india | later-chronicle |
| ок. 1539 | `hv-1539-nanak-death` | Кончина Гуру Нанака в Картарпуре | religious | north-india | scholarship |
| ок. 1540 | `hv-1540-prataparudra-death` | Кончина Пратапарудры | political | orissa | scholarship |
| ок. 1540 | `hv-1540-naranarayana-koch` | Нара-Нараяна и Чиларай: расцвет Коча | political | other | later-chronicle |
| 1540–1568 | `hv-1550-shankaradeva-barpeta` | Шанкарадева проповедует бхакти в Ассаме | religious | other | scholarship |
| ок. 1541 | `hv-1541-govinda-vidyadhara-usurps` | Говинда Видьядхара истребляет род Пратапарудры | political | orissa | later-chronicle |
| ок. 1541 | `hv-1541-hari-bhakti-vilasa` | «Хари-бхакти-виласа» — вайшнавская смрити | religious | north-india | scholarship |
| 1541 | `hv-1541-bhakti-rasamrita-sindhu` | «Бхакти-расамрита-синдху» завершена в Гокуле | cultural | north-india | epoch-source |
| 1541–1545 | `hv-1541-sher-shah-road` | Шер-шах строит большую дорогу от Сонаргаона до Инда | economic | bengal, north-india | later-chronicle |
| ок. 1542 | `hv-1542-satgaon-sur` | Саптаграм под властью Суров | economic | bengal | scholarship |
| 1542 | `hv-1542-sadashiva-rama-raya` | Садашива на троне, Рама Рая у власти | political | south-india | scholarship |
| ок. 1542 | `hv-1542-karnapura-mahakavya` | Кави Карнапура завершает «Чайтанья-чарита-махакавью» | cultural | bengal | epoch-source |
| 1545–1546 | `hv-1545-golconda-orissa-raghu-bhanja` | Голконда на юге, мятеж Рагху Бханджи на севере | war | orissa, south-india | later-chronicle |
| 1545.05 | `hv-1545-sher-shah-death` | Гибель Шер-шаха под Калинджаром | political | north-india | later-chronicle |
| 1549–1559 | `hv-1557-bhoi-strife` | Смуты династии Бхои: Чакрапратапа, Нарасимха и Рагхурама Джена | political | orissa | later-chronicle |
| ок. 1550 | `hv-1550-ganga-shifts-east` | Ганга уходит на восток: мелеет Бхагиратхи, растёт Падма | natural | bengal | scholarship |
| 1554 | `hv-1554-brihad-vaishnava-toshani` | Санатана завершает «Вайшнава-тошани» на Десятую песнь | cultural | north-india | later-chronicle |
| ок. 1555 | `hv-1555-raghunandana-tattva` | Рагхунандана составляет «Аштавимшати-таттву» | religious | bengal | scholarship |
| 1556.01 | `hv-1556-akbar-accession` | Воцарение Акбара | political | north-india | later-chronicle |
| ок. 1559 | `hv-1559-mukunda-deva` | Мукунда-дева Харичандана — последний независимый царь Ориссы | political | orissa | epoch-source |
| 1560 | `hv-1560-sur-jajpur-mint` | Суры Бенгалии доходят до Джаджпура; гхат Мукунды в Тривени | war | bengal, orissa | epoch-source |
| 1565 | `hv-1565-kamakhya-rebuilt` | Храм Камакхьи на Нилачале восстановлен | building | other | epoch-source |
| 1565.01.23 | `hv-1565-talikota` | Битва при Талликоте и гибель Виджаянагары | war | south-india | later-chronicle |
| 1568 | `hv-1568-kalapahar-orissa-falls` | Падение Ориссы; Калапахар в Пури | war | orissa | later-chronicle |
| 1572 | `hv-1572-chaitanya-chandrodaya` | Кави Карнапура завершает драму «Чайтанья-чандродая» | cultural | bengal, orissa | epoch-source |

### Лица (102)

| id | Лицо | Годы | Роль | same_as |
|---|---|---|---|---|
| `hp-barbak-shah` | Рукн-ад-дин Барбак-шах | правил ок. 1459–1474 | султан Бенгалии из дома Илйас-шахов |  |
| `hp-yusuf-shah` | Шамс-ад-дин Юсуф-шах | правил ок. 1474–1481 | султан Бенгалии, сын Барбак-шаха |  |
| `hp-fath-shah` | Джалал-ад-дин Фатх-шах | правил ок. 1481–1487; убит в 1487 | султан Бенгалии; правил в годы перед явлением Господа |  |
| `hp-sultan-shahzada` | Султан Шахзада (евнух Барбак) | правил 1487, около 8 месяцев | старший евнух, захвативший трон Гауды |  |
| `hp-saifuddin-firuz` | Сайф-ад-дин Фируз-шах (Малик Андиль) | правил 1487–ок. 1490 | абиссинский полководец, султан Бенгалии |  |
| `hp-mahmud-shah-ii` | Насир-ад-дин Махмуд-шах II | правил ок. 1490–1491 | номинальный султан Бенгалии |  |
| `hp-muzaffar-shah` | Шамс-ад-дин Музаффар-шах (Сиди Бадр «Дивана») | правил ок. 1491–1493 | последний абиссинский султан Бенгалии |  |
| `hp-husain-shah` | Ала-ад-дин Хусейн-шах (Сейид Хусейн; в житиях — Хусейн Хан, «Набоб Хусейн Шах», «владыка Гауды») | правил 1493/94–1519 | султан Бенгалии при Махапрабху, основатель династии Хусейн-шахи | @gauda-sultan |
| `hp-prince-daniyal` | Царевич Даниял | кон. XV — нач. XVI в. | сын Хусейн-шаха, полководец и посол |  |
| `hp-nilambar-kamata` | Ниламбар, раджа Камата | правил в последней четверти XV в.; низложен ок. 1498–1502 | последний царь Камата из рода кхенов |  |
| `hp-vijay-gupta` | Виджай Гупта | кон. XV в.; поэма — ок. 1494 | бенгальский поэт из Барисала, автор «Манаса-мангала» («Падма-пураны») |  |
| `hp-bipradas-piplai` | Бипрадас Пиплай | кон. XV в.; поэма — 1495 | бенгальский поэт, автор «Манаса-виджаи» |  |
| `hp-sikandar-lodi` | Сикандар Лоди | правил 1489–1517 | афганский султан Дели |  |
| `hp-husain-sharqi` | Хусейн-шах Шарки | правил в Джаунпуре 1458–1479; ум. ок. 1505 в Бенгалии | последний султан Джаунпура, беглец при дворе Гауды |  |
| `hp-vasco-da-gama` | Васко да Гама | ок. 1469–1524 | португальский мореплаватель, открывший морской путь в Индию |  |
| `hp-albuquerque` | Афонсу де Албукерки | ок. 1453–1515; губернатор португальской Индии 1509–1515 | строитель португальской морской державы на Востоке |  |
| `hp-tome-pires` | Томе Пиреш | ок. 1465 – ок. 1540; в Малакке 1512–1515 | португальский аптекарь и счетовод, автор «Сума ориенталь» |  |
| `hp-varthema` | Лодовико ди Вартема | ок. 1470 – 1517; на Востоке 1503–1508 | итальянский путешественник |  |
| `hp-quli-qutb-shah` | Султан Кули Кутб-шах | правил в Голконде ок. 1512–1543 | основатель династии Кутб-шахов Голконды |  |
| `hp-govinda-vidyadhara` | Говинда Видьядхара | ум. ок. 1549; правил Ориссой ок. 1541–1549 | министр и полководец Пратапарудры, основатель династии Бхои |  |
| `hp-gopinath-basu` | Гопинатх Басу (Пурандар-хан) | кон. XV — нач. XVI в. | визирь Хусейн-шаха, каястх |  |
| `hp-nusrat-shah` | Насир-ад-дин Нусрат-шах (Насрат-шах) | правил 1519–1532 (монеты наследника с 1515) | султан Бенгалии, сын Хусейн-шаха |  |
| `hp-dhanya-manikya` | Дханья Маникья | правил в Трипуре ок. 1490–1515 | царь Трипуры (Типперы) |  |
| `hp-paragal-khan` | Парагал-хан | нач. XVI в. | полководец Хусейн-шаха, наместник Читтагонга, покровитель бенгальской «Махабхараты» |  |
| `hp-joao-de-silveira` | Жуан да Силвейра | нач. XVI в.; в Бенгалии 1517–1518 | португальский капитан, первая посланная в Бенгалию экспедиция |  |
| `hp-duarte-barbosa` | Дуарте Барбоза | ок. 1480 – 1521 | португальский писец и переводчик в Кананоре, автор «Книги» об индийских берегах |  |
| `hp-makhdum-i-alam` | Махдум-и-Алам | ум. ок. 1533 | зять Нусрат-шаха, наместник Хаджипура |  |
| `hp-firuz-shah-iii` | Ала-ад-дин Фируз-шах (III) | правил 1532–1533, около трёх месяцев | султан Бенгалии, сын Нусрат-шаха |  |
| `hp-mahmud-shah-iii` | Гияс-ад-дин Махмуд-шах (III) | правил 1533–1538; ум. 1538 | последний независимый султан Бенгалии из Хусейн-шахи |  |
| `hp-babur` | Захир-ад-дин Мухаммад Бабур | 1483–1530; падишах Индостана 1526–1530 | основатель империи Великих Моголов, автор записок «Бабур-наме» |  |
| `hp-humayun` | Насир-ад-дин Хумаюн | 1508–1556; падишах 1530–1540 и 1555–1556 | второй Великий Могол |  |
| `hp-ibrahim-lodi` | Ибрахим Лоди | правил 1517–1526; погиб при Панипате | последний султан Дели из династии Лоди |  |
| `hp-mahmud-lodi` | Махмуд Лоди | ум. ок. 1542 | брат Ибрахима Лоди, вождь афганцев после Панипата |  |
| `hp-sher-shah` | Шер-шах Сур (Шер-хан) | ок. 1486–1545; падишах 1540–1545 | афганский правитель Бихара, завоеватель Бенгалии и Индостана |  |
| `hp-martim-afonso-de-melo` | Мартин Афонсу де Мелу (Жузарте) | в Бенгалии 1528–1529 и 1533–1536 | португальский капитан, пленник и затем советник бенгальского султана |  |
| `hp-islam-shah-sur` | Ислам-шах Сур (Салим-шах) | правил 1545–1553 | падишах из династии Суров, сын Шер-шаха |  |
| `hp-akbar` | Джалал-ад-дин Акбар | 1542–1605; падишах с 1556 | третий Великий Могол |  |
| `hp-sulaiman-karrani` | Сулейман Каррани | правил Бенгалией 1563/65–1572 | афганский султан Бенгалии, завоеватель Ориссы |  |
| `hp-kalapahar` | Калапахар | ум. ок. 1583 | афганский военачальник Сулеймана Каррани |  |
| `hp-mukunda-deva-harichandana` | Мукунда-дева Харичандана | правил ок. 1557/59–1568 | последний независимый царь Ориссы |  |
| `hp-rupa-dabir-khas` | Рупа (Дабир Кхас, «личный секретарь») | ок. 1489/93 – ок. 1564 (по преданию); на службе в Гауде до 1514 | дабир-и-хас — личный секретарь султана Хусейн-шаха; позднее Рупа Госвами | @rupa-gosvami |
| `hp-sanatana-sakar-mallik` | Санатана (Сакар Маллик) | ок. 1488 – ок. 1558 (по преданию); на службе в Гауде до 1514 | сановник Хусейн-шаха с титулом «сакар маллик»; позднее Санатана Госвами | @sanatana-gosvami |
| `hp-mukunda-physician` | Мукунда Дас — лекарь султана | кон. XV — нач. XVI в. | личный лекарь (вайдья) Хусейн-шаха из Шрикханды | @mukunda-dasa |
| `hp-keshava-chhatri` | Кешава Чхатри (Кешава Хан) | кон. XV — нач. XVI в. | начальник телохранителей Хусейн-шаха | @keshava-vasu |
| `hp-anup-mint` | Ануп — глава монетного двора | нач. XVI в. | индус, ведавший монетным двором Хусейн-шаха |  |
| `hp-gaur-mallik` | Гаур Маллик | нач. XVI в. | полководец Хусейн-шаха, индус |  |
| `hp-ismail-gazi` | Исмаил Гази («Сурастхана» орийской хроники) | нач. XVI в.; набег на Пури — 1509 | полководец Хусейн-шаха, разоритель Пури | @ismail-gazi |
| `hp-khan-jahan-ali` | Хан Джахан (Хан Джахан Али) | ум. 1459 | воин-подвижник, расчиститель Сундарбанов, святой Багерхата |  |
| `hp-khalis-khan` | Халис-хан | нач. XVI в.; надпись 1505 | хранитель гардероба султана, полководец и вазир Муаззамабада (Силхет) |  |
| `hp-taj-khan-hijli` | Тадж-хан Маснад-и-Али | ок. 1505 | основатель мусульманского владения в Хиджли |  |
| `hp-chand-kazi-hist` | Чанд Кази — кази Навадвипы | кон. XV — нач. XVI в. | кази (судья и блюститель порядка) Навадвипы при Хусейн-шахе | @chand-kazi |
| `hp-hiranya-majumdar` | Хиранья Маджумдар | кон. XV — сер. XVI в. | откупщик податей Саптаграма (маджумдар), дядя Рагхунатхи Даса | @hiranya-majumdar |
| `hp-govardhana-majumdar` | Говардхана Маджумдар | кон. XV — сер. XVI в. | откупщик податей Саптаграма, отец Рагхунатхи Даса Госвами | @govardhana-majumdar |
| `hp-buddhimanta-khan` | Буддхиманта Кхан | кон. XV — нач. XVI в. | богатый горожанин Навадвипы с султанским титулом «хан» | @buddhimanta-khan |
| `hp-ramachandra-khan-chhatrabhoga-hist` | Рамачандра Хан — правитель Чхатрабхоги | нач. XVI в.; встреча с Господом — 1510 | индус-наместник султана на пограничной переправе Чхатрабхога | @ramachandra-khan-chhatrabhoga |
| `hp-ramachandra-khan-benapol` | Рамачандра Хан из Бенапола | нач. XVI в. | заминдар Бенапола (Джессор), разорённый за недоимку | @ramachandra-khan |
| `hp-pichhalda-governor` | Мусульманский правитель пограничья (до Пичхалды) | ок. 1513 | наместник Гауды на южной границе с Ориссой | @yavana-governor-pichhalda |
| `hp-suhungmung` | Сухунгмунг (Сварга-Нараяна, «Дихингия-раджа») | правил 1497–1539 | царь ахомов (Верхний Ассам) |  |
| `hp-suklenmung` | Суклен (Сукленмунг) | царевич при Сухунгмунге; царь ахомов 1539–1552 | сын и преемник Сухунгмунга, полководец |  |
| `hp-turbak` | Турбак | ум. 1533 | полководец Гауды, вторгшийся в землю ахомов |  |
| `hp-biswa-singha` | Бишва Сингха (Бишу) | правил ок. 1515 – ок. 1540 | основатель царства Коч (Коч-Бихар) |  |
| `hp-naranarayana` | Нара-Нараяна (Малла-дев) | правил ок. 1540–1587 | царь Коча, покровитель учёных и Шанкарадевы |  |
| `hp-chilarai` | Чиларай (Шукладхваджа) | ум. ок. 1571 | главнокомандующий Коча, брат Нара-Нараяны |  |
| `hp-shankaradeva` | Шанкарадева | по преданию 1449–1569 | вайшнавский проповедник и поэт Ассама |  |
| `hp-min-bin` | Мин Бин (Мен Бенг) | правил 1531–1554 | царь Аракана в Мраук-У |  |
| `hp-kapilendra-hist` | Капилендра-дева (Капилешвара) | правил ок. 1435–1467 | основатель династии Сурьяванши в Ориссе | @kapilendra |
| `hp-prataparudra-hist` | Пратапарудра-дева | правил 1497–1540 | гаджапати Ориссы | @prataparudra |
| `hp-sarala-dasa` | Сарала Дас | сер. XV в. | поэт, автор орийской «Махабхараты» |  |
| `hp-chakrapratapa` | Чакрапратапа | правил ок. 1549–1557 | второй царь Ориссы из династии Бхои |  |
| `hp-raghu-bhanja` | Рагху Бханджа Чхота Рая | сер. XVI в. | князь из рода Бханджа, мятежник |  |
| `hp-ghiyasuddin-jalal-shah-sur` | Гияс-ад-дин Джалал-шах Сур | правил Бенгалией ок. 1560–1563 | султан Бенгалии из афганского рода Суров |  |
| `hp-krishnadeva-hist` | Кришнадева Рая | правил 1509–1529/30 | царь Виджаянагары из династии Тулува | @krishnadeva-raya |
| `hp-saluva-narasimha-hist` | Салува Нарасимха | ум. ок. 1490–93 | правитель Виджаянагары, основатель династии Салува | @saluva-narasimha |
| `hp-vira-narasimha` | Вира Нарасимха (Тулува) | правил ок. 1503–1509 | царь Виджаянагары, старший брат Кришнадевы |  |
| `hp-achyuta-raya` | Ачьюта Рая | правил 1529/30–1542 | царь Виджаянагары, брат Кришнадевы |  |
| `hp-rama-raya` | Рама Рая (Арвиду) | ум. 23 января 1565 | фактический правитель Виджаянагары при Садашиве |  |
| `hp-yusuf-adil-shah` | Юсуф Адил-шах | правил Биджапуром 1489–1510 | основатель султаната Биджапур |  |
| `hp-ismail-adil-shah` | Исмаил Адил-шах | правил Биджапуром 1510–1534 | султан Биджапура |  |
| `hp-mahmud-shah-bahmani` | Махмуд-шах II Бахмани | правил 1482/83–1518 | последний значимый султан Бахмани |  |
| `hp-ahmad-nizam-shah` | Ахмад Низам-шах | правил Ахмаднагаром 1490–1508 | основатель султаната Ахмаднагар |  |
| `hp-domingos-paes` | Домингуш Паиш | в Виджаянагаре ок. 1520–22 | португальский путешественник |  |
| `hp-fernao-nuniz` | Фернан Нуниш | в Виджаянагаре ок. 1535–37 | португальский торговец конями, хронист Виджаянагары |  |
| `hp-bahlul-lodi` | Бахлул Лоди | правил Дели 1451–1489 | султан Дели, основатель династии Лоди |  |
| `hp-kabir-hist` | Кабир | ок. 1440 – ок. 1518 (по Уэсткотту) | святой-поэт из Каши, ткач | @kabir |
| `hp-bodhan` | Бодхан (Джодхан), пандит | казнён ок. 1490-х | брахман, казнённый Сикандаром Лоди |  |
| `hp-nanak` | Гуру Нанак | 1469 – 1538/39 | основатель сикхской традиции |  |
| `hp-rana-sanga` | Рана Санга (Санграма Сингх) | правил Меваром 1508–1528 | раджпутский государь Читора |  |
| `hp-muzaffar-shah-gujarat` | Музаффар-шах II Гуджаратский | правил 1511–1526 | султан Гуджарата |  |
| `hp-mahmud-khilji-malwa` | Махмуд II Хилджи Малвский | правил 1511–1531 | султан Малвы (Манду) |  |
| `hp-joao-coelho` | Жуан Коэлью | в Бенгалии ок. 1516–1518 | португальский посланец, первым достигший Читтагонга |  |
| `hp-lopo-soares` | Лопу Соариш ди Албергария | губернатор Португальской Индии 1515–1518 | губернатор, пославший Силвейру в Бенгалию |  |
| `hp-ruy-vaz-pereira` | Руй Ваш Перейра | в Бенгалии 1526 | капитан ежегодного корабля в Бенгалию |  |
| `hp-shihabuddin-merchant` | Ходжа Шихаб-ад-дин | в Бенгалии ок. 1526–1533 | персидский купец Читтагонга |  |
| `hp-khuda-bakhsh-khan` | Худа-Бахш-хан (Кодавашкан) | наместник Чакарии ок. 1528 | наместник Чакарии к югу от Читтагонга |  |
| `hp-nuno-da-cunha` | Нуну да Кунья | губернатор Португальской Индии 1529–1538 | губернатор, при котором португальцы утвердились в Бенгалии |  |
| `hp-antonio-da-silva-menezes` | Антониу да Силва Менезеш | в Бенгалии 1534 | капитан карательного флота |  |
| `hp-diogo-rebelo` | Диогу Ребелу | в Бенгалии 1535–36 | португальский капитан, первым поднявшийся по Хугли |  |
| `hp-maladhar-basu` | Малладхар Басу (Гунараджа-хан) | XV в.; поэма — 1473–1480 | поэт из Кулинаграмы, автор «Шри Кришна-виджаи» | @gunaraja-khan |
| `hp-raghunatha-shiromani-hist` | Рагхунатха Широмани | кон. XV – XVI в. | логик Навадвипы, автор «Дидхити» | @raghunatha-shiromani |
| `hp-raghunandana-smarta` | Рагхунандана Бхаттачарья (смарта) | XVI в. | законовед Навадвипы, автор «Двадцати восьми таттв» |  |
| `hp-basoahpyu` | Басоахпью (Калима-шах) | правил Араканом с ок. 1459 | царь Аракана, захвативший Читтагонг |  |
| `hp-vijaya-manikya` | Виджая Маникья | XVI в.; правил ок. 1532–1564 | царь Трипуры |  |

**Статистика:** по типам — political 44, war 32, building 16, religious 16, foreign 13, cultural 13, economic 6, natural 5;
по свидетельству — epoch-source 51, later-chronicle 45, scholarship 32, hagiography 17;
по регионам (событие может относиться к нескольким) — bengal 78, orissa 34, north-india 29, south-india 23, other 16, sea 14;
по периодам — P01 13, P03 6, P04 8, P05 22, P07 3, P08 1, P09 2, P10 1, P11 3, P12 6, P13 8, P14 35, P15 37;
40 событий со ссылками на стихи житий, 35 — со связями `lila_events`; лиц со `same_as` (историческая справка к тегу lila-db) — 20.

