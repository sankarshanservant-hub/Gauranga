# Журнал исполнителя highlights — сводные карточки «Знаете ли вы?»

Файл карточек: `items/highlights.yaml` (`kind: highlight`). Материал — только существующие карточки `items/*.yaml`
и выписки `research/*.md` (книги заново не читались). Связанные id в `see` проверяются скриптом (все существуют).
`era_evidence` — по самой слабой опоре среди утверждений карточки (epoch > hagiography > later-reconstruction).

## Порция 1 (2026-12-05)
- mc-hl-cowrie-chicken — каури, курица за 448 (Пиреш, pires-facts № 31–34), цены житий.
- mc-hl-sixty-dandas — 60 данд, водяные часы.
- mc-hl-no-tea-no-tobacco — американские растения, бетель вместо чая (Ма Хуань).
- mc-hl-gauda-palm-huts — Гауда: хижины из пальмовых листьев и кирпичный дом царя (pires-facts № 14–16).
- mc-hl-who-kills-the-king — абиссинский период, обычай престолонаследия (pires-facts № 7, 38).
- mc-hl-rose-water-embassy — посольство 1415 г.
- mc-hl-long-hair — длинные волосы, бритьё в Катве.
- mc-hl-bitter-name — имя «Нимай», тигриный коготь.

Тупик: жираф в посольстве 1415 г. — в карточках и выписках нет (grep «жираф/giraffe» пуст), тема не взята.

## Порция 2 (2026-12-05)
- mc-hl-prasad-market, mc-hl-king-sweeper, mc-hl-fourteen-mridangas, mc-hl-tiger-door, mc-hl-measured-by-a-shout,
  mc-hl-new-pot-every-time, mc-hl-banana-trunk-crossing, mc-hl-verse-in-the-thatch.
- Легенда «Канчи-кавери» взята только как в mc-king-sweeper (отказ, «подметальщик»); подробностей о сватовстве в
  карточках нет — не добавлялись.

## Порция 3 (2026-12-05)
- mc-hl-snake-proof-mat, mc-hl-winter-without-wool, mc-hl-unstitched-clothes, mc-hl-running-water-muslin,
  mc-hl-chhana-at-shantipur, mc-hl-panihati-chida, mc-hl-three-of-eight, mc-hl-junk-to-malacca.
- Расхождение в исходных карточках: цена бхотского пледа — «три золотых» (mc-bhota-kambala, заголовок) и «три
  серебряные монеты» (mc-prices); в оригинале ЧЧ Мадхья 20.92 — «три *мудра̄*», металл не назван (mc-silver-taka).
  В highlight — нейтрально «три монеты». Предложение: выровнять заголовок mc-bhota-kambala.

## Порция 4 (2026-12-05)
- mc-hl-lord-takes-ill, mc-hl-decree-on-the-gate, mc-hl-nine-storey-palace, mc-hl-burned-straw-village,
  mc-hl-sugar-in-leather, mc-hl-born-in-eclipse, mc-hl-baby-chooses-book, mc-hl-dawn-music-and-the-poor.
- Отброшено: факт № 116 research/primary-facts.md (хижины, переезд, пожар) — он из «Рияз ас-салатин» (1788, быт
  XVIII в.), для эпохи не годится; в mc-hl-burned-straw-village заменён житийным материалом (хижина Шридхара).

## Порция 5 (2026-12-05)
- mc-hl-yak-tail-for-four-panas, mc-hl-fifty-dishes, mc-hl-rice-not-bread, mc-hl-no-soap, mc-hl-lord-in-hiding,
  mc-hl-three-fruits, mc-hl-dying-by-the-ganga, mc-hl-victory-scroll.
- Уточнено по исходным карточкам: змея в пещере Харидаса — ЧБ Ади 16.183–185 (не ЧЧ). Неподтверждённая фраза о
  Шачи, кормящей всех у дверей, в черновике mc-hl-dawn-music-and-the-poor удалена до коммита.

## Порция 6 (2026-12-05)
- mc-hl-wedding-fireworks, mc-hl-deity-who-stole-khir, mc-hl-tiger-sings-krishna, mc-hl-lord-as-lakshmi.
- В mc-hl-lord-as-lakshmi факелы и циновки зрителей (из текста mc-house-drama) не взяты: в житии — только шатёр
  (ЧБ Мадхья 18.7–16), остальное не подтверждено.

## Итог
45 сводных карточек (вместе с образцом mc-hl-pungency-without-chili — 46). Все id в `see` существуют (3–10 на
карточку). check.py — 0 ошибок, 0 предупреждений.

Предложения к существующим карточкам:
- mc-bhota-kambala: заголовок «за три золотых» — в оригинале «три *мудра̄*», металл не назван (ср. mc-prices,
  mc-silver-taka).
- mc-house-drama: факелы и циновки зрителей — пометить как реконструкцию (в ЧБ Мадхья 18 — шатёр).
- mc-wedding-procession: «огненные потехи» ок. 1508 г. — нужна проверка истории пороховых фейерверков в Бенгалии.
- research/primary-facts.md № 113–118 («Рияз ас-салатин», 1788) — в карточках эпохи не использовать без ⚠.
