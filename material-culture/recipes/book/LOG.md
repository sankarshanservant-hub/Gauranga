# Журнал поиска иллюстраций для «Кухни Махапрабху»

Правила: только PD, CC0, CC BY, CC BY-SA (Wikimedia Commons, Openverse; Unsplash/Pexels License); NC/ND — нет.
Не брать фото с чили, картофелем, томатом на виду. Не выдавать фото другого блюда за это блюдо.

## 2026-12-06

- Взяты из репозитория (`material-culture/img/`, лицензии — по карточкам): гончар с посудой (Devis, ок. 1797, PD) —
  обложка; дхенки (CC BY-SA 3.0) — глава I; шил-нора (CC0) — глава III; Яшода и Кришна у маслобойки (Калигхат,
  ок. 1890, CC0, Cleveland Museum of Art) — глава VI.
- Wikimedia Commons API: первый пробный запрос (`shukto`) прошёл — нашлись «Shukto-Ahare Bangla 2016 DSC 7615.jpg»,
  «Shukto, a Bengali dish.jpg» (CC BY-SA 4.0); дальше все запросы — HTTP 429 (Too Many Requests) с общего IP;
  поиск идёт медленно, с паузами 9 с и ожиданием 150 с после каждого 429.
- Openverse API (`api.openverse.org`): 429, «throttled, available in ~38 000 s» — недоступен в этот день.
- Неофициальный поиск Unsplash — не использовался (нет открытого API без ключа); Pexels — тоже (нужен ключ).
- Поиск Commons шёл через `generator=search` + `imageinfo` (лицензия, автор, миниатюра 1280 px) — один запрос на
  тему; миниатюры скачивались по одной с паузами (upload.wikimedia.org тоже отвечал 429). Всё сжато до 1200 px.

### Запросы и итог (Commons)

| Запрос | Что нашлось | Решение |
|---|---|---|
| shukto | 15 файлов; «Shukto (তেতো শুক্তো).jpg» (শক্তিশেল, CC BY-SA 4.0) | **взято** для № шукты, с пометкой ⚠ (в современном шукто бывает картофель); снимки с явным картофелем («Shukto, a Bengali dish», «Shukto - Behala Manton») — не взяты |
| mochar / ghonto / banana flower / payesh / kheer / chira (OR) | выдачу забили «kheer»; «Mochar ghonto-MB04.jpg» (Rajeeb Dutta, CC BY-SA 4.0); «Rice Kheer or Rice Pudding.JPG» (Mdsmds0, CC BY-SA 4.0) | **взяты**: моча-гханта (⚠ на фото картофель — помечено), параманна (⚠ миндаль не из рецепта); кхир с розовой водой, вермишелью, морковью, чесноком — отброшены |
| pitha / puli / naru / khaja / sandesh / chhena (OR) | «Dudh Puli Pitha in West Bengal 05» (Pinakpani), «Khaja from Puri, Odisha» (Rupasree), «Narkel Naru Pitha (1)» (Nurunnaby Chowdhury), «Lia khaja» (Manaswini sahu) — все CC BY-SA 4.0 | **взяты**: кшира-пули, кхаджа, кокосовые наду, лиа-кхаджа к укхде (подписана как родственная сладость, не укхда). «Narkeli puli» жареные — не взяты (наш нарикела-пули на пару) |
| bori / potol / bitter gourd / neem … (OR) | выдачу забил «neem»; «Neem Tree (Azadirachta indica).jpg» (Mokkie, CC BY-SA 3.0) | **взято** — листья нима к баклажанам с нимом (подписано как продукт, не блюдо) |
| chire doi / doi chira / dahi chura | «Doi chira Bangladesh.jpg» (CC BY 4.0) — похоже на сгенерированную картинку, кубики неясного состава; «Chura-Dahi Bhoj of Maithil Brahmin» — другой обычай; «Chura-Dahi.png» — не скачался (429) | не взято |
| potol bhaja | «Potol Bhaja DSCN2867(1).jpg» (Atudu, CC BY-SA 4.0) | **взято** |
| kasundi | 0 результатов | — |
| bel pana / bael sherbet | «Bel sarbat.jpg» (Subhransuphotography, CC BY-SA 4.0) — с плодом беля и перцем; «Bael Juice - Howrah» (Biswarup Ganguly, CC BY 3.0) | **взято** первое для паны |
| aamsotto / aam satta | «Aamsotto or Aam papad, Kolkata … DSC 0033.jpg» (Tapas Kumar Halder, CC BY-SA 4.0) | **взято** |
| bori bengali | «Biuli daler Bori … April 24, 2024.jpg» (Billjones94, CC0); «Bori making.jpg» — не скачался (429); «Hand-Cut Seasonal Vegetables … Shukto» — с бататом (американский) | **взято** первое для бади |
| labra | только испанские топонимы и люди | — |
| banana leaf rice ghee | южноиндийские и мясные блюда, PDF-книги | не взято |

Не дошли (лимит запросов): дадхи-чида в хорошем качестве, шак, лау, манакачу, мудга-супа, чхана, кокосовая вода,
гхол, шикхарини, гхи, гур, банановый лист с трапезой. Продолжить — тем же способом, по одному запросу в несколько
минут, или через Openverse, когда снимут ограничение.
