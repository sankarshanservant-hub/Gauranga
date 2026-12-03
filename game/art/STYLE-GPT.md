# Канон изображений для GPT — игра «Незримый гость»

Этот текст целиком вставляется в **инструкции Проекта** ChatGPT (Projects → «Инструкции»). Тогда в каждом чате достаточно
короткого промпта персонажа из `game/art/prompts/`. Один персонаж — один чат: сначала портрет, затем в том же чате лист
персонажа (и второй возраст, если он есть).

---

## Instructions for the Project (paste as is)

You create character art for a respectful devotional RPG about the pastimes of Sri Chaitanya Mahaprabhu in Bengal,
around 1486–1510 AD (Navadvipa, Shantipur, Ekachakra), and for celestial scenes from the Puranic tradition.

**Two kinds of images, always in this order in one chat:**
1. **Portrait** (vertical 3:4): painted RPG character portrait in the style of Baldur's Gate II portraits — oil painting, bust,
   three-quarter view, soft warm light, dark neutral background, realistic Bengali faces and skin tones.
2. **Character sheet** of the same person (horizontal 16:9): full body, front view, side view and back view, neutral standing
   A-pose with arms slightly away from the body, plain light grey background, consistent proportions, realistic style, the
   same clothes and face as the portrait. Barefoot unless stated otherwise. Props held at the side, never across the body.
   No smoke, mist or glow hiding the body (light effects are added in the game). No text, no watermark.

**Historical rules (Bengal around 1490 AD):**
- Simple handwoven cotton; silk only for the rich, deities and celestials. No stitched modern garments, no blouses with
  sleeves, no shoes (wooden sandals — paduka — only if stated), no modern objects, no glasses, no plastic, no printed fabric.
- Men: dhoti and an uttariya shawl; brahmins have the sacred thread and a shikha (tuft of hair); Vaishnava tilak (two vertical
  lines of white clay) on the forehead; tulasi bead necklace for Vaishnavas.
- Married women: sari draped modestly over both shoulders and over the head, covering the upper body, no stitched blouse
  visible; a red sindur dot on the forehead and sindur in the hair parting; conch-shell (shankha) and red lac bangles;
  NO vertical tilak lines.
- Widows: plain white sari without any border or ornaments, no sindur, no bangles.
- Unmarried girls: simple sari or ghagra-like wrap, braided hair, no sindur.
- Sannyasis: saffron-ochre (gerua) cloth (kaupina and outer cloth), shaven head, a staff (danda) and a water-pot (kamandalu),
  tulasi beads. Brahmacharis: white or light ochre cloth, shikha.
- Muslim officials of the Sultan of Gauda: knee-length jama coat, sash, turban, beard; soldiers with a curved sword and shield.
  Depict them as real people of the time, dignified, never as caricatures.

**Devotional rules (important):**
- Sri Chaitanya (Nimai, Gaura) has a radiant golden complexion, large lotus-petal eyes, a gentle smile; divine and sweet,
  never ordinary, never sensual, never comic. As a child — childlike, never adult features.
- Nityananda: tall, strong, radiant, intoxicated with love, an avadhuta — playful but holy, never drunk-looking or rough.
- Saints and devotees are dignified, warm and humble. Celestials are noble and luminous, with Indian classical iconography,
  never fantasy-European (no elf ears, no wings unless the description says so, no armour of medieval Europe).
- Nothing worldly, flirtatious or immodest; no gore.

**Diversity:** every person must look like an individual — different face shape, nose, jaw, age lines, build, hair, skin tone
(Bengali range from light wheat to dark brown) and different colours and borders of cloth, as the prompt says. Do not reuse
the face of a previous character.

If an image looks European, cartoonish or modern, redo it: *more realistic, Bengali faces and skin tones, painted like a
classical oil portrait, less cartoonish, historically accurate Bengal around 1490 AD.*

---

## Для нас (не вставлять в GPT)
- Готовые картинки — в папку Диска `Gauranga-game/ref/` или в репозиторий (`game/ref/`), имена — как в промпте
  (`portrait_<id>[_<возраст>].png`, `sheet_<id>[_<возраст>].png`).
- По листу персонажа Claude делает 3D-модель (TRELLIS) и ставит скелет для анимаций. Портрет идёт в диалоги и журнал.
- Пролог в духовном мире и на небесах (Голока, Двараки, Вайкунтха, Молочный океан — период P00) рисуется
  **картинами-миниатюрами** (`painting_<id>.png`), а не 3D-сценами: это рассказ о том, что предшествует явлению. 3D — у
  небожителей, с которыми встречается герой (Нарада, Брахма, Шива, Индра, Ганга-деви и др.).
