# «Дайника Надия-пракаш» (দৈনিক নদীয়া-প্রকাশ)

Ежедневная газета Гаудия Матха, Майяпур, с 1926 г. В репозитории самих томов нет: сканы лежат на archive.org, ниже 26 разных записей (найдена 31, пять — дубли). Большинство томов — примерно по 1200 страниц большого формата в несколько колонок.

- Распознанный текст (`_djvu.txt`) есть, но очень грязный: поиск находит лишь малую часть. В записях 514568 и 514579 (1927–1929) он негоден совсем.
- Страница картинкой: `https://archive.org/download/<id>/page/n<N>_w2400.jpg`; лист по месту в тексте — через `_hocr_searchtext.txt.gz` и `_hocr_pageindex.json.gz`.

- Всё сразу (31 PDF, 4,5 ГБ, и распознанный текст): `python3 fetch.py <папка>`; размеры и md5 — `manifest.tsv`.
- Сразу на Google Диск: [блокнот Colab](https://colab.research.google.com/github/sankarshanservant-hub/Gauranga/blob/claude/book-translation-tesseract-bengali-yaygag/sources/nadiya-prakash/nadiya_prakash_to_drive.ipynb).
- Избранные статьи газеты двумя книгами издала Гаудия Миссия (том 2 — 2001 г.): [том 1](https://archive.org/details/YxTa_nadiya-prakashera-prabandhavali-prathama-khanda-bengali-gaudiya-mission),
  [том 2](https://archive.org/details/ukgm_nadiya-prakashera-prabandhavali-dvitiya-khanda-bengali-gaudiya-mission). По предисловию: газета выходит с марта 1926 г. дважды в неделю,
  ежедневно — с 28 февраля 1928 г. Набор современный, распознан чисто: удобный указатель к статьям (предисловия и примечания издателей не воспроизводить).

- На Google Диске пользователя: [папка со сканами](https://drive.google.com/drive/folders/14iV5-3m3fhiaiYJp-noQjyyxS3XSbOND).
- Как устроены номера и чем газета отличается от «Harmonist», «Гаудии» и «Гаудия-даршан» — [STRUCTURE-journals.md](STRUCTURE-journals.md).

## Найдено
- [Санньяса Шрилы Б. Р. Шридхара Махараджа, 24.09.1930](1930-09-24-sannyasa.md)
- [Лекция Шрилы Шридхара Махараджа в Бомбее, 11.11.1933](1933-11-11-sridhar-maharaj-bombay.md) — номера 29 и 30.11.1933 (скан 324244, листы 582, 584, 592); переведена, RU и EN.
- [Лекция Шрилы Бхактисиддханты о Веданте, 27.08.1933](1933-08-27-vedanta-prabhupada.md) — по сборнику, том 1, с. 1–4; переведена, RU и EN. Сверена со сканом 28.12.2026. Для портала (RU, EN) — `nadiya-prakash-lectures/`, ES — `bhaktisiddhanta-es/nadiya-prakash-lectures/`.
- «Лекция Шрилы Пури Махараджа» — сборник, том 1, с. 75–79; не переведена.
- О Шридхаре Махарадже в том же скане 324244 (номера страниц — приблизительно, по распознанному тексту, ±25): Карачи (~816, 947), Лахор и Шикарпур (~1016), ~1077. Не прочитано.

## Объём (оценка 27.12.2026)
26 томов, 26 807 листов, по распознанному тексту ≈ 22 млн бенгальских слов; из них до конца 1935–36 г. — 17 917 листов, ≈ 15 млн.
Все переведённые тексты портала Шрилы Бхактисиддханты — ≈ 270 тыс. русских слов. В номере вместе с духовными статьями — общие новости, объявления, списки
матхов, реклама. Два тома избранных статей (Гаудия Миссия) — ≈ 105 и 143 тыс. слов. Переводить целиком нет смысла; предложение — выборка.

## Тома
Газетный год идёт с марта (фалгун) по февраль: том 1 — 1926–27. Годы сверены по датам на страницах выборочно (тома 3, 4, 8, 16, 17, 19, 20), остальные посчитаны
по номеру тома; годы в каталоге archive.org местами сдвинуты. Всего 26 файлов, около 26 800 листов. Внутренних пропусков выпусков не проверяли.

Не хватает: тома 1 и 2 (1926–28, до ежедневного выхода), 11 (март 1936 — февраль 1937, в нём уход Шрилы Бхактисиддханты), 18 (1943–44), вторые половины томов 13 и 14, первая половина тома 15.

| Том | Запись | МБ |
|---|---|---|
| 1928-29 том 3 | [in.ernet.dli.2015.514568](https://archive.org/details/in.ernet.dli.2015.514568) | 158 |
| 1929-30 том 4, часть 1 (второй экземпляр) | [in.ernet.dli.2015.357027](https://archive.org/details/in.ernet.dli.2015.357027) | 116 |
| 1929-30 том 4, часть 1 | [in.ernet.dli.2015.514579](https://archive.org/details/in.ernet.dli.2015.514579) | 72 |
| 1929-30 том 4, часть 2 | [in.ernet.dli.2015.352336](https://archive.org/details/in.ernet.dli.2015.352336) | 222 |
| 1930-31 том 5, часть 1 | [in.ernet.dli.2015.357111](https://archive.org/details/in.ernet.dli.2015.357111) | 93 |
| 1930-31 том 5, часть 2 | [in.ernet.dli.2015.352373](https://archive.org/details/in.ernet.dli.2015.352373) | 244 |
| 1931-32 том 6, часть 1 | [in.ernet.dli.2015.357013](https://archive.org/details/in.ernet.dli.2015.357013) | 251 |
| 1931-32 том 6, часть 2 | [in.ernet.dli.2015.324245](https://archive.org/details/in.ernet.dli.2015.324245) | 133 |
| 1932-33 том 7, часть А | [in.ernet.dli.2015.324247](https://archive.org/details/in.ernet.dli.2015.324247) | 254 |
| 1932-33 том 7, часть Б | [in.ernet.dli.2015.324246](https://archive.org/details/in.ernet.dli.2015.324246) | 242 |
| 1933-34 том 8, часть 1 | [dli.bengal.10689.19649](https://archive.org/details/dli.bengal.10689.19649) | 252 |
| 1933-34 том 8, часть 2 | [in.ernet.dli.2015.324244](https://archive.org/details/in.ernet.dli.2015.324244) | 252 |
| 1934-35 том 9, часть 1 | [in.ernet.dli.2015.357115](https://archive.org/details/in.ernet.dli.2015.357115) | 101 |
| 1934-35 том 9, часть 2 | [in.ernet.dli.2015.357113](https://archive.org/details/in.ernet.dli.2015.357113) | 225 |
| 1935-36 том 10, часть 1 | [in.ernet.dli.2015.357039](https://archive.org/details/in.ernet.dli.2015.357039) | 98 |
| 1935-36 том 10, часть 2 | [in.ernet.dli.2015.357051](https://archive.org/details/in.ernet.dli.2015.357051) | 218 |
| 1937-38 том 12, часть 1 | [in.ernet.dli.2015.357063](https://archive.org/details/in.ernet.dli.2015.357063) | 216 |
| 1937-38 том 12, часть 2 | [in.ernet.dli.2015.357076](https://archive.org/details/in.ernet.dli.2015.357076) | 99 |
| 1938-39 том 13, часть 1 | [in.ernet.dli.2015.357088](https://archive.org/details/in.ernet.dli.2015.357088) | 181 |
| 1939-40 том 14, часть 1 | [in.ernet.dli.2015.357100](https://archive.org/details/in.ernet.dli.2015.357100) | 82 |
| 1940-41 том 15, часть 2 | [in.ernet.dli.2015.357109](https://archive.org/details/in.ernet.dli.2015.357109) | 76 |
| 1941-42 том 16, часть 1 | [in.ernet.dli.2015.352724](https://archive.org/details/in.ernet.dli.2015.352724) | 79 |
| 1941-42 том 16, часть 2 | [in.ernet.dli.2015.352726](https://archive.org/details/in.ernet.dli.2015.352726) | 48 |
| 1942-43 том 17 | [in.ernet.dli.2015.357110](https://archive.org/details/in.ernet.dli.2015.357110) | 85 |
| 1944-45 том 19 | [in.ernet.dli.2015.352349](https://archive.org/details/in.ernet.dli.2015.352349) | 42 |
| 1945-46 том 20 | [in.ernet.dli.2015.352361](https://archive.org/details/in.ernet.dli.2015.352361) | 65 |

Дубли (те же сканы под другими номерами): `dli.bengal.10689.16555` = `in.ernet.dli.2015.514568`, `dli.bengal.10689.16574` = `in.ernet.dli.2015.514579`, `dli.bengal.10689.23122` = `in.ernet.dli.2015.357013`, `dli.bengal.10689.18428` = `in.ernet.dli.2015.352724`, `dli.bengal.10689.18425` = `in.ernet.dli.2015.352726`.
