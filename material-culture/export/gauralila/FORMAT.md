# Выгрузка GauraLila — формат

Собирается командой `python3 material-culture/tools/export_gauralila.py` из `items/*.yaml`, `recipes/recipes.yaml`,
`units.yaml`, `history/*.yaml`, `history/data/*.json` (расчёт затмений и календаря) и базы лил (`lila-db/export/lilas.json`). Не править вручную — пересобирать.

| Файл | Что внутри |
|---|---|
| `aliases.json` | {старый id → действующий id} для слитых карточек (старые ссылки сайта/игры не ломаются) |
| `items.json` | все карточки: `id`, `aliases` (прежние id слитых карточек — ссылки на них ведут сюда), `kind` (`item` — предмет/явление, `highlight` — «Знаете ли вы?»), `title`/`text` {ru,en}, `rubric` и `rubric_title`, `evidence` {level, label, note}, `hagiography` (стихи), `sources`, `lilas` (id лил из lila-db, где этот предмет встречается), `see` (связанные карточки), `images`, `audio`, `recipe`, `quantities` (количества в тексте для калькулятора), `game`, `internal` (visual_refs — образцы из охраняемых книг для художников, **не показывать публично**; todo; файл) |
| `recipes.json` | сборник «Кухня Махапрабху» (40 рецептов; поле `card` — id карточки блюда) |
| `units.json` | меры и деньги эпохи + опорная корзина цен и адрес курса валют (см. `material-culture/UNITS.md`) |
| `media.json` | все изображения и звуки: файл, лицензия, автор, источник, к какой карточке |
| `lila_links.json` | id лилы → карточки, которые к ней относятся (сцена → «что вокруг») |
| `codex_map.json` | ключ кодекса игры (`hs_*`) → карточки |
| `history_events.json` | исторические события 1459–1568 по годам (`history/events.yaml`: дата и её точность, лица, места, жития, связи с лилами и карточками, спорные версии); `layer` — `lila` / `context`, `lila_links` — события lila-db) |
| `lila_events_history.json` | слой **lila**: исторические события, в которых участвует Господь или Его спутники (описаны в житиях или связаны с лилами через `lila_events`) — показываются вместе с лилами |
| `context_events.json` | слой **context**: фон эпохи (султаны, войны, португальцы, соседние державы, надписи) — отдельная тема сайта; связь с лилами, если есть, — `lila_events`/`lila_links` |
| `eclipses.json` | расчётные затмения 1450–1570 (все 550 по NASA Canon): `id` (`ecl-<дата UT>-l/s`), `kind` (lunar/solar), `type`, даты `date_julian`/`date_gregorian`, `ut_greatest`, величины и продолжительности по NASA, `local.navadvipa`/`local.puri` — местные обстоятельства (контакты по местному среднему времени, высота Луны/Солнца, фаза и покрытие, `status`: visible / partly / not-visible / penumbral-only / penumbral-phase-only), `calendar` (лунный месяц, адхика, титхи, Шака, бенгальский солнечный месяц ≈ день), `local_date_navadvipa`, `weekday_navadvipa`, `night_of`, `visible`, `core` (1486–1534); у связанных с лилами — `history_event`, `lila_events`, `hagiography`. Метод — `history/eclipses.md` |
| `calendar.json` | расчётный календарь праздников 1486–1534: `feasts` (Гаура-пурнима, Рама-навами, Чандана-, Снана-, Ратха-ятра, Хера-панчами, Бахуда, экадаши чатурмасьи, Джанмаштами, Радхаштами, Раса-пурнима; юлианская и григорианская дата, день недели, место, месяц/титхи, Шака, `kshaya`, `month_border`, начало и конец титхи), `adhika_months`. Метод — `history/calendar.md` (±1 день против панджик эпохи) |
| `articles.json` | статьи GauraLila (`articles/<slug>.<lang>.md`): id, slug, заголовок и markdown по языкам, связанные карточки `items` |
| `prasadam.json` | 41 рецепт и 4 меню трапез в формате приложения «Прасадам» (HareKrishna, `docs/KITCHEN.md`); собирает `recipes/export_prasadam.py`, с `--into` — сразу в каталог приложения |
| `history_persons.json` | исторические лица (`history/persons.yaml`): справки о лицах; `same_as` — тег lila-db (тогда это историческая справка к лицу из базы лил); `layer` — `lila` / `context`; у лиц фона — `lila_links` (события lila-db, с которыми лицо связано) |
| `lila_persons.json` | слой **lila**: участники лил (есть тег lila-db и сами действуют в лилах: Хусейн-шах, Рупа и Санатана как сановники, Чанд Кази, Пратапарудра и др.) |
| `context_persons.json` | слой **context**: правители и прочие лица эпохи, в лилах лишь упомянутые или не упомянутые (связь — `lila_links`) |
| `meta.json` | дата, счётчики, рубрики, требования к атрибуции |

**Калькулятор.** `quantities` — найденные в тексте количества (`{lang, match, value, unit}`); приложение подсвечивает
`match` в тексте и показывает пересчёт по `units.json` и настройкам пользователя (валюта, метрическая/имперская система).

**Связь с лилами.** Строится по пересечению стихов (ЧЧ, ЧБ, Мурари, Лочан); ссылки на «Бхакти-ратнакару» и др. пока
не связываются автоматически.

**Атрибуция.** Для CC BY и CC BY-SA обязательно показывать автора и лицензию (`media.json`); курсы валют — ExchangeRate-API.
