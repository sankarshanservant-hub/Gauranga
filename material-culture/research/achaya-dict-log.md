# Журнал: Ачая, «A Historical Dictionary of Indian Food» (код achaya-dict)

- 2026-12-05. Источник: K. T. Achaya, OUP 1998 — под охраной; PDF/текст в scratchpad (в репозиторий не копируется).
  Исходный `dictionary.txt` (pdftotext -layout) склеивал две колонки; пересобран `pdftotext` без -layout в
  постраничный файл; страница издания = страница PDF − 17 (проверено по 287 колонтитулам, одно расхождение OCR).
- Метод — точечный: указатель словаря (начало файла, «статья, страница») → статьи по списку продуктов из карточек
  kitchen/food/flora/epoch/pires; плюс grep `Chaitanya|chhana|sandesh|Jagannath|Orissa`. Словарь целиком не читался.
- Найдено главное: статьи Bengali food (p. 19–22), Bengali sweets (p. 22–23), chhana (p. 40–41), khoa (p. 130),
  новосветские культуры (chilli, potato, tomato, tobacco, pineapple, papaya, guava, cashew, maize, sitaphal,
  groundnut, tea). Выписки — `achaya-dict-facts.md`.
- Обновлено 39 карточек (patch_sources.py; ссылка «Achaya, A Historical Dictionary of Indian Food (1998), p. N,
  s.v. …»; у 22 — дополнение evidence_note ru/en): mc-new-world-plants-absent, mc-chhana, mc-sandesh, mc-spices,
  mc-pan, mc-sugar, mc-sugarcane-gur, mc-palms-tal-khejur, mc-patol, mc-mankachu, mc-mocha-ghanta, mc-shukta,
  mc-nimba-begun, mc-dugdha-lau, mc-mudga-supa, mc-mudga-ankura, mc-bara, mc-payasa, mc-khai-chida,
  mc-rice-varieties, mc-ruti-wheat, mc-dairy, mc-ghee-oil-salt, mc-mustard-sesame, mc-ladu, mc-coconut-water,
  mc-tamarind, mc-mango-tree, mc-jackfruit, mc-khullana-kitchen, mc-hunters-supper, mc-chula, mc-banana-leaf-plate,
  mc-meal-serving, mc-metal-ware, mc-mahaprasad, mc-vegetable-dishes, mc-shak, mc-food-calendar.
  todo обновлены: mc-new-world-plants-absent, mc-sandesh, mc-vegetable-dishes, mc-shak. Новых карточек нет
  (items/achaya.yaml не создавался — всё легло в существующие).
- Тупики/не найдено: отдельных статей pitha, vadi/bari, khaja, kasundi, dhenki в словаре нет (khaja/vadi — только
  в статье о Гуджарате); статья kheer по OCR не найдена (есть payasa = kheer); бархатцы (marigold) у Ачаи не
  проверены; турмерик/баклажан — статьи с испорченным OCR, взяты лишь бенгальские упоминания.
- ⚠ Ошибки Ачаи (не переносить): пир «в доме адвайты Сарвабхаумы» — смешение пиров ЧЧ Мадхья 3 и 15; годы
  Махапрабху «1480–1533» (p. 15); противоречивая дата португальского влияния на чхану (ок. 1650 / XIX в.).
