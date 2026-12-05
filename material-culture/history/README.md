# GoRuLila — история 1450–1560: события и лица

Часть картотеки GoRuLila (контекст вокруг Гаура-лилы). Историческая база — **события 1450–1560** и **исторические лица**
Бенгалии, Ориссы и соседних земель (Северная и Южная Индия, португальцы) как фон жизни Шри Чайтаньи (1486–1533/34)
и Его спутников. Исполнитель history, 2026-12-05. Журнал поиска, тупики и спорные даты — `LOG.md`.

## Файлы
- `events.yaml` — события (`hv-…`), 82 записи; порядок — по ходу времени и темам, сортировать по `date`.
- `persons.yaml` — исторические лица (`hp-…`), 40 записей: **только те, кого нет** в `lila-db/PERSONS.md`.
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
  same_as: "@gauda-sultan"      # если это лицо уже есть в PERSONS.md под другим (общим) именем
  events: [hv-…]                # заполняется по events.yaml
```

## Правила
- Свои слова; охраняемые книги (Sarkar HB II 1948, Eaton 1993, Bhaduri 2001, Kulke 1978, Pires 1944) — только факты
  через уже сделанные выписки `research/*-facts.md`, со страницей. PD-книги (Stewart 1813, Campos 1919, Banerji 1930,
  Babur-nama 1922, Riyaz 1902–04) сверены по OCR archive.org (см. `LOG.md`).
- Взгляд изнутри эпохи; о мусульманских правителях — спокойно, по фактам; гаудия-вайшнавский взгляд в местах,
  связанных с Господом и Божеством (Божество не «статуя»; уход Господа — вхождение в вечную лилу).
- Новые теги в `lila-db/PERSONS.md`/`PLACES.md` не добавлялись (чужие файлы) — см. предложения ниже.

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

## Указатель
### События (82, по датам)

| Дата | id | Событие | Тип | Регион | Свид. |
|---|---|---|---|---|---|
| 1459 | `hv-1459-barbak-shah` | Барбак-шах на престоле Гауды; абиссинцы при дворе | political | bengal | later-chronicle |
| 1467–1470 | `hv-1467-purushottama-accession` | Смерть Капилендры; на трон Ориссы восходит Пурушоттама | political | orissa | epoch-source |
| ок. 1474 | `hv-1474-yusuf-shah` | Юсуф-шах — султан-законовед | political | bengal | later-chronicle |
| ок. 1480 | `hv-1480-srihatta-plague` | Мор в Шрихатте: переселенцы идут в Навадвипу | natural | bengal | hagiography |
| ок. 1480 | `hv-1480-purushottama-kanchi` | Поход Пурушоттамы на Канчи; Сакши-гопала и самоцветный трон в Ориссе | war | orissa, south-india | hagiography |
| ок. 1481 | `hv-1481-fath-shah` | Фатх-шах: тревога в Навадвипе перед явлением | political | bengal | later-chronicle |
| 1486.02 | `hv-1486-drought-advent` | Засуха и дождь в год явления Господа | natural | bengal | hagiography |
| 1487 | `hv-1487-shahzada-coup` | Евнух Барбак убивает Фатх-шаха и садится на трон | political | bengal | later-chronicle |
| 1487 | `hv-1487-saifuddin-firuz` | Малик Андиль становится Сайф-ад-дином Фируз-шахом | political | bengal | later-chronicle |
| ок. 1489 | `hv-1489-firuz-minar` | Фируз-минар над Гаудой | building | bengal | epoch-source |
| 1489 | `hv-1489-sikandar-lodi` | Сикандар Лоди — султан Дели | political | north-india | scholarship |
| ок. 1490 | `hv-1490-mahmud-shah-ii` | Махмуд-шах II: султан без власти | political | bengal | later-chronicle |
| ок. 1491 | `hv-1491-muzaffar-shah` | Музаффар-шах — абиссинец-тиран | political | bengal | later-chronicle |
| 1493 | `hv-1493-husain-shah-accession` | Воцарение Ала-ад-дина Хусейн-шаха | political | bengal | epoch-source |
| ок. 1494 | `hv-1494-plunder-paiks-habshis` | Хусейн-шах наводит порядок: казнь грабителей, роспуск пайков, изгнание абиссинцев | political | bengal | later-chronicle |
| ок. 1494 | `hv-1494-ekdala-residence` | Ставка в Экдале: крепость на острове | building | bengal | scholarship |
| ок. 1494 | `hv-1494-vijay-gupta-manasa` | Виджай Гупта слагает «Манаса-мангал» | cultural | bengal | epoch-source |
| ок. 1495 | `hv-1495-sharqi-refuge-barh-treaty` | Беглый султан Джаунпура в Бенгалии; договор у Барха | political | bengal, north-india | scholarship |
| ок. 1495 | `hv-1495-bipradas-manasa-vijaya` | Бипрадас Пиплай: «Манаса-виджая» и путь купца по Ганге | cultural | bengal | epoch-source |
| ок. 1497 | `hv-1497-prataparudra-accession` | Воцарение Пратапарудры | political | orissa | epoch-source |
| 1498–1502 | `hv-1498-kamata-conquest` | Хусейн-шах берёт Камату; неудача в Ассаме | war | other | scholarship |
| 1498.05 | `hv-1498-vasco-da-gama` | Васко да Гама в Каликуте | foreign | sea, south-india | scholarship |
| 1499.07.17 | `hv-1499-gita-govinda-decree` | Указ Пратапарудры: в храме петь только «Гита-говинду» | religious | orissa | epoch-source |
| 1500–1514 | `hv-1500-hindu-officials-court` | Индусы при дворе Хусейн-шаха: Рупа, Санатана и другие | political | bengal | scholarship |
| 1500–1519 | `hv-1500-chhota-sona-masjid` | Малая Золотая мечеть (Чхота-Сона-масджид) | building | bengal | epoch-source |
| ок. 1500 | `hv-1500-haridasa-mulukpati` | Харидаса бьют на двадцати двух базарах | religious | bengal | hagiography |
| ок. 1504 | `hv-1504-gauda-orissa-war-begins` | Начало войны Гауды с Ориссой: монеты «покорителя Джаджнагара» | war | bengal, orissa | epoch-source |
| ок. 1505 | `hv-1505-varthema-bengal` | Вартема описывает «Бангеллу» | foreign | bengal, sea | epoch-source |
| 1505–1512 | `hv-1505-ramananda-governor` | Рамананда Рай — наместник Пратапарудры на Годавари | political | orissa, south-india | hagiography |
| 1507–1508 | `hv-1508-yusuf-zulaikha-miniatures` | Персидская миниатюра в Гауде: «Юсуф и Зулейха» | cultural | bengal | scholarship |
| 1509 | `hv-1509-krishnadeva-accession` | Кришнадева Рая — царь Виджаянагары | political | south-india | scholarship |
| 1509 | `hv-1509-ismail-gazi-raid` | Набег Исмаила Гази на Пури; Божества укрыты у Чилики | war | orissa | later-chronicle |
| 1509–1510 | `hv-1509-chand-kazi-kirtan` | Кази Навадвипы запрещает киртан; шествие к его дому | religious | bengal | hagiography |
| ок. 1510 | `hv-1510-mandaran-siege` | Осада Мандарана и измена Говинды Видьядхары | war | bengal, orissa | later-chronicle |
| ок. 1510.02 | `hv-1510-chhatrabhoga-border` | Закрытая граница у Чхатрабхоги: Рамачандра Кхан переправляет Господа | war | bengal, orissa | hagiography |
| 1510.11 | `hv-1510-goa-taken` | Португальцы берут Гоа | foreign | sea, south-india | scholarship |
| 1511.08 | `hv-1511-malacca-taken` | Падение Малакки; бенгальские купцы теряют рынок | foreign | sea | epoch-source |
| ок. 1512 | `hv-1512-golconda-rises` | Голконда — третий сильный сосед Ориссы | political | south-india | scholarship |
| 1513 | `hv-1513-udayagiri-fall` | Кришнадева Рая берёт Удаягири | war | south-india, orissa | epoch-source |
| ок. 1513 | `hv-1513-tripura-chittagong` | Войны с Типперой: запруды на Гумти и потеря Читтагонга | war | bengal, other | later-chronicle |
| ок. 1513.10 | `hv-1513-pichhalda-truce` | Перемирие на границе: мусульманский правитель везёт Господа через реку | war | bengal, orissa | hagiography |
| ок. 1513.11 | `hv-1513-ramakeli-sultan-order` | Махапрабху в Рамакели; султан велит не чинить Ему препятствий | religious | bengal | hagiography |
| 1514–1515 | `hv-1514-sanatana-imprisoned` | Султан у постели Санатаны; поход на Ориссу и темница | political | bengal, orissa | hagiography |
| 1514–1515 | `hv-1514-hajipur-horse-trade` | Кони для султана: Шриканта в Хаджипуре | economic | bengal, north-india | hagiography |
| ок. 1515 | `hv-1515-orissa-famine` | Голод в Ориссе в годы войны | natural | orissa | later-chronicle |
| ок. 1515 | `hv-1515-nusrat-heir` | Царевич Нусрат чеканит монету как наследник | political | bengal | epoch-source |
| 1515.06.23 | `hv-1515-kondavidu-fall` | Падение Кондавиду; царевич Вирабхадра в плену | war | south-india, orissa | epoch-source |
| ок. 1516 | `hv-1516-barbosa-bengal-orissa` | Барбоза: Орисса воинов и Бенгалия купцов | foreign | bengal, orissa, sea | epoch-source |
| 1516–1533 | `hv-1516-gopinatha-pattanayaka-debt` | Долг Гопинатхи Паттанаяка орийской казне | economic | orissa | hagiography |
| 1516–1533 | `hv-1525-ramachandra-khan-ruined` | Разорение Рамачандры Хана за недоимку | economic | bengal | hagiography |
| ок. 1517 | `hv-1517-silveira-chittagong` | Первый португальский флот у Читтагонга: Жуан да Силвейра | foreign | bengal, sea | scholarship |
| ок. 1517 | `hv-1517-chittagong-recovered-paragal` | Нусрат и Парагал-хан возвращают Читтагонг; «Махабхарата» по-бенгальски | cultural | bengal | scholarship |
| 1517–1519 | `hv-1517-krishnadeva-peace` | Кондапалле, столп в Симхачаламе и мир с Виджаянагарой | war | south-india, orissa | epoch-source |
| ок. 1519.08 | `hv-1519-husain-shah-death` | Смерть Хусейн-шаха; на трон восходит Нусрат-шах | political | bengal | epoch-source |
| ок. 1520 | `hv-1520-saptagrama-revenue-farm` | Откуп Саптаграма: двадцать лакхов, двенадцать — в казну | economic | bengal | hagiography |
| ок. 1522 | `hv-1522-golconda-raid` | Набег Голконды на южную Ориссу | war | south-india, orissa | scholarship |
| ок. 1524 | `hv-1524-nusrat-tirhut-hajipur` | Нусрат-шах берёт Тирхут, Хаджипур и Монгхир | war | bengal, north-india | later-chronicle |
| ок. 1526 | `hv-1526-bara-sona-masjid` | Большая Золотая мечеть в Гауде | building | bengal | epoch-source |
| 1526.04.21 | `hv-1526-panipat` | Панипат: Бабур разбивает Ибрахима Лоди; афганцы бегут в Бенгалию | war | north-india | epoch-source |
| 1528–1529 | `hv-1528-melo-captivity` | Мартин Афонсу де Мелу в плену у бенгальского наместника | foreign | bengal, sea | scholarship |
| 1529.05.06 | `hv-1529-ghaghra` | Битва на Гогре и мир Бабура с Нусрат-шахом | war | bengal, north-india | epoch-source |
| ок. 1530 | `hv-1530-kadam-rasul` | Кадам-расул: след стопы Пророка в Гауде | building | bengal | epoch-source |
| 1530 | `hv-1530-saptagram-mosque` | Соборная мечеть Нусрат-шаха в Саптаграме | building | bengal | epoch-source |
| 1530.12 | `hv-1530-babur-death` | Смерть Бабура; на престол восходит Хумаюн | political | north-india | later-chronicle |
| 1532 | `hv-1532-nusrat-death` | Нусрат-шах убит у гробницы отца | political | bengal | later-chronicle |
| ок. 1533 | `hv-1533-melo-embassy-seized` | Посольство Мелу схвачено в Читтагонге | foreign | bengal, sea | scholarship |
| ок. 1533.06.29 | `hv-1533-mahaprabhu-disappearance` | Сокрытие Махапрабху в Пури | religious | orissa | hagiography |
| ок. 1534 | `hv-1534-chittagong-burned` | Португальцы жгут Читтагонг | foreign | bengal, sea | scholarship |
| ок. 1534 | `hv-1534-surajgarh` | Шер-хан громит бенгальское войско в Бихаре | war | bengal, north-india | later-chronicle |
| ок. 1535 | `hv-1535-teliagarhi-portuguese` | Португальцы обороняют проходы Телиагархи | war | bengal, sea | scholarship |
| 1536–1537 | `hv-1536-portuguese-customs-houses` | Первые поселения португальцев: таможни Читтагонга и Саптаграма | foreign | bengal, sea | scholarship |
| 1538 | `hv-1538-humayun-jannatabad` | Хумаюн в Гауде: «город рая» и три месяца праздности | political | bengal | later-chronicle |
| 1538.04.06 | `hv-1538-gauda-falls` | Падение Гауды: Шер-хан берёт столицу | war | bengal | scholarship |
| 1539.06 | `hv-1539-chausa` | Чауса: Шер-хан разбивает Хумаюна | war | north-india | later-chronicle |
| ок. 1540 | `hv-1540-prataparudra-death` | Кончина Пратапарудры | political | orissa | scholarship |
| ок. 1541 | `hv-1541-govinda-vidyadhara-usurps` | Говинда Видьядхара истребляет род Пратапарудры | political | orissa | later-chronicle |
| ок. 1542 | `hv-1542-satgaon-sur` | Саптаграм под властью Суров | economic | bengal | scholarship |
| 1545.05 | `hv-1545-sher-shah-death` | Гибель Шер-шаха под Калинджаром | political | north-india | later-chronicle |
| ок. 1550 | `hv-1550-ganga-shifts-east` | Ганга уходит на восток: мелеет Бхагиратхи, растёт Падма | natural | bengal | scholarship |
| 1556.01 | `hv-1556-akbar-accession` | Воцарение Акбара | political | north-india | later-chronicle |
| ок. 1559 | `hv-1559-mukunda-deva` | Мукунда-дева Харичандана — последний независимый царь Ориссы | political | orissa | epoch-source |
| 1568 | `hv-1568-kalapahar-orissa-falls` | Падение Ориссы; Калапахар в Пури | war | orissa | later-chronicle |

### Лица (40)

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


**Статистика:** по типам — political 28, war 20, foreign 10, building 6, religious 5, economic 5, natural 4, cultural 4;
по свидетельству — epoch-source 23, later-chronicle 22, scholarship 22, hagiography 15; 30 событий со ссылками на стихи
житий, 25 — со связями `lila_events`.
