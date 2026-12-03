# Карточка персонажа — формат (`game/art/cast/<группа>.yaml`)

Один файл группы содержит список карточек. Из них скрипт `game/art/tools/make_prompts.py` собирает промпты для GPT
(`game/art/prompts/<группа>.md`, их можно копировать прямо в чат) и таблицу хода работ `game/art/TRACKER.md`, а заодно проверяет,
что персонажи не похожи друг на друга.

```yaml
- id: shachi                      # латиницей, без @ (как в lila-db, где он есть)
  lila_db: "@shachi"              # id в lila-db/export/persons.json (если есть)
  name: {ru: "Шачи-деви", en: "Shachi Devi"}
  group: family                   # lord | pancha-tattva | family | associate | celestial | npc
  render: 3d                      # 3d — портрет + лист персонажа (для модели); portrait — только портрет;
                                  # painting — картина-миниатюра (пролог, видения, Божества)
  priority: 1                     # 1 — нужен в ближайших сценах, 2 — в первой волне, 3 — позже
  first_lila: "P01 Женитьба Джаганнатхи Мишры на Шачи"
  social: married-woman           # god | goddess | sage | sannyasi | brahmachari | householder-brahmin |
                                  # married-woman | widow | girl | boy | infant | king | official | soldier | servant | low-caste |
                                  # vaidya | kayastha | ekadandi-sannyasi | vaishnava-ascetic | artisan | merchant
  variants:                       # возрасты/облики; у большинства один
    - key: mother                 # латиницей, войдёт в имя файла
      age: 30
      when: "мать младенца Нимая (P02–P03)"
      face: {shape: oval, skin: 3, build: slight, hair: "long black, centre parting with sindur, loose bun under the sari"}
                                  # shape: oval | round | long | square | heart | diamond | broad;
                                  # skin: 1 светлая пшеничная … 6 тёмно-коричневая (для божественных — golden | dark-blue | white | etc.)
      look_en: "gentle motherly Bengali woman, soft round cheeks, large anxious-loving eyes, small nose stud"
      dress_en: "white handloom cotton sari with a narrow red border, end drawn over the head"
      marks_en: "red sindur in the parting and a small red dot, conch-shell and red lac bangles, no tilak lines"
      props_en: "brass water pot (ghati) held at the hip"
      palette: ["#efe6d2 white cotton", "#a8322a red border"]
      expression_en: "tender, worried, smiling through tears"
      scene_en: ""                # только для painting: что на картине (сцена, фон, кто рядом)
      pose_en: ""                 # для листа персонажа по умолчанию A-поза; здесь — особенность (горбится, опирается на посох)
  avoid_en: "no blouse with sleeves, no modern jewellery, no vertical tilak"
  sources: ["ЧБ Ади 2", "ev-jagannatha-shachi-wedding"]
  notes_ru: "Коротко: почему так выглядит, где источник даёт черты, что спорно."
```

## Правила
- Описание внешности — по житиям, где они что-то говорят (цвет кожи, рост, черты, одежда, знаки), иначе — условно, но
  **каждое лицо отличается**: форма лица, оттенок кожи, сложение, волосы, возраст, цвет каймы и ткани.
- Кто есть кто по укладу: санньяси (охра, бритая голова, данда, каманадалу), брахмачари (белое или светло-охристое, шикха),
  домохозяин-брахман (белое дхоти, чадар, шнур, шикха, тилак), замужняя женщина (сари с цветной каймой, синдур, браслеты из
  раковины), вдова (белое без каймы), девочка, слуга, царь, мусульманский чиновник.
- Женские сари разнообразить: белое с красной каймой, небелёный хлопок с синей или зелёной каймой, шафрановое, тёмно-красное,
  клетчатое домотканое (гамча-узор), с узкой и широкой каймой, тусор-шёлк у знатных. Без кофт с рукавами.
- Богословие: облик Господа и спутников — без мирского и майявадского прочтения (см. `STYLE-GPT.md`).
- Описания для GPT — по-английски (`*_en`), пояснения — по-русски (`notes_ru`).
