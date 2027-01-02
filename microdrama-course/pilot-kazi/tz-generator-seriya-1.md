# Серия 1 «Мриданга»: задание для видеогенератора

3D-сцена — черновик: камера, свет, движение и секунды уже решены. Генератор делает только картинку.
Времена взяты из `3d/src/shots.js`. Платное без вашего согласия не запускаю.

## Порядок

1. **Вид.** Выбрать один из трёх стилей ниже. Проверить на одном Кази.
2. **Паспорта.** Сделать и утвердить лист Кази, мальчика, матери, мриданги, комнаты и улицы: `prompty-kartinok.md`.
3. **Кадры.** Перерисовать первый и последний кадр плана из 3D в выбранном стиле (промпт ниже). Сам 3D-ролик в генератор не даём: он оживит кукол как есть.
4. **Проба.** Только планы **12, 24 и 34**, по четыре дубля в черновом качестве. Это предмет, рука и лицо: если они годятся, годится всё.
5. **Вся серия.** Черновое качество, потом чистовое только для выбранных дублей.
6. **Монтаж.** Обрезать по секундам, положить наш звук и субтитры.

## Стиль (один на все планы)

**А. Глиняные куклы (советую)**
```
Handmade painted clay puppet film, matte clay skin with faint fingerprints, hand-woven cotton, warm oil-lamp palette of terracotta, ochre and cream, deep shadows.
```
**Б. Бенгальский свиток**
```
Hand-painted animation inspired by traditional Bengali patachitra scrolls: bold dark outlines, flat natural pigments of red ochre, indigo and lamp black on handmade paper, large almond eyes, gentle limited movement.
```
**В. Как живое**
```
Cinematic live-action look, natural skin, real oil-lamp and torch light, shallow depth of field, restrained acting, 35mm film texture.
```

Глина и свиток честно выглядят как рисунок. «Как живое» труднее всего: лица плывут, а община доверяет ему меньше.

## Промпт для кадров (шаг 3)

Приложить: кадр из 3D и паспорта тех, кто в кадре.

```
Use the first image only as a layout guide: keep exactly the same camera angle, framing, poses, hand positions, light direction and number of people. Redraw everything in the style and with the faces, clothes and objects of the reference images. Natural human proportions and hands with five fingers. Keep the lower third calm. Vertical 9:16. [СТИЛЬ]
```

## Общий хвост для каждого видео

```
[СТИЛЬ] Vertical 9:16, 24 fps. Early 16th century Bengal. Finish the action within the stated time, then hold still. No text, no subtitles, no logos, no music, no extra people, no extra fingers, no cuts, no Mughal domes, no sherwani, no glass, no chairs, no tabla, no harmonium, nobody looks into the camera.
```

## Настройки

- Сервис: Google Flow, подробности в конце файла.
- Первый кадр — `plan-NN-a-nachalo`, последний — `plan-NN-b-konec` (где стоит «последний кадр: да»).
- Клип берём чуть длиннее плана и обрезаем: генераторы не делают короче трёх-четырёх секунд.
- Звук генератора выключить. Ритм, пение и голоса — наши, живые.
- В планах с ритмом (1, 2, 6, 24, 26, 27) удары генератор не попадёт точно. Склейку ставим по удару, скорость чуть подгоняем.
- Речь (9, 18, 20): сначала голос актёра, потом липсинк.

## Планы

### 1. Ладонь бьёт в мридангу, справа наползает оранжевый свет

0:00,0 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: пять пальцев; мриданга, не табла

```
Extreme close-up in a modest clay-walled room lit by one small oil lamp: a man's open palm strikes the skin head of a traditional Bengali khol drum: fired clay barrel body, leather straps, cream skin head with a round black spot, four even beats. From the right, flickering orange torch light slowly creeps over the hand. The action takes about 2.5 seconds.
```

### 2. Детская ладонь отстукивает ритм по колену

0:02,5 · в серии 1,5 с · просить 3 с · последний кадр: нет · следить: ладонь ребёнка, не взрослого

```
Close-up: the open palm of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl taps the same steady beat on his own knee, over the cotton dhoti. Warm lamp light.
```

### 3. Мальчик поёт, мать уже смотрит на дверь

0:04,0 · в серии 2 с · просить 3 с · последний кадр: да · следить: никто не смотрит в камеру

```
Two people in depth, a modest clay-walled room lit by one small oil lamp. In front a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl sings with closed eyes, happy. Behind his shoulder a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles has stopped singing and stares past the camera toward the door, fear growing in her eyes. Neither looks into the lens. The action takes about 2 seconds.
```

### 4. Ладонь музыканта замерла

0:06,0 · в серии 1,5 с · просить 3 с · последний кадр: нет · следить: ладонь не должна ударить

```
Extreme close-up: a man's open palm freezes just above the skin head of a traditional Bengali khol drum: fired clay barrel body, leather straps, cream skin head with a round black spot, trembling slightly, and does not strike. Orange torch light from the right.
```

### 5. Старик-певец замолкает на полуслове

0:07,5 · в серии 2 с · просить 3 с · последний кадр: да · следить: тилак на лбу сверить с образцом

```
Close-up in a modest clay-walled room lit by one small oil lamp: an old Bengali singer with a shaven head and white beard, cotton shawl, singing; his eyes turn to the door, his voice dies, his mouth slowly closes. Orange light flickers on his cheek. The action takes about 2 seconds.
```

### 6. Ладонь мальчика стучит одна

0:09,5 · в серии 2 с · просить 3 с · последний кадр: нет · следить: тот же кадр, что план 2

```
Close-up: the palm of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl keeps tapping the beat on his knee, alone. Everything else is still. Orange torch light flickers.
```

### 7. Ладонь матери накрывает его руку

0:11,5 · в серии 1,5 с · просить 3 с · последний кадр: да · следить: ровно две руки

```
Close-up: the hand of a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles comes in from the left and gently covers the small hand of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl on his knee. The tapping stops. Both hands stay still. The action takes about 1.5 seconds.
```

### 8. Кази в дверях, факелы за спиной

0:13,0 · в серии 3 с · просить 3 с · последний кадр: нет · следить: не могольский дворец: простая глиняная дверь

```
Low angle from the floor: in a low wooden doorway stands a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash, full height, his face in shadow. Behind him in the night, two guards with burning torches. Nobody moves, only the flames.
```

### 9. Кази: «На чью силу вы надеетесь?»

0:16,0 · в серии 2,5 с · просить 3 с · последний кадр: нет · следить: губы: потом липсинк под голос актёра

```
Close-up: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash, calm and certain, looks down at seated people below the frame and says one short quiet question. Minimal face movement. Night doorway behind him.
```

### 10. Склонённые головы сверху

0:18,5 · в серии 2 с · просить 3 с · последний кадр: нет · следить: число людей не меняется

```
High angle looking down into a modest clay-walled room lit by one small oil lamp: seven seated villagers in cotton dhotis and shawls with bowed heads, a drum on one man's lap, an oil lamp on the floor. Nobody looks up. Only the lamp flame moves.
```

### 11. Кази забирает мридангу

0:20,5 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: ровно четыре руки; самый трудный план по рукам

```
Close-up: two hands in slate-blue sleeves take a traditional Bengali khol drum: fired clay barrel body, leather straps, cream skin head with a round black spot from the lap of a seated musician. The musician's fingers hold on for a moment, then let go. The drum rises slowly. The action takes about 2.5 seconds.
```

### 12. Кази разглядывает мридангу у огня

0:23,0 · в серии 3 с · просить 3 с · последний кадр: да · следить: мриданга цела и не меняет форму; взгляд мягкий

```
Medium shot in a doorway: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash holds a traditional Bengali khol drum: fired clay barrel body, leather straps, cream skin head with a round black spot in both hands and slowly turns it toward the firelight, studying the fine work with unexpected tenderness. Torch light slides over the clay. The action takes about 3 seconds.
```

### 13. Мриданга поднята над головой

0:26,0 · в серии 1,5 с · просить 3 с · последний кадр: да · следить: силуэт; не бросает

```
Low angle, silhouette: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash raises a traditional Bengali khol drum: fired clay barrel body, leather straps, cream skin head with a round black spot above his head in both hands, black against torch light in the doorway. One slow powerful lift, then stillness. The action takes about 1.5 seconds.
```

### 14. Мальчик вздрагивает

0:27,5 · в серии 1 с · просить 3 с · последний кадр: да · следить: без крика и слёз

```
Close-up: a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl flinches and shuts his eyes at a sudden crash off-screen, then opens them wide. Firelight on his face. The action takes about 1 seconds.
```

### 15. Черепки у порога

0:28,5 · в серии 2 с · просить 3 с · последний кадр: да · следить: в кадре нет ног рядом с черепками

```
Floor-level shot of a raised wooden threshold: terracotta shards and torn leather straps of a broken clay drum rock and settle on the packed earth floor. One curved shard rolls toward the camera. Torch light from behind. The action takes about 2 seconds.
```

### 16. Пауза: вся комната неподвижна

0:30,5 · в серии 3 с · **одна картинка, видео не нужно** · следить: можно взять одну картинку без видео

```
Wide shot from the back of a modest clay-walled room lit by one small oil lamp: villagers sit with bowed heads, a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash stands in the far doorway between two torches, terracotta shards at the threshold. Absolute stillness, only flames move slightly.
```

### 17. Черепок докатывается до колена мальчика

0:33,5 · в серии 2 с · просить 3 с · последний кадр: да · следить: к колену, не к стопам

```
Close-up near the floor: a single curved terracotta shard rolls in and comes to rest beside the knee of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl, who sits cross-legged. His hand does not move. The action takes about 2 seconds.
```

### 18. Кази: «Сегодня прощаю. Услышу ещё раз —»

0:35,5 · в серии 3,5 с · просить 4 с · последний кадр: нет · следить: липсинк под голос актёра

```
Medium low-angle shot: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash speaks evenly, almost bored, looking down at seated people below the frame. Night doorway behind him. Minimal gestures.
```

### 19. Мать прижимает мальчика

0:39,0 · в серии 1,5 с · просить 3 с · последний кадр: да · следить: губы закрыты: говорит Кази за кадром

```
Close two-shot in a modest clay-walled room lit by one small oil lamp: a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles draws a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl close to her with one arm. They listen, eyes lowered and wide. Torch light on their faces. They do not speak. The action takes about 1.5 seconds.
```

### 20. Кази через плечо: «И дом, и касту»

0:40,5 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: липсинк; поворот головы естественный

```
Close-up: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash, already turned away, throws a few words over his shoulder, then turns his head away toward the night. The action takes about 2.5 seconds.
```

### 21. Факелы удаляются, дверь пуста

0:43,0 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: уходят от нас

```
View from inside a dark clay room through an open doorway: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash and two guards with torches walk away into the night. The light shrinks and leaves the floor and walls in darkness. The action takes about 2.5 seconds.
```

### 22. Темнота, люди смотрят друг на друга

0:45,5 · в серии 2,5 с · просить 3 с · последний кадр: нет · следить: число людей не меняется

```
A modest clay-walled room lit by one small oil lamp, very dark: seated villagers slowly raise their eyes and look at one another, not at the door. Nobody speaks.
```

### 23. Рука находит черепок

0:48,0 · в серии 2 с · просить 3 с · последний кадр: да · следить: черепок глиняный, как в плане 17

```
Close-up in near darkness: the small hand of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl reaches down to the earth floor beside his knee, finds a curved terracotta shard and closes around it. The action takes about 2 seconds.
```

### 24. Черепок стучит по лампе

0:50,0 · в серии 3 с · просить 3 с · последний кадр: нет · следить: рука не касается огня

```
Extreme close-up: the small hand of a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl taps the rim of a small clay oil lamp with a terracotta shard, a soft steady beat. The flame trembles with every tap.
```

### 25. Мальчик слушает

0:53,0 · в серии 2 с · просить 3 с · последний кадр: да · следить: не сладко: улыбка едва заметна

```
Close-up lit from below by a small oil lamp: a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl looks down at his hands and listens to the sound he makes, wonder slowly appearing. Almost a smile. The action takes about 2 seconds.
```

### 26. Мать: «Тише»

0:55,0 · в серии 2 с · просить 3 с · последний кадр: да · следить: лицо матери вне кадра

```
Medium close-up: a 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl taps a terracotta shard on a clay oil lamp. The hand of a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles with white and red bangles reaches in from the left to stop him. The action takes about 2 seconds.
```

### 27. Рука матери не отнимает

0:57,0 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: руку ребёнка не трогает

```
Medium close-up: the hand of a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles hovers above the boy's hand, hesitates, then lowers and rests on the floor beside his. A 7-year-old Bengali boy with a round face, large bright eyes and short black hair, cream cotton dhoti and small ochre shawl keeps tapping the clay lamp with the shard. The action takes about 2.5 seconds.
```

### 28. Мать слушает

0:59,5 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: без улыбки

```
Close-up in the dark, one small lamp below: a 28-year-old Bengali mother with worried loving eyes and a small red forehead dot, plain terracotta-red cotton sari covering head and shoulders, white and red bangles listens without smiling, something changing in her eyes. She slowly lifts her gaze a little. The action takes about 2.5 seconds.
```

### 29. Кази идёт по улице

1:02,0 · в серии 2,5 с · просить 3 с · последний кадр: да · следить: нет куполов и минаретов

```
A narrow Bengal village lane at night, mud houses with thatched roofs, mist, moonlight: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash walks slowly toward the camera, a guard in a brown cotton robe and turban holding a burning torch a few steps behind him. The action takes about 2.5 seconds.
```

### 30. Шаги останавливаются

1:04,5 · в серии 2 с · просить 3 с · последний кадр: да · следить: останавливается на второй трети

```
Close-up of a man's feet in simple leather shoes under the hem of a slate-blue robe, walking on packed earth at night. They slow down and stop. The action takes about 2 seconds.
```

### 31. Кази оборачивается

1:06,5 · в серии 2 с · просить 3 с · последний кадр: да · следить: не смотрит в камеру

```
Close-up, a narrow Bengal village lane at night, mud houses with thatched roofs, mist, moonlight: a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash turns his head and looks back over his shoulder, alert. A torch glows out of focus behind him. The action takes about 2 seconds.
```

### 32. Пустая улица его глазами

1:08,5 · в серии 2,5 с · просить 3 с · последний кадр: нет · следить: людей нет

```
Point of view, a narrow Bengal village lane at night, mud houses with thatched roofs, mist, moonlight. Empty, no people, all windows dark. Only mist drifts. Very slow push in.
```

### 33. Стражник ничего не слышит

1:11,0 · в серии 1,5 с · просить 3 с · последний кадр: нет · следить: не комик

```
Medium close-up, a narrow Bengal village lane at night, mud houses with thatched roofs, mist, moonlight: a guard in a brown cotton robe and turban holding a burning torch, bored, blinks slowly and shifts his gaze. He hears nothing unusual.
```

### 34. Не отрываясь: ладонь на груди

1:12,5 · в серии 10 с · просить 10 с · последний кадр: да · следить: одним куском, без склейки; главный план серии

```
One continuous 10-second shot, a narrow Bengal village lane at night, mud houses with thatched roofs, mist, moonlight: close-up of a lean 50-year-old Bengali magistrate with a short greying dark beard and tired heavy-lidded eyes, cream cotton turban, plain slate-blue cotton robe, dark red sash. He listens, looks aside, realises the sound is not coming from the street. His eyes lower. The camera slowly pulls back to waist height while he raises his right hand and lays the palm flat on his chest. Hidden fear, dignity, silence. The action takes about 10 seconds.
```

### 35. Чёрное · 1:22,5 · 2 с

Не генерируем: чёрный кадр в монтаже.

## Делаем в Google AI Pro

Проверено по справке Google 1 января 2027; лимиты меняются, точное число видно в настройках Flow перед запуском.

**Где что**
- Паспорта и кадры: **Nano Banana 3** во Flow или Gemini. Принимает до 14 образцов: даём кадр из 3D и паспорта.
- Видео: **Google Flow в браузере**, модель **Omni Flash 1.2**, режим Frames to Video, вертикальный формат. Клипы 3–15 секунд.
- Запасной вариант: **Veo 3.1 Lite**. У него прямо указаны первый и последний кадр, но только 4, 6 или 8 секунд, поэтому план 34 целиком не войдёт.
- Про Omni справка не говорит, что он принимает и последний кадр. Это первое, что надо проверить.

**Кредиты.** В Pro 1000 в месяц и ещё 50 в день; неистраченное не переносится.

| Шаг | Секунды | Кредиты |
|---|---|---|
| Проба: планы 12, 24, 34 по четыре дубля, 360p | 64 | 64 |
| Вся серия по три дубля, 360p | 321 | 321 |
| Чистовое 720p, по одному дублю | 107 | 321 |
| Повышение до 1080p, клипы до 10 с | — | 0 |
| **Всего** | | **около 706** |

Omni стоит 1 кредит за секунду в 360p и 3 кредита в 720p. Серия укладывается в месячную подписку, запас около 300 кредитов.
Чего справка не говорит: сколько картинок в день даёт Pro, есть ли на видео видимый знак, можно ли выключить звук. Звук просто уберём при монтаже.
Возможен отказ на кадрах с ребёнком; тогда планы с мальчиком оставляем на руках и предметах или берём другой сервис.

Источники: [кредиты Flow](https://support.google.com/flow/answer/16526234?hl=en), [модели Flow](https://support.google.com/flow/answer/16352836?hl=en).

## Проверка каждого дубля

- [ ] Пять пальцев, лишних рук нет.
- [ ] Кази тот же, что в паспорте; он не карикатура.
- [ ] Мриданга глиняная, одна сторона меньше другой.
- [ ] Никто не смотрит в камеру.
- [ ] Нет куполов, шервани, стекла, стульев, надписей.
- [ ] Движение закончилось в пределах плана.

Готовую серию помечаем: «Изображение создано с помощью ИИ. Голоса и пение — люди».
