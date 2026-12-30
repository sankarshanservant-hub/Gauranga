# План статей GauraLila — «Как это было»

Цель (решение пользователя, 2026-12-05): через раздел **GauraLila** проживать Гаура-лилу глубже, зная контекст;
статьи нужны и сайту, и игре (кодекс «Быт», подсказки к местам и лилам). Каждая статья — RU + EN
(`articles/<slug>.ru.md` / `.en.md`), 1500–3000 слов на язык, «изнутри эпохи», с привязкой к стихам житий, сносками на
источники, блоком «Знаете ли вы?» и строкой «Карточки к статье». Образец — `smarta-vaishnava.*.md`. Выгрузка —
`tools/export_gauralila.py` → `export/gauralila/articles.json`.

Приоритет: **1** — нужна игре сразу (Навадвипа, дом, кухня, деньги, путь); **2** — крупные периоды лилы; **3** — тематические
углубления. Статус: ✅ написана (RU+EN), 🔶 в работе, ⬜ не начата.

| № | slug | Тема и о чём | Для каких лил и мест игры | Опора (карточки / файлы) | Пр. | Статус |
|---|---|---|---|---|---|---|
| 0 | smarta-vaishnava | **Смарты и вайшнавы в Навадвипе.** Споры о громком Имени, касте, экадаши; Харидас, Кази. | Киртан у Шривасы, Кази, Харидас в Харинади | `smarta.yaml`, `smriti.yaml`, `hbv.yaml` | 1 | ✅ |
| 1 | day-in-navadvipa | **Один день в Навадвипе около 1500 года.** От брахма-мухурты и омовения в Ганге до толов, рынка, полуденной трапезы, вечерних лампад и ночного киртана; счёт времени в дандах и прахарах. | Детство и учёба Нимая, гхаты, тол, улицы; суточный цикл игры | `life.yaml` (danda-prahara, night, watchmen), `hbv.yaml` (утро), `food.yaml` (meal-times), `body.yaml`, `society.yaml` (navadvipa-city), `town.yaml` | 1 | ✅ |
| 2 | mishra-house | **Дом Джаганнатхи Мишры: устройство, кто где жил.** Хижины-чала, двор, туласи-манча, комната Божества, кухня, коровник, пруд; родня, слуги, гости; достаток бедного брахмана. | Локация `mishra-house/*` целиком | `home.yaml`, `household.yaml`, `kitchen.yaml`, `rites.yaml` (сутика-гхар) | 1 | ✅ |
| 3 | shachi-kitchen | **Кухня Шачиматы: что ели и как готовили.** Очаг, горшки, лист; рис и шукта, дал, шак; порядок блюд; бхога для Вишну; чистота стряпни; блюда, которые любил Господь. | `mishra-house/kitchen`, трапезы у Шачи и Адвайты, Панихати | `kitchen.yaml`, `food.yaml`, `achaya.yaml`, `recipes/`, `hbv.yaml` (bhoga) | 1 | ✅ |
| 4 | money-prices | **Деньги и цены: сколько стоили вещи при Махапрабху.** Каури, ганды, паны, кахан, тангка; рынок, меняла, подаяние; пересчёт по корзине. | Рынок, хат, кокосы Рагхавы, прасад в Пури, пошлины | `society.yaml` (prices, silver-taka…), `town.yaml` (cowrie-money), `units.yaml`, `UNITS.md`, `chandimangal.yaml`, `pires.yaml` | 1 | ✅ |
| 5 | road-to-puri | **Дорога в Пури: путь, переправы, сборщики пошлин, опасности.** Маршрут вдоль Ганги и через Орисcу, граница Гауды и Ориссы, Ремуна, Яджапур, Катак; ежегодный поход бенгальских преданных. | Путь после санньясы, ежегодные походы преданных с Шиванандой | `transport.yaml`, `puri.yaml` (ferries-tolls, raghava-jhali), `life.yaml` (gauda-orissa-war, dacoits), `regions.yaml`, `worship.yaml` (Ремуна, Сакши-Гопал) | 1 | ✅ |
| 6 | tols-navadvipa | **Толы Навадвипы: как учились.** Пашшала и мел, тол при доме пандита, Калапа и ньяя, рукописи и пальмовый лист, диспуты и «свиток победы». | Учёба Нимая у Гангадаса, своя школа, победа над Кешавой Кашмири | `society.yaml` (pathshala, sastra-subjects, scholars-debate, sacred-books), `town.yaml` (tol-school, manuscript-ink), `rites.yaml` (vidyarambha), `etiquette.yaml` (scholar-titles) | 1 | ✅ |
| 7 | bengali-year | **Год бенгальца: сезоны, праздники, работы.** Шесть времён года, лунный календарь, рисовый год, праздники вайшнавов и соседей, чатурмасья. | Календарь игры, сезонные события, праздники | `weather.yaml`, `life.yaml` (lunar-calendar, rice-year, chaturmasya), `worship.yaml` (festival-year), `food.yaml` (food-calendar), `shunya.yaml` (sp-farming-year), `hbv.yaml` (karttika, dola) | 1 | ✅ |
| 8 | puri-prataparudra | **Пури при Пратапарудре: храм, махапрасад, Ратха-ятра.** Царь-метельщик, дайты, снана-ятра, базар прасада, Гундича. | Все лилы в Пури | `puri.yaml`, `cult.yaml`, `epoch.yaml` (prasad-bazar, jagannatha-six-baths), `worship.yaml` (jagannatha-darshan) | 2 | ✅ |
| 9 | hussain-shah-bengal | **Бенгалия Хусейн-шаха и вайшнавы.** Султан, Гауда, Рамакели, Рупа и Санатана на службе, Кази, сборщики податей. | Рамакели 1514, тюрьма Санатаны, Кази, Гопинатха Паттанаяк | `society.yaml`, `epoch.yaml` (gauda-citadel), `pires.yaml` (habshi-court), `history/rulers.md` (только чтение) | 2 | ✅ |
| 10 | clothes-and-look | **Одежда и облик.** Дхоти и уттарья, сари без блузы, ткани и краски, тилака и шикха, украшения, кудри Нимая. | Облик персонажей игры | `dress.yaml`, `dress2.yaml`, `costumes.yaml`, `hbv.yaml` (тилака) | 1 | ✅ |
| 11 | womens-life | **Жизнь женщины.** Шачи, Лакшмиприя, Вишнуприя, Малини, Сита Тхакурани: дом, обеты, улу-дхвани, роды, вдовство. | Женская половина дома, свадьбы, рождение | `rites.yaml`, `chandimangal.yaml`, `smriti.yaml` (widow-life), `etiquette.yaml` (women-modesty) | 2 | ✅ |
| 12 | rivers-and-boats | **Реки и лодки.** Ганга-Бхагиратхи, Джаланги, паводки; лодки и паромы; купцы; переправа вплавь. | Гхаты, водные игры, путь купцов | `habib.yaml`, `transport.yaml`, `weather.yaml` (ganga-flood), `chandimangal.yaml` (ganga-route) | 2 | ✅ |
| 13 | healers-medicine | **Лекари и лекарства.** Вайдьи, масла от вайю, трипхала, лихорадка и холера, змеиный укус, болезни дороги. | «Безумие» Нимая и лечение маслами, язвы Санатаны | `health.yaml`, `town.yaml` (vayu-oil-cure), `society.yaml` (vaidya-physician) | 3 | ✅ |
| 14 | no-chili | **Без чили: чем острили.** Перец, длинный перец, имбирь, горчица; чего ещё не было (картофель, томат, табак, чай). | Кухня, рецепты | `food.yaml` (spices), `flora.yaml` (new-world-plants-absent), `highlights.yaml`, `recipes/` | 3 | ✅ |
| 15 | sannyasi-life | **Санньяса и странствия: что носил и как жил санньяси.** Каупина, аруна-васа, данда и камандалу, бхикша, правила Махапрабху. | Санньяса в Катве, Пури, Гамбхира | `dress2.yaml`, `food.yaml` (bhiksha), `etiquette.yaml`, `worship.yaml` (sannyasa-katwa) | 2 | ✅ |
| 16 | portuguese-coast | **Португальцы у берегов Бенгалии.** «Хармад», Читтагонг и Сатгаон, морская торговля, Малакка. | Фон эпохи; купцы Саптаграма | `pires.yaml`, `socform.yaml`, `highlights.yaml` (harmad), `history/` (только чтение) | 3 | ✅ |
| 17 | south-india-1510 | **Юг Индии во время паломничества Махапрабху (1510–1512).** Курма, Годавари, Шрирангам, Удупи, Пандарпур; народы и школы Юга. | Южное паломничество | `regions.yaml`, `history/rulers.md` (Виджаянагара; только чтение) | 2 | ✅ |
| 18 | vrindavan-1515 | **Вриндаван и Матхура в 1515 году.** Леса Враджа, Говардхан, санодия-брахманы, Праяга, Каши. | Путешествие во Вриндаван | `regions.yaml`, `smarta.yaml` (sanodiya-brahmana), `fauna.yaml` | 2 | ✅ |
| 19 | kirtan-music | **Музыка киртана: инструменты.** Кхол-мриданга, караталы, раковина; четырнадцать мридангов; оркестр праздника; певец панчали. | Киртан у Шривасы, Ратха-ятра, шествие к Кази | `music.yaml`, `michell.yaml` (panchali-singer), `puri.yaml` (kirtan-groups), `shunya.yaml` (festival-drums) | 2 | ✅ |
| 20 | sounds-animals | **Животные и звуки Навадвипы.** Коровы, шакалы, кокила, змеи, крокодилы Ганги, светлячки; звуки дня и ночи. | Звуковой ландшафт игры | `fauna.yaml`, `household.yaml` (house-animals), `research/audio.md` | 2 | ✅ |
| 21 | childhood-nimai | **Детство Нимая: обряды и игры.** Сутика-гхар, имя-оберег, аннапрашана, мел в руке, шалости на Ганге. | Детские лилы | `rites.yaml`, `life.yaml` (ganga-boyhood, child-mischief) | 1 | ✅ |
| 22 | wedding | **Свадьба Вишвамбхары и Вишнуприи.** Адхиваса, шествие с фейерверком, обряд, дары, улу-дхвани. | Свадебная лила | `rites.yaml` (adhivasa, wedding-*), `chandimangal.yaml` (stri-achar, wedding-gifts) | 2 | ✅ |
| 23 | worship-at-home | **Как поклонялись дома и в храме.** Шалаграма, туласи, шестнадцать подношений, арати, бхога, экадаши. | `mishra-house/thakur-ghar`, храмы | `worship.yaml`, `hbv.yaml`, `home.yaml` | 2 | ✅ |
| 24 | neighbours-faiths | **Соседи по вере: Чанди, Манаса, Дхарма, пиры.** Кому поклонялись соседи, — спокойно и с вайшнавской позиции. | Улицы Навадвипы, Кази | `worship.yaml` (chandi, manasa), `shunya.yaml`, `life.yaml` (pirs-fakirs), `chandimangal.yaml` | 3 | ✅ |
| 25 | night-and-danger | **Ночь, воры и разбойники.** Темнота, факелы, стража, дакойты, тигры, оружие патанов. | Ночные сцены, путь | `life.yaml` (night, torches, watchmen, dacoits, weapons-pathans), `fauna.yaml` (tiger) | 3 | ✅ |
| 26 | gauda-capital | **Гауда — столица султанов.** Цитадель, ворота, мечети, монетный двор, хабши, пальмовые хижины. | Рамакели, Гауда | `epoch.yaml`, `socform.yaml`, `pires.yaml`, `highlights.yaml` | 3 | ✅ |
| 27 | crafts-trades | **Ремёсла и касты Навадвипы.** Ткачи, гончары, шанкхари, гопы, маякары, кузнецы, ростовщики; как Нимай ходил по лавкам. | Прогулки Нимая по рынку (ЧБ Ади 12) | `town.yaml`, `society.yaml`, `dasgupta.yaml`, `habib.yaml` (craft-map) | 2 | ✅ |
| 28 | ratha-yatra-pilgrim | **Ратха-ятра глазами паломника.** Сборы в Пури, Гундича-марджана, колесницы и канаты, семь киртан-групп, Хера-панчами, толпа и прасад; где стоять и что видно. | Ратха-ятра (ЧЧ Мадхья 12–14), Гундича, Айтота | `puri.yaml`, `epoch.yaml` (six baths), `worship.yaml` (jagannatha-darshan), `history/calendar.md` | 2 | ✅ |
| 29 | orissa-travel | **Как путешествовали по Ориссе: переправы, сборы, ночлеги.** Паромы и лодочники, заставы и сборщики пошлин, дхарамшалы и храмовые дворы, проводники, еда в пути, счёт дней пути. | Путь в Пури, на юг и обратно; походы Шивананды | `puri.yaml` (ferries-tolls), `transport.yaml`, `travel.yaml`, `regions.yaml` | 2 | ✅ |
| 30 | navadvipa-monsoon | **Навадвипа в сезон дождей и ночью.** Разлив Ганги, лодки вместо улиц, сырость и лихорадка, лягушки и светлячки, чатурмасья, ночные киртаны за закрытыми дверями. | Чатурмасья, ночной киртан у Шриваса, Нитьянанда и крокодилы | `weather.yaml`, `nature.yaml`, `fauna.yaml`, `life.yaml` (night) | 2 | ✅ |
| 31 | vrindavan-gosvamis-after | **Гаудия-вайшнавы после Махапрабху: Госвами Вриндавана.** Рупа и Санатана в лесах Браджа, обретение Божеств, первые храмы, книги и рукописи, путь книг в Бенгалию. | Эпилог игры, Вриндаван после 1533 | `history/events.yaml` (hv-1517-rupa-vrindavana, hv-1533-govinda-first-temple, hv-1532-vidagdha-madhava, hv-1537-lalita-madhava), `travel.yaml` | 2 | ✅ |
| 32 | jagannatha-temple-day | **Один день храма Джаганнатхи.** Порядок служб от мангала-арати до сна, слуги-севаки, подношения и кухня, Гаруда-стамбха, где стоял Господь. | Даршаны в Пури, Гаруда-стамбха, Гамбхира | `puri.yaml`, `epoch.yaml`, `worship.yaml`, `food.yaml` (jagannatha-sweets) | 2 | ✅ |
| 33 | kashi-prayaga | **Варанаси и Праяга около 1515 года.** Города санньяси и пандитов, Пракашананда, Тапана Мишра, Чандрашекхара; гхаты, Вишвешвара, слияние рек. | ЧЧ Мадхья 17–20, 25: Каши и Праяга | `regions.yaml`, `travel.yaml`, `history/events.yaml` | 3 | ✅ |
| 34 | names-titles-address | **Имена, титулы и обращения.** Как звали друг друга брахманы, вайдьи, каястхи, мусульмане; «Пандит», «Тхакур», «Кхан», «Маллик»; почтительные и бранные слова. | Диалоги игры, подписи персонажей | `etiquette.yaml`, `society.yaml`, `smarta.yaml` | 3 | ✅ |
| 35 | gambhira-last-years | **Гамбхира: последние годы в Пури.** Комната Господа, Сварупа и Рамананда, Говинда у двери, ночи разлуки, распорядок дня санньяси. | Антья-лила, дом Каши Мишры | `puri.yaml`, `home.yaml`, `life.yaml` | 3 | ✅ |
| 36 | navadvipa-map | **Карта Навадвипы: острова, гхаты, кварталы.** Где жили Шривас, Мурари, Чханд Кази, Гангадас; гхаты и рынки; как всё изменило русло Ганги. | Навигация по Навадвипе в игре | `regions.yaml`, `town.yaml`, `society.yaml` (navadvipa-city) | 2 | ✅ |
| 37 | letters-and-books | **Письма, рукописи и переписчики.** Пальмовый лист и бумага, чернила, гонцы, письмо Рупы Санатане, копия «Брахма-самхиты», как книги расходились. | Письма в лилах, «Брахма-самхита», книги Госвами | `town.yaml` (manuscript-ink), `society.yaml` (sacred-books) | 3 | ✅ |
| 38 | bengal-before-gauranga | **Торговцы лошадьми.** Навадвипа и Бенгалия от Лакшманы Сены до Хусейн-шаха: падение Нудии, свои султаны, раджа Ганеша, пророчество о царе-брахмане. | Явление Господа (гороскоп), гонения в Надии | `history/events.yaml` (до 1450) | 2 | ✅ |

## Журнал

- 2026-12-05 — план составлен (28 тем, из них 1 написана ранее). Статусы обновляются после каждой статьи.
- 2026-12-05 — написаны 8 статей (RU+EN, по 1600–2750 слов): day-in-navadvipa, mishra-house, shachi-kitchen,
  money-prices, road-to-puri, tols-navadvipa, bengali-year, puri-prataparudra. Новых карточек не понадобилось.
  Замечено для владельцев карточек: в `mc-king-attire` (dress2.yaml) ЧЧ Мадхья 14.129–130 описывает шествие Лакшми
  на Хера-панчами, а не царское; в переводе ЧЧ Мадхья 3.56 «розовая вода» — в оригинале *сува̄сита джала*
  («благоуханная вода»). Следующие по приоритету: clothes-and-look, childhood-nimai, sannyasi-life.
- 2026-12-05 — написаны ещё 13 статей (RU+EN, ок. 1470–1940 слов RU / 1820–2390 EN): clothes-and-look,
  childhood-nimai, sannyasi-life, hussain-shah-bengal, rivers-and-boats, womens-life, kirtan-music, wedding,
  worship-at-home, crafts-trades, sounds-animals, south-india-1510, vrindavan-1515 — все темы приоритетов 1–2 закрыты.
  Использованы `history/rulers.md`, `eclipses.md`, `calendar.md` и события `events.yaml` (только чтение). Новых карточек
  не понадобилось. Осталось 6 тем приоритета 3: healers-medicine, no-chili, portuguese-coast, neighbours-faiths,
  night-and-danger, gauda-capital.
- 2026-12-05 — написаны последние 6 тем приоритета 3 (RU+EN, ок. 970–1270 слов RU / 1190–1510 EN):
  healers-medicine, no-chili, portuguese-coast, neighbours-faiths, night-and-danger, gauda-capital — все 28 тем плана
  закрыты. Новых карточек не понадобилось. Добавлены 10 новых тем (№ 28–37, ⬜), полезных для игры и проживания лил:
  ratha-yatra-pilgrim, orissa-travel, navadvipa-monsoon, vrindavan-gosvamis-after, jagannatha-temple-day, kashi-prayaga,
  names-titles-address, gambhira-last-years, navadvipa-map, letters-and-books.
- 2026-12-06 — написаны все 10 новых тем № 28–37 (RU+EN, ок. 840–1065 слов RU / 1030–1310 EN): ratha-yatra-pilgrim,
  orissa-travel, navadvipa-monsoon, vrindavan-gosvamis-after, jagannatha-temple-day, kashi-prayaga, names-titles-address,
  gambhira-last-years, navadvipa-map, letters-and-books — план закрыт полностью (38 тем). Поздние источники
  («Бхакти-ратнакара», XVIII в.; исследования) помечены в сносках. Поправлены карточки в `life.yaml`: mc-dacoits (порядок
  по ЧБ Антья 5: сон и обвинение Чанди, затем вино и мясо перед вторым набегом), mc-weapons-pathans (рога в ЧЧ Мадхья
  18.174 нет — *пхукари*, «крикнув»). Новых карточек не понадобилось.
- 2026-12-30 — `bengal-before-gauranga` (RU+EN, ок. 1400 / 1800 слов): предыстория по новым событиям 1100–1450; источники —
  Минхадж, «Рияз», Банерджи, Джаянанда, ЧБ Ади 3. Написано по руководству «Живой текст».
