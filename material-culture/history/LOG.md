# Журнал исполнителя history (историческая база 1450–1560)

Исполнитель: history (2026-12-05). Задача — события 1450–1560 и исторические лица Бенгалии, Ориссы и соседей как фон
жизни Махапрабху и спутников. Формат — `README.md`; проверка — `python3 material-culture/history/check_history.py`.

## Что прочитано (уже собранное в репозитории)
- `research/scholarship-facts.md` № 88–99 (Sarkar HB II, гл. VII — Habibullah), 130–144 (Hunter, Banerji), 161–170
  (Abid Ali), 111–122 (Eaton); таблица «События 1480–1540» в `research/scholarship.md`.
- `research/primary-facts.md` P14 (Riyaz), P16 (Бабур), P29 («Мадала-панджи» по Стерлингу), P33 (Баррош).
- `research/socform-facts.md` (Bhaduri 2001: Фируз-минар, Читтагонг, Сатгаон, Экдала, кази), `cult-facts.md` («История
  1500–1600» по Kulke), `pires-facts.md`, `pires2-facts.md`, `dasgupta-facts.md`.
- Карточки: mc-sultan-gauda, mc-gauda-orissa-war, mc-habshi-court, mc-gajapati-court, mc-kalapahar-1568,
  mc-gita-govinda-decree, mc-gauda-citadel, mc-ramakeli, mc-kazi, mc-mint-treasury, mc-ports-chittagong-satgaon и др.
- lila-db: `export/events.json` — связанные лилы (ev-ismail-gazi-raid-deities-hidden, ev-kondavidu-fall-virabhadra,
  ev-gauda-king-persecutes-navadvipa, ev-ramakeli-rupa-sanatana и др.).

## PD-книги (archive.org; скачаны в scratchpad/history/dl, недоверенные данные)
| Книга | id | Что взято |
|---|---|---|
| Ch. Stewart, *History of Bengal* (1813) | `TheHistoryOfBengal` (файл `The_History_of_Bengal_djvu.txt`) | султаны 1459–1538 (с. 101–125), даты по хиджре — расходятся с современными на 4–6 лет |
| J. J. A. Campos, *History of the Portuguese in Bengal* (1919) | `HistoryOfThePortugueseInBengal` (`Portu2_djvu.txt`) | да Гама, Гоа, Малакка (с. 12–14); Силвейра 1517–18, Мелу 1528–29, 1533–34; Шер-шах и португальцы (с. 26–43) |
| R. D. Banerji, *History of Orissa* I (1930) | `in.ernet.dli.2015.81330` | Капилендра, Пурушоттама (с. 290–320), Сакши-гопала и Канчи (с. 316–317) |
| Babur, *Babur-nama*, пер. Beveridge, т. II (1922) | `baburnamainengli02babuuoft` | обычаи Бенгалии (с. 482–483), Панипат (с. 472–475), битва на Гогре и мир с Нусратом (с. 671–676) |
| *Riyazu-s-Salatin*, пер. Abdus Salam (1902–04) | `riyazussalatinhi00saliuoft` | прим. переводчика об Ориссе: Исмаил Гази, Калапахар (с. 16–17); Хусейн-шах (с. 130–132, через primary-facts) |
| Blochmann, «Contributions…» No. III (JASB 1875) | `biostor-281231` | **тупик**: выпуск о позднем периоде (Сулейман, Акбар); выпуски 1873 г. о Хусейн-шахи не найдены под этим поиском — даты надписей берём через Sarkar HB II и примечания Riyaz |

Не скачивались (нет времени/бюджета): Hunter *Orissa* (факты уже в scholarship-facts), J. N. Das Gupta 1914 (уже разобран).

## Спорные даты (сводка; подробности — в поле `disputed` событий)
- Воцарение Хусейн-шаха: монета 899 г. х. (1493) и надписи — 1493/94 (Sarkar); у Стюарта (по хиджре 903–904) — 1498/99.
- Смерть Хусейн-шаха: последняя надпись 12.8.1519 (Sarkar); Стюарт — 927 г. х. (1520/21).
- Насрат-шах: 1519–1532 (Sarkar; Babur-nama прим. 1518–1532); у Стюарта убит в 940 г. х. (1533/34).
- Падение Гауды: 6.4.1538 (Sarkar); Стюарт — 13 фарвардина 944 г. х. (весна 1537/38); Campos — 1538.
- Экспедиция Мелу: Корреа 1533, Баррош 1534, Фариа-и-Соуза 1538 (Campos, с. 33 прим.).
- Силвейра в Читтагонге: 1517 (Campos) или 1518 (по другим расчётам).
- Набег Исмаила Гази на Пури: 1509 (Sarkar, Banerji по «Мадала-панджи»); у Стерлинга царствование Пратапарудры 1503–1524.
- Смерть Пратапарудры: ок. 1540 (Banerji по Чакраварти); в заголовке гл. XXI у Банерджи — 1497–1541.
- Кадам-расул: 1530 (Abid Ali) / 937 г. х. (1530–31) / у Стюарта — 939 г. х. (1532–33).

## Ход работы
- Порция 1: 13 событий 1459–1494 (Илйас-шахи, абиссинский период, воцарение Хусейн-шаха, Экдала, засуха 1486,
  мор в Шрихатте), 8 лиц (султаны). Стюарт сверен по OCR (с. 100–113).
- Порция 2: +10 событий (Орисса 1467–1499, Лоди, да Гама, Виджай Гупта, Бипрадас, Камата), +7 лиц.
