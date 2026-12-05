# Журнал исполнителя socform (2026-12-05)

Источники: Bhaduri, *Social Formation in Medieval Bengal* (2001) — OCR из scratchpad (не в репозитории);
Dimock 1975 (в Baumer ed.) — только с. 1–12. Оба под охраной — факты своими словами.

1. Титул: автор — Reena Bhaduri, первое изд. октябрь 2001, Bibhasa (Kolkata), ISBN 81-87337-11-7.
2. Номера страниц в OCR стоят внизу страницы (проверено по началу гл. 5: «106» перед заголовком главы на с. 107).
   Опечатка OCR: «143» вместо 148 (стр. гл. 6).
3. Прочитаны целиком: гл. 7 (с. 165–196), гл. 8 (с. 197–223, остаток — выборочно), заключение с. 236–241.
   Гл. 5–6 — выборка предложений по ключевым словам (подати, заминдары, урожаи, орошение, соль, пахари).
   Гл. 1–4 — только места о Чайтанье (p. 83–87 повторяют заключение) — не разбирались подробно.
4. Димок — прочитан целиком (с. 1–12). Остальные статьи сборника Баумера (XVII–XX вв.) не брались.
5. Сверка с житиями (`hgrep.py`): Субуддхи Рай и пруд — ЧЧ Мадхья 25.180–187; дорога Нрисимхананды — ЧЧ Мадхья
   1.155–162; засуха из-за киртана (страх пашанди) — ЧБ Ади 16.256–259; засуха и дождь при рождении — ЧБ Ади 4.47.
   Тупики: «мост», «батрак/наёмн», «монетн/чекан», «кирпич» (как стройматериал) — в житиях не найдено.
6. ⚠ Не перенесено: (а) утверждение Бхадури (p. 137), что Хусейн-шах освободил Навадвипу от податей, — ссылка на ЧЧ
   неточна, в наших переводах не найдено; (б) Димок: Санатана — «дервиш-суфий»; (в) социологические «причины»
   вайшнавского движения и ухода Махапрабху в Пури; (г) объяснение пророчества о «брахмане-царе» заимствованием из
   сюжета Кансы.
7. Новые соотношения денег — в конце `socform-facts.md` (units.yaml не трогал). «8906 каури = тангка» у Бхадури —
   вероятно, опечатка (Пиреш: 8960).

## Итог работы
- Новые карточки — `items/socform.yaml` (7): mc-irrigation, mc-field-labourer, mc-masons-terracotta,
  mc-roads-embankments, mc-rent-free-lands, mc-mint-treasury, mc-ports-chittagong-satgaon.
- Highlights (3) — в конце `items/highlights.yaml`: mc-hl-boastful-mason, mc-hl-new-sultan-new-coins, mc-hl-no-word-muslim.
- Дополнены через `patch_sources.py` (sources + evidence_note ru/en) 36 карточек: peasant-revenue, revenue-collector,
  landlord-estate, ferries-tolls, hat-market, cowrie-money, silver-taka, sugar-trade, sugarcane-gur, bark-paper,
  boat-types, weaver, spinning, loom, bengal-cotton, jute, silk-kinds, grain-baskets-chests, ghee-oil-salt,
  mustard-sesame, rice-year, blacksmith, elephants-horses, gauda-citadel, navadvipa-city, merchants-saptagram,
  muslims-in-the-lilas, kazi-nagar-kirtan, village-kinship, sultan-gauda, town-quarters, sea-trade-malacca,
  moneylender, pirs-fakirs, prices, plough-bullocks.
- Проверка для mc-hl-no-word-muslim: в транслитерации ЧБ (`chaitanya-bhagavata/ed`) и пословного ЧЧ (`ed/vcd`)
  *йавана* (≈ 37) и *млеччха* (≈ 25+) есть, *мусалман* — нет; *хинду* — только ЧЧ Ади 17.
- Не найдено в житиях: батраки, мосты, монетный двор, кирпичное строительство Гауды.
