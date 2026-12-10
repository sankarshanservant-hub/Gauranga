#!/usr/bin/env python3
"""«Кухня Махапрабху» — сборка кулинарной книги из recipes.yaml.

Читает material-culture/recipes/recipes.yaml, карточки material-culture/items/*.yaml и манифест фотографий
book/img/photos.yaml; пишет book/kuhnya-mahaprabhu.ru.html и book/mahaprabhus-kitchen.html (EN), затем печатает PDF через Playwright
(node, book/render.js) в два прохода: первый — чтобы узнать страницы рецептов (по именованным якорям PDF),
второй — с номерами страниц в оглавлении и указателе.

    python3 material-culture/recipes/book/build_book.py            # HTML + PDF, оба языка
    python3 material-culture/recipes/book/build_book.py --no-pdf   # только HTML
    python3 material-culture/recipes/book/build_book.py --lang ru
"""
import argparse, glob, html, os, re, shutil, subprocess, sys, tempfile

import yaml

BOOK = os.path.dirname(os.path.abspath(__file__))
RECIPES = os.path.dirname(BOOK)
MC = os.path.dirname(RECIPES)
REPO = os.path.dirname(MC)

# Имена файлов: английское издание — английским названием, не транслитом
BOOK_NAME = {"ru": "kuhnya-mahaprabhu.ru", "en": "mahaprabhus-kitchen"}

# ───────────────────────── главы ─────────────────────────

CHAPTERS = [
    dict(key="rice", ru="Рис и простая еда", en="Rice and simple fare",
         intro_ru="Рис — середина листа: его ставят горой, а всё остальное — вокруг. Здесь же простая еда, которую "
                  "Господь Сам просил: рис с простоквашей, имбирь с лимоном, пророщенный мунг.",
         intro_en="Rice is the centre of the leaf: it is heaped in a mound and everything else is set around it. "
                  "Here too is the simple fare the Lord Himself asked for: rice with curd, ginger with lemon, "
                  "sprouted mung.",
         ids=["rc-shali-anna", "rc-dadhi-bhat", "rc-ada-lembu", "rc-mudga-ankura"]),
    dict(key="bitter", ru="Горькое и зелень", en="The bitter and the green",
         intro_ru="Бенгальская трапеза начинается с горького: шукта, баклажаны с листьями нима, тушёная зелень-шак. "
                  "Дамаянти посылала Господу в Пури даже сушёные горькие листья.",
         intro_en="A Bengali meal opens with the bitter: shukta, aubergine with neem leaves, stewed shak. "
                  "Damayanti sent the Lord in Puri even dried bitter leaves.",
         ids=["rc-shukta", "rc-nimba-begun", "rc-shak", "rc-shukta-churna"]),
    dict(key="veg", ru="Овощи: бхаджа, гханта, джхол, лапхра", en="Vegetables: bhaja, ghanta, jhol, laphra",
         intro_ru="Жареные патолы, моча-гханта, лау в молоке, таро с горчицей — овощные блюда, которые чашечками "
                  "ставили вокруг риса; и лапхра — простые смешанные овощи, которые Господь выбирал Себе.",
         intro_en="Fried patol, mocha-ghanta, lau in milk, taro with mustard — the vegetable dishes set in cups "
                  "around the rice; and laphra, the plain mixed vegetables the Lord chose for Himself.",
         ids=["rc-patol-bhaja", "rc-mocha-ghanta", "rc-dugdha-lau", "rc-kushmanda-bari", "rc-mankachu",
              "rc-marichera-jhal", "rc-laphra"]),
    dict(key="dal", ru="Дал, бади и бады", en="Dal, bari and badas",
         intro_ru="Бобовые — мунг и урад: дал из жареного мунга, сушёные на солнце бади, пышные бады и бады, "
                  "вымоченные в кислой рисовой воде.",
         intro_en="Pulses — mung and urad: a dal of roasted mung, sun-dried bari, puffy badas, and badas soaked "
                  "in sour rice water.",
         ids=["rc-mudga-supa", "rc-bari", "rc-phula-bara", "rc-kanji-bara"]),
    dict(key="sour", ru="Кислое, соусы и запасы", en="Sour dishes, relishes and stores",
         intro_ru="Кисло-сладкое из зелёного манго завершает овощную часть трапезы; горчичный соус и манговая "
                  "пастила — из мешков, которые Дамаянти собирала Господу на целый год.",
         intro_en="Sweet-and-sour green mango closes the vegetable part of the meal; the mustard relish and mango "
                  "leather come from the sacks Damayanti packed for the Lord for a whole year.",
         ids=["rc-madhuramla", "rc-amra-kasundi", "rc-ama-satta"]),
    dict(key="milk", ru="Молочное", en="Milk dishes",
         intro_ru="Молоко — главная роскошь вайшнавского стола: сладкий рис, кхир Гопинатхи, уваренное молоко, "
                  "чида с простоквашей и с молоком, как на празднике в Панихати, творог-чхана.",
         intro_en="Milk is the great luxury of the Vaishnava table: sweet rice, Gopinatha’s kshira, reduced milk, "
                  "chida with curd and with milk as at the Panihati festival, fresh chhana.",
         ids=["rc-paramanna", "rc-gopinatha-kshira", "rc-ghana-dugdha", "rc-dadhi-chida", "rc-dugdha-chida",
              "rc-chhana-sharkara"]),
    dict(key="sweets", ru="Пули, наду и сладости", en="Puli, nadu and sweets",
         intro_ru="Рисовые пирожки, сваренные в молоке и на пару; сухие сладости Дамаянти — наду с камфорой, "
                  "перцем и гвоздикой, имбирные горошины, кокосовые сладости; пуринская кхаджа.",
         intro_en="Rice dumplings simmered in milk and steamed; Damayanti’s dry sweets — nadu with camphor, "
                  "pepper and clove, ginger pellets, coconut sweets; the khaja of Puri.",
         ids=["rc-kshira-puli", "rc-narikela-puli", "rc-shali-ladu", "rc-chida-ladu", "rc-ukhda",
              "rc-dhaniya-mauri-nadu", "rc-shunthi-nadu", "rc-narikela-khanda", "rc-khaja"]),
    dict(key="drinks", ru="Напитки", en="Drinks",
         intro_ru="Пахта с тмином, взбитая простокваша-шикхарини, пана из беля, кокосовая вода — то, что подавали "
                  "к трапезе и после неё.",
         intro_en="Buttermilk with cumin, whipped shikharini, bel pana, coconut water — what was served with the "
                  "meal and after it.",
         ids=["rc-ghol", "rc-shikharini", "rc-pana", "rc-coconut-water"]),
]

# Названия блюд для указателя (бенгальские/санскритские, как в рецептах)
INDEX = {
    "rc-shali-anna": (["шали-анна", "бхат"], ["shali-anna", "bhat"]),
    "rc-dadhi-bhat": (["дадхи-бхат"], ["dadhi-bhat"]),
    "rc-ada-lembu": (["лембу-ада-кханда (имбирь с лимоном)"], ["lembu-ada-khanda (ginger with lemon)"]),
    "rc-mudga-ankura": (["мудга-анкура (пророщенный мунг)"], ["mudga-ankura (sprouted mung)"]),
    "rc-shukta": (["шукта (шукто)"], ["shukta (shukto)"]),
    "rc-nimba-begun": (["нимба-бегун (нимба-вартаки)"], ["nimba-begun (nimba-vartaki)"]),
    "rc-shak": (["шак", "вастука-шак"], ["shak", "vastuka-shak"]),
    "rc-shukta-churna": (["шукта-чурна"], ["shukta-churna"]),
    "rc-patol-bhaja": (["патол-бхаджа", "пхула-бади"], ["patol-bhaja", "phula-bari"]),
    "rc-mocha-ghanta": (["моча-гханта"], ["mocha-ghanta"]),
    "rc-dugdha-lau": (["дугдха-лау (дугдха-тумби)"], ["dugdha-lau (dugdha-tumbi)"]),
    "rc-kushmanda-bari": (["кушманда с бади (кумра-бади)"], ["kushmanda with bari (kumra-bari)"]),
    "rc-mankachu": (["манакачу (ман-качу)"], ["mankachu (man-kachu)"]),
    "rc-marichera-jhal": (["маричера джхал"], ["maricera jhal"]),
    "rc-laphra": (["лапхра (лабра)"], ["laphra (labra)"]),
    "rc-mudga-supa": (["мудга-супа (мунг-дал)"], ["mudga-supa (mung dal)"]),
    "rc-bari": (["бади (бари)", "кумра-бади"], ["bari (badi)", "kumra-bari"]),
    "rc-phula-bara": (["пхула-бада"], ["phula-bada"]),
    "rc-kanji-bara": (["канджи-бада"], ["kanji-bada"]),
    "rc-madhuramla": (["мадхурамла (амбал)"], ["madhuramla (ambal)"]),
    "rc-amra-kasundi": (["амра-кашанди"], ["amra-kasundi"]),
    "rc-ama-satta": (["ама-сатта (ам-сатта)"], ["am-satta (ama-satta)"]),
    "rc-paramanna": (["параманна (пайас)"], ["paramanna (payasa)"]),
    "rc-gopinatha-kshira": (["амрита-кели (кхир Гопинатхи)"], ["amrita-keli (Gopinatha’s kshira)"]),
    "rc-ghana-dugdha": (["гхана-дугдха (кшира)"], ["ghana-dugdha (kshira)"]),
    "rc-dadhi-chida": (["дадхи-чида"], ["dadhi-chida"]),
    "rc-dugdha-chida": (["дугдха-чида"], ["dugdha-chida"]),
    "rc-chhana-sharkara": (["чхана с сахаром"], ["chhana with sugar"]),
    "rc-kshira-puli": (["кшира-пули"], ["kshira-puli"]),
    "rc-narikela-puli": (["нарикела-пули"], ["narikela-puli"]),
    "rc-shali-ladu": (["шали-наду"], ["shali nadu"]),
    "rc-chida-ladu": (["чида-наду"], ["chida nadu"]),
    "rc-ukhda": (["укхда (кхаичур)"], ["ukhda (khaichur)"]),
    "rc-dhaniya-mauri-nadu": (["дхания-маури-наду"], ["dhaniya-mauri nadu"]),
    "rc-shunthi-nadu": (["шунтхи-кханда-наду"], ["shunthi-khanda nadu"]),
    "rc-narikela-khanda": (["нарикела-кханда", "Ганга-джали"], ["narikela-khanda", "Ganga-jali"]),
    "rc-khaja": (["кхаджа", "тила-кхаджа"], ["khaja", "tila-khaja"]),
    "rc-ghol": (["гхол (пахта)"], ["ghol (buttermilk)"]),
    "rc-shikharini": (["шикхарини (расала)"], ["shikharini (rasala)"]),
    "rc-pana": (["пана"], ["pana"]),
    "rc-coconut-water": (["нарикела (кокосовая вода)"], ["narikela (coconut water)"]),
}

GLOSSARY = [
    ("бади (бари)", "bari (badi)", "mc-bari",
     "сушёные на солнце шарики из молотого бобового теста (урад, мунг); их жарят и кладут в овощи.",
     "sun-dried drops of ground pulse batter (urad, mung), fried and added to vegetables."),
    ("бада", "bada", "mc-bara", "жареная лепёшка-оладья из бобового теста.", "a fried fritter of pulse batter."),
    ("бель", "bel", "mc-pana-water", "плод дерева бильва с душистой мякотью; из спелой мякоти делают пану.",
     "the fruit of the bilva tree with fragrant pulp; ripe pulp makes pana."),
    ("бхаджа", "bhaja", "mc-vegetable-dishes", "жареное: овощи, обжаренные в масле или гхи.",
     "a fry: vegetables fried in oil or ghee."),
    ("гханта", "ghanta", "mc-mocha-ghanta", "густое тушёное блюдо из мелко нарезанных и размятых овощей.",
     "a thick stew of finely cut and mashed vegetables."),
    ("гур", "gur", "mc-sugar", "тёмный густой сахар из уваренного сока тростника или финиковой пальмы — первая "
     "ступень сахара.", "dark thick sugar boiled from cane or date-palm juice — the first stage of sugar."),
    ("гхи", "ghee", "mc-ghee-oil-salt", "топлёное коровье масло; праздничный жир: им поливают рис для Господа, на "
     "нём жарят сладости.", "clarified cow’s butter; the festive fat — poured on the Lord’s rice, used to fry sweets."),
    ("джхол", "jhol", "mc-shukta", "жидкое блюдо: овощи в бульоне с пастой пряностей.",
     "a thin dish: vegetables in a broth with spice paste."),
    ("камфора (карпура)", "camphor (karpura)", "mc-spices", "съедобная камфора — аромат сладостей и напитков; "
     "кладут крупинку.", "edible camphor — the scent of sweets and drinks; a grain is enough."),
    ("канджи (амани)", "kanji (amani)", "mc-kanji", "кисловатая вода из-под варёного риса, постоявшего ночь.",
     "the sourish water of boiled rice left to stand overnight."),
    ("кашанди", "kasundi", "mc-kasundi-achar", "острый соус из молотой, выдержанной горчицы, часто с зелёным манго.",
     "a sharp relish of ground, matured mustard, often with green mango."),
    ("кханда", "khanda", "mc-sugar", "рыхлый сахар, следующая за гуром ступень очистки.",
     "loose sugar, the stage of refining after gur."),
    ("кхаи", "khai", "mc-khai-chida", "рис, обжаренный в горячем песке до лопания, — воздушный рис.",
     "rice popped in hot sand."),
    ("кшира (кхира)", "kshira (khira)", "mc-dairy", "молоко, уваренное до густоты.", "milk reduced till thick."),
    ("кула", "kula", "mc-kula", "плоская плетёная бамбуковая веялка.", "a flat woven bamboo winnowing fan."),
    ("лау (тумби)", "lau (tumbi)", "mc-dugdha-lau", "тыква-горлянка.", "the bottle gourd."),
    ("ман-качу", "man-kachu", "mc-mankachu", "исполинское таро с огромным клубнем.",
     "giant taro with a huge corm."),
    ("манджари", "manjari", "mc-cooking-for-vishnu", "соцветие туласи; его кладут на подношение.",
     "a tulasi flower-spike, laid on the offering."),
    ("марича", "maricha", "mc-spices", "чёрный перец — главная острота кухни эпохи.",
     "black pepper — the chief heat of the period kitchen."),
    ("мисри", "misri", "mc-sugar", "прозрачный леденцовый сахар, высшая ступень очистки.",
     "clear rock sugar, the highest stage of refining."),
    ("моча", "mocha", "mc-mocha-ghanta", "тёмно-лиловое соцветие банана.", "the dark purple banana flower."),
    ("наду (ладу)", "nadu (ladu)", "mc-ladu", "сладкие шарики.", "sweet balls."),
    ("панч-пхорон", "panch-phoron", "mc-spices", "пять целых пряностей для заправки: тмин, фенхель, пажитник, "
     "чёрный тмин и горчица (или радхуни).", "five whole spices for tempering: cumin, fennel, fenugreek, nigella "
     "and mustard (or radhuni)."),
    ("патол", "patol", "mc-patol", "маленький полосатый бенгальский «огурчик» с плетистой лианы.",
     "the small striped pointed gourd of Bengal."),
    ("пиппали, чаи", "pippali, chai", "mc-spices", "длинный перец; вместе с марича давал остроту до чили.",
     "long pepper; with maricha it gave heat before chilli."),
    ("прасад", "prasad", "mc-shesha-prasad", "пища, поднесённая Господу, — Его милость.",
     "food offered to the Lord — His mercy."),
    ("пули", "puli", "mc-pitha-puli", "рисовые пирожки, варёные в молоке или на пару.",
     "rice dumplings, simmered in milk or steamed."),
    ("тхор", "thor", "mc-laphra", "сердцевина стебля банана.", "the pith of the banana stem."),
    ("туласи", "tulasi", "mc-cooking-for-vishnu", "священное растение, дорогое Кришне; лист туласи кладут на "
     "каждое подношение.", "the sacred plant dear to Krishna; a tulasi leaf is laid on every offering."),
    ("ханди", "handi", "mc-handi", "круглодонный глиняный горшок; для Господа берут новый.",
     "a round-bottomed clay pot; a new one is used for the Lord."),
    ("чида", "chida", "mc-khai-chida", "плющеный рис (рисовые хлопья).", "flattened rice."),
    ("чула", "chula", "mc-chula", "глиняный очаг, вылепленный в полу кухни.",
     "the clay hearth moulded into the kitchen floor."),
    ("чхана", "chhana", "mc-chhana", "свежий творог: молоко, свёрнутое кислой сывороткой и откинутое на ткань.",
     "fresh curd cheese: milk split with sour whey and drained in a cloth."),
    ("шак", "shak", "mc-shak", "листовая зелень, тушёная или жареная.", "leafy greens, stewed or fried."),
    ("шил-нора", "shil-nora", "mc-shil-nora", "каменная плита и камень-скалка, на которых растирают пряности.",
     "the grinding slab and stone roller for spice pastes."),
    ("шукта", "shukta", "mc-shukta", "горькое блюдо, которым открывают трапезу.",
     "the bitter dish that opens the meal."),
]

SOURCES = {
    "ru": [
        ("Жития", [
            "Кришнадас Кавирадж Госвами. «Шри Чайтанья-чаритамрита» (ЧЧ): Ади-, Мадхья-, Антья-лила.",
            "Вриндаван Дас Тхакур. «Шри Чайтанья-бхагавата» (ЧБ).",
            "Джаянанда. «Чайтанья-мангала».",
        ]),
        ("Кулинарные книги XIX — начала XX в. (общественное достояние)", [
            "Бипрадас Мукхопадхьяй. «Пак-пранали» («Способы стряпни»), т. 1, изд. 1906 (archive.org: pak-pranali-bipradas-mukhopadhyay).",
            "Бипрадас Мукхопадхьяй. «Миштанна-пак» («Приготовление сладостей»), изд. 9, 1898 (in.ernet.dli.2015.324413).",
            "Праджнясундари Деви. «Амиш о нирамиш ахар» («Мясная и вегетарианская пища»), т. 1 (вегетарианский), 1902 (in.ernet.dli.2015.336370).",
            "Мукундарам Чакраварти. «Кавиканкан Чанди» («Чанди-мангал», ок. 1590), изд. 1868 — описания кухни эпохи.",
        ]),
        ("Картотека «Как это было»", [
            "Карточки блюд и утвари — material-culture/items/*.yaml (food, kitchen, worship); выписки — research/food-notes.md.",
        ]),
    ],
    "en": [
        ("Hagiographies", [
            "Krishnadasa Kaviraja Gosvami, Sri Chaitanya-charitamrita (CC): Adi, Madhya, Antya-lila.",
            "Vrindavana Dasa Thakura, Sri Chaitanya-bhagavata (CB).",
            "Jayananda, Chaitanya-mangala.",
        ]),
        ("Cookery books of the 19th – early 20th c. (public domain)", [
            "Bipradas Mukhopadhyay, Pak-pranali (‘Ways of Cooking’), vol. 1, 1906 (archive.org: pak-pranali-bipradas-mukhopadhyay).",
            "Bipradas Mukhopadhyay, Mishtanna-pak (‘Making Sweets’), 9th ed., 1898 (in.ernet.dli.2015.324413).",
            "Prajnasundari Devi, Amish o niramish ahar (‘Meat and Vegetarian Food’), vol. 1 (vegetarian), 1902 (in.ernet.dli.2015.336370).",
            "Mukundaram Chakravarti, Kavikankan Chandi (Chandi-mangal, c. 1590), 1868 ed. — descriptions of the period kitchen.",
        ]),
        ("The ‘As it was’ card index", [
            "Dish and utensil cards — material-culture/items/*.yaml (food, kitchen, worship); notes — research/food-notes.md.",
        ]),
    ],
}

# Источник способа — английский вариант (в YAML только русский)
SRC_EN = {
    "Житие (подача); варка с отливом отвара — Амиш 1902, с. 39–40":
        "Hagiography (serving); boiling and draining the starch-water — Amish 1902, pp. 39–40",
    "Пак-пранали, с. 59–63 («сукта», «уччхер сукта»); Мукундарам, «Чанди-мангал», изд. 1868, с. 100 (шукто, обжаренное в гхи с хингом и тмином)":
        "Pak-pranali, pp. 59–63 (‘sukta’, ‘uchchher sukta’); Mukundaram, Chandi-mangal, 1868 ed., p. 100 (shukto fried in ghee with hing and cumin)",
    "Амиш 1902, с. 283 («ним-бегун чхечки»)": "Amish 1902, p. 283 (‘nim-begun chhechki’)",
    "Амиш 1902, с. ~196 («патол бхаджа»); бади — с. 351–354": "Amish 1902, p. ~196 (‘patol bhaja’); bari — pp. 351–354",
    "Амиш 1902, с. 194 и сл. («шак бхаджа»; вастука — с имбирём; джутовый шак — с рисовой пастой, № 156); Пак-пранали (общее правило)":
        "Amish 1902, pp. 194 ff. (‘shak bhaja’; vastuka with ginger; jute greens with rice paste, no. 156); Pak-pranali (general rule)",
    "Амиш 1902, с. 329–330 («мочар гханта»)": "Amish 1902, pp. 329–330 (‘mochar ghanta’)",
    "Пак-пранали, с. 78 («лауэр гханта», нирамиш); Амиш 1902, с. 322–323; Мукундарам, «Чанди-мангал», изд. 1868, с. 101 (лау в молоке с кхандой и фенхелем)":
        "Pak-pranali, p. 78 (‘lauer ghanta’, niramish); Amish 1902, pp. 322–323; Mukundaram, Chandi-mangal, 1868 ed., p. 101 (lau in milk with khanda and fennel)",
    "Амиш 1902, с. 351–354 («кумра-бари»); Пак-пранали, с. 59 (крепкие бади кладут в начале, пышные — в конце)":
        "Amish 1902, pp. 351–354 (‘kumra-bari’); Pak-pranali, p. 59 (hard bari go in first, puffy ones at the end)",
    "Амиш 1902, с. 176–177 («манкачу бхате»)": "Amish 1902, pp. 176–177 (‘mankachu bhate’)",
    "Пак-пранали, с. 116 («сонамуг»: «немного сладкого и молока делают мунг-дал вкуснее»)":
        "Pak-pranali, p. 116 (‘sonamug’: ‘a little sweet and milk make mung dal tastier’)",
    "Амиш 1902, с. 45–47 (амани и канджи-бада)": "Amish 1902, pp. 45–47 (amani and kanji-bada)",
    "Пак-пранали, с. 452 (амбал: «сырой тамаринд лучше, спелый чернит»), с. 453 (вариант на финиковом соке)":
        "Pak-pranali, p. 452 (ambal: ‘raw tamarind is better, ripe darkens’), p. 453 (a version with date-palm juice)",
    "Житие (состав); «бхат макха» — Амиш 1902, с. 45": "Hagiography (ingredients); ‘bhat makha’ — Amish 1902, p. 45",
    "Житие (состав); проращивание — общее домашнее правило": "Hagiography (ingredients); sprouting — common household practice",
    "Реконструкция по житию; приём «джхол» — Пак-пранали, с. 59–63; перец и имбирь вместо чили — Мукундарам, изд. 1868, с. 101 (*марич* и сок имбиря)":
        "Reconstructed from the hagiography; the ‘jhol’ method — Pak-pranali, pp. 59–63; pepper and ginger instead of chilli — Mukundaram, 1868 ed., p. 101 (*marich* and ginger juice)",
    "Житие (что и зачем); сушка — реконструкция; сушёные листья джута в горьких блюдах — Пак-пранали, с. 59–63":
        "Hagiography (what and why); drying — reconstruction; dried jute leaves in bitter dishes — Pak-pranali, pp. 59–63",
    "Пак-пранали, с. 442–443 («джхал-кашанди»), меры уменьшены": "Pak-pranali, pp. 442–443 (‘jhal-kasundi’), quantities reduced",
    "Пак-пранали (ама-сатта: сок спелого манго сушат слой за слоем)": "Pak-pranali (am-satta: ripe mango juice dried layer upon layer)",
    "Реконструкция (общее домашнее правило); Амиш 1902, с. 40 (о пахте)": "Reconstruction (common household practice); Amish 1902, p. 40 (on buttermilk)",
    "Пак-пранали, с. 455–456 («камини чалер паес»: «прежде вместо розовой воды клали камфору и кардамон»)":
        "Pak-pranali, pp. 455–456 (‘kamini chaler payes’: ‘formerly camphor and cardamom were used instead of rose water’)",
    "Реконструкция: кшира «три части выпарить, одна остаётся» — Миштанна-пак 1898, гл. 1; рис в молоке — Пак-пранали, с. 455–456. Подлинный рецепт храма Ремуны не опубликован.":
        "Reconstruction: kshira ‘boil off three parts, one remains’ — Mishtanna-pak 1898, ch. 1; rice in milk — Pak-pranali, pp. 455–456. The Remuna temple’s own recipe is unpublished.",
    "Миштанна-пак 1898, гл. 1 («три части молока выпарив, одну оставить — густой кшир; почти всё — кхоа»; «молоко без воды даёт белый кшир, разбавленное — тёмный»)":
        "Mishtanna-pak 1898, ch. 1 (‘boil off three parts of the milk and keep one — thick kshir; nearly all — khoa’; ‘milk without water gives white kshir, watered milk dark’)",
    "Житие (состав и способ); ополаскивание чиды — Пак-пранали, с. 456": "Hagiography (ingredients and method); rinsing the chida — Pak-pranali, p. 456",
    "Житие (состав и способ)": "Hagiography (ingredients and method)",
    "Миштанна-пак 1898, с. 260–263 («бхапа-пули», «дудхе аотано пули»); Мукундарам, изд. 1868, с. 101 (кшира-пули у Кхулланы)":
        "Mishtanna-pak 1898, pp. 260–263 (‘bhapa-puli’, ‘dudhe aotano puli’); Mukundaram, 1868 ed., p. 101 (kshira-puli at Khullana’s)",
    "Миштанна-пак 1898, с. 260–263 («бхапа-пули»)": "Mishtanna-pak 1898, pp. 260–263 (‘bhapa-puli’)",
    "Житие (состав и порядок); меры — реконструкция; ср. «ананда-ладу», Миштанна-пак 1898, с. 70–71":
        "Hagiography (ingredients and order); quantities — reconstruction; cf. ‘ananda-ladu’, Mishtanna-pak 1898, pp. 70–71",
    "Житие (порядок); вздувание на песке и «чирар чакти» — Миштанна-пак 1898, гл. 2":
        "Hagiography (order); puffing on sand and ‘chirar chakti’ — Mishtanna-pak 1898, ch. 2",
    "Житие (состав); меры и пряности — Миштанна-пак 1898, с. 62–63 («кхаичур»: кардамон, корица, сушёный имбирь, камфора — почти слово в слово с житием)":
        "Hagiography (ingredients); quantities and spices — Mishtanna-pak 1898, pp. 62–63 (‘khaichur’: cardamom, cinnamon, dry ginger, camphor — almost word for word as in the hagiography)",
    "Житие (состав дан полностью)": "Hagiography (full list of ingredients)",
    "Житие (состав)": "Hagiography (ingredients)",
    "Житие (состав и назначение); коли — по «Амрита-праваха-бхашье» к Антья 10.24 (сушёные ягоды кул); меры — реконструкция":
        "Hagiography (ingredients and purpose); koli — after the Amrita-pravaha-bhashya on Antya 10.24 (dried kul berries); quantities — reconstruction",
    "Миштанна-пак 1898, гл. 2, с. ~60–61 («нарикули»: кокос с «кхаром» — гуром, отжатым от патоки; лучший — нолен-гур); гл. 10 (кокосовый сандеш = «расакара»)":
        "Mishtanna-pak 1898, ch. 2, pp. ~60–61 (‘narikuli’: coconut with ‘khar’ — gur pressed from its molasses; best is nolen-gur); ch. 10 (coconut sandesh = ‘rasakara’)",
    "Миштанна-пак 1898, с. 48–50 (чхана, «чхана бхаджа»)": "Mishtanna-pak 1898, pp. 48–50 (chhana, ‘chhana bhaja’)",
    "Реконструкция по традиционному составу «Бхава-пракаши» (простокваша, сахар, перец, кардамон, камфора); отдельного рецепта в PD-книгах XIX в. не найдено":
        "Reconstructed from the traditional composition in the Bhava-prakasha (curd, sugar, pepper, cardamom, camphor); no separate recipe found in the 19th-c. public-domain books",
    "Реконструкция (состав паны по традиции Пури); мисри-шарбат — Миштанна-пак 1898, с. 273":
        "Reconstruction (pana as made in the Puri tradition); misri sherbet — Mishtanna-pak 1898, p. 273",
    "Житие; охлаждение в воде — так же Миштанна-пак 1898, с. 278": "Hagiography; cooling in water — likewise Mishtanna-pak 1898, p. 278",
    "Миштанна-пак 1898, с. 143–145 (кхаджа), с. ~66–67 (тиле-кхаджа)": "Mishtanna-pak 1898, pp. 143–145 (khaja), pp. ~66–67 (tile-khaja)",
    "Пак-пранали (изд. 1906), ч. II — «дата-чаччари» (смешанные овощи со стеблями и бари, панч-пхорон, горчица, лавровый лист)":
        "Pak-pranali (1906 ed.), pt. II — ‘data-chachchari’ (mixed vegetables with stalks and bari, panch-phoron, mustard, bay leaf)",
    "Реконструкция по житию и общему правилу «чхечки/гханта» Пак-пранали (с. 59–63); Мукундарам, изд. 1868, с. 100 (тыква в доме Кхулланы)":
        "Reconstructed from the hagiography and Pak-pranali’s general ‘chhechki/ghanta’ rule (pp. 59–63); Mukundaram, 1868 ed., p. 100 (pumpkin in Khullana’s house)",
    "Пак-пранали, с. 415–416; Амиш 1902, с. 330 (о соли)": "Pak-pranali, pp. 415–416; Amish 1902, p. 330 (on salt)",
    "Житие (состав и способ); сироп — Миштанна-пак 1898, с. 53–54; «бич мара» — с. 55–58 (батаса, «чинир мурки»); ср. «элачдана», с. 67, и мунговые ладу, с. 132":
        "Hagiography (ingredients and method); syrup — Mishtanna-pak 1898, pp. 53–54; ‘bich mara’ — pp. 55–58 (batasa, ‘chinir murki’); cf. ‘elachdana’, p. 67, and mung ladu, p. 132",
    "Житие (состав и назначение); коли — по «Амрита-праваха-бхашье» к Антья 10.24 (сушёные ягоды кул); сироп, «бич мара» и капли батасы — Миштанна-пак 1898, с. 53–58; шунтхи в сладостях — с. 62–63, 121; кориандр с шунтхи для пищеварения — с. 285–286 («хаджми джал»)":
        "Hagiography (ingredients and purpose); koli — after the Amrita-pravaha-bhashya on Antya 10.24 (dried kul berries); syrup, ‘bich mara’ and batasa drops — Mishtanna-pak 1898, pp. 53–58; shunthi in sweets — pp. 62–63, 121; coriander with shunthi for digestion — pp. 285–286 (‘hajmi jal’)",
    "Житие (состав и порядок); приёмы и доли — Миштанна-пак 1898, с. 120–121 («бесани», «теути») и с. 132 («мунговые ладу»); сироп — с. 53–54":
        "Hagiography (ingredients and order); techniques and ratios — Mishtanna-pak 1898, pp. 120–121 (‘besani’, ‘teuti’) and p. 132 (‘mung ladu’); syrup — pp. 53–54",
    "Житие (порядок); «чирар чакти» — Миштанна-пак 1898, с. 61–62 (жареная чида в уваренном гуре, «бич мара», по вкусу кардамон или перец с камфорой); жарка на песке — Пак-пранали, с. 121; пхуткалаи — как мунговые ладу, Миштанна-пак, с. 132":
        "Hagiography (order); ‘chirar chakti’ — Mishtanna-pak 1898, pp. 61–62 (fried chida in boiled-down gur, ‘bich mara’, cardamom or pepper with camphor to taste); roasting in sand — Pak-pranali, p. 121; phutkalai — like mung ladu, Mishtanna-pak, p. 132",
    "Миштанна-пак 1898, с. 231–235 (правила паеса и «нолен-гурер паес»: молоко без воды; тонкий цельный атап, обжаренный в гхи; на сер молока чхатак риса, сладкого до трёх чхатак; закалка гхи с кардамоном и лавровым листом; в конце кардамон и немного камфоры). Подлинный рецепт храма Ремуны не опубликован.":
        "Mishtanna-pak 1898, pp. 231–235 (rules for payes and ‘nolen-gurer payes’: unwatered milk; thin whole atap rice fried in ghee; a chhatak of rice to a ser of milk, up to three chhataks of sweetening; a ghee tempering with cardamom and bay leaf; cardamom and a little camphor at the end). The Remuna temple’s own recipe is unpublished.",
    "Миштанна-пак 1898, с. 23–24 («враджа-макхан»: отцеженная простокваша), с. 24–25 (простокваша из молока, уваренного вдвое), с. 27 («амрита-дадхи»: протереть с сахаром и кардамоном); перец и камфора — по составу «Бхава-пракаши»":
        "Mishtanna-pak 1898, pp. 23–24 (‘vraja-makhan’: drained curd), pp. 24–25 (curd of milk boiled down by half), p. 27 (‘amrita-dadhi’: sieved with sugar and cardamom); pepper and camphor — after the Bhava-prakasha",
    "Миштанна-пак 1898, с. 275 («белер шарбат», два способа) и с. 281 («чинир шарбат, или чинир пана»); мисри-шарбат — с. 273; перец, кардамон и камфора — по пуринскому обычаю":
        "Mishtanna-pak 1898, p. 275 (‘beler sharbat’, two ways) and p. 281 (‘chinir sharbat, or chinir pana’); misri sherbet — p. 273; pepper, cardamom and camphor — after the Puri custom",
    "Амиш 1902, с. 339–340 («шада кумрар гханта», № 307: меры и время); Пак-пранали, с. 89 («кумрар гханта» — из деши, т. е. белой тыквы), с. 112 (старая тыква «пяти-шести месяцев»), с. 59–61 (бади жарят первыми и кладут под конец)":
        "Amish 1902, pp. 339–340 (‘shada kumrar ghanta’, no. 307: quantities and timing); Pak-pranali, p. 89 (‘kumrar ghanta’ — of deshi, i.e. white, pumpkin), p. 112 (an old gourd ‘of five or six months’), pp. 59–61 (bari are fried first and added at the end)",
    "Житие (название); приём — общее правило «далны», Пак-пранали, с. 64–65; перечная паста в конце — там же, с. 64 («саджина-пхул с налте-пата»); перец и имбирь вместо чили — Мукундарам, изд. 1868, с. 101 (*марич* и сок имбиря)":
        "Hagiography (the name); technique — the general rule for ‘dalna’, Pak-pranali, pp. 64–65; pepper paste at the end — ibid., p. 64 (‘sajina-phul with nalte-pata’); pepper and ginger instead of chilli — Mukundaram, 1868 ed., p. 101 (*marich* and ginger juice)",
    "Житие (что и зачем); «налте бхаджа» — Амиш 1902, с. 270 (сушёный джутовый лист прокалить на сухой сковороде, растереть руками; две щепоти на первый комок риса с гхи — от застарелого несварения); вариант — «налте чхечки», с. 281; налте в горьких блюдах — Пак-пранали, с. 59–60":
        "Hagiography (what and why); ‘nalte bhaja’ — Amish 1902, p. 270 (dried jute leaf tossed on a dry pan and crumbled by hand; two pinches on the first mouthful of rice with ghee — for long-standing indigestion); a variant — ‘nalte chhechki’, p. 281; nalte in bitter dishes — Pak-pranali, pp. 59–60",
}

# ───────────────────────── словарь интерфейса ─────────────────────────

UI = {
    "ru": dict(
        lang="ru", title="Кухня Махапрабху", subtitle="Блюда, которые подавали Шри Чайтанье",
        cover_note="Сорок один рецепт по «Шри Чайтанья-чаритамрите» и «Шри Чайтанья-бхагавате» "
                   "с бенгальскими кулинарными книгами XIX века",
        cover_foot="Шри Гауранга · «Как это было» · кулинарная книга",
        toc="Содержание", preface="Предисловие", chapter="Глава", index="Указатель блюд", glossary="Словарик",
        sources="Источники", photos="Иллюстрации", served="Где и кому подавали", hag="Что сказано в житии",
        ingredients="Что нужно", for4="на 4 порции", method="Как готовить", offering="Как подносить",
        notes="Примечания", src="Способ", ev_hag="состав и подача — по житию",
        ev_rec="житие называет блюдо, способ восстановлен по книге XIX в.",
        badge_hag="По житию", badge_rec="Реконструкция", badge_ours="Способ наш · не проверен", ours_h="Способ восстановлен нами", page="с.", recipes_in="Рецепты главы",
        no_photo="", card="карточка", photo="Фото", see="см. с.",
    ),
    "en": dict(
        lang="en", title="Mahaprabhu’s Kitchen", subtitle="Dishes offered to Sri Chaitanya",
        cover_note="Forty-one recipes from the Sri Chaitanya-charitamrita and the Sri Chaitanya-bhagavata, "
                   "worked out with the Bengali cookery books of the nineteenth century",
        cover_foot="Sri Gauranga · ‘As it was’ · a cookery book",
        toc="Contents", preface="Preface", chapter="Chapter", index="Index of dishes", glossary="Glossary",
        sources="Sources", photos="Illustrations", served="Where and to whom it was served",
        hag="What the hagiography says", ingredients="You will need", for4="serves 4", method="Method",
        offering="Offering", notes="Notes", src="Method after", ev_hag="ingredients and serving from the hagiography",
        ev_rec="the hagiography names the dish; the method is reconstructed from a 19th-c. book",
        badge_hag="From the hagiography", badge_rec="Reconstruction", badge_ours="Our method · untested", ours_h="Method reconstructed by us", page="p.", recipes_in="In this chapter",
        no_photo="", card="card", photo="Photo", see="see p.",
    ),
}

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def preface_html(L):
    if L == "ru":
        return """
<p class="lead">Эта книга собирает блюда, которые, по житиям, подавали Шри Чайтанье Махапрабху и Его спутникам:
в Навадвипе у Шачи-маты, в Шантипуре у Адвайты Ачарьи, в Пури у Сарвабхаумы, Джагадананды и других преданных,
на празднике чиды в Панихати; и сладости и приправы, которые Дамаянти год за годом собирала Господу в Пури.
Всё здесь готовится не для себя, а для Него: блюдо становится прасадом, когда его поднесли.</p>

<h3>Как читать рецепт</h3>
<p>Жития называют блюда щедро и с любовью, но почти никогда не дают мер и шагов. Поэтому у каждого рецепта две
части.</p>
<div class="howto">
  <div class="howto-item"><span class="howto-mark mark-hag">“</span><div><b>Что сказано в житии</b> — только то, что прямо
  есть в «Чайтанья-чаритамрите» или «Чайтанья-бхагавате»: название блюда, кто, где и кому его подавал, иногда
  состав. Над этим — плашка «Где и кому подавали» со ссылками на стихи.</div></div>
  <div class="howto-item"><span class="howto-mark mark-step">1</span><div><b>Способ</b> — как такое блюдо готовили
  бенгальские хозяйки по кулинарным книгам XIX в. («Пак-пранали», «Миштанна-пак», «Амиш о нирамиш ахар») или по
  самому житию, если оно описывает приготовление. Источник способа указан мелко внизу.</div></div>
  <div class="howto-item"><span class="howto-mark mark-badge">◆</span><div>Пометка <b>«По житию»</b> значит: состав
  или способ даны житием, книга лишь уточняет меры. <b>«Реконструкция»</b>: житие называет блюдо, а способ
  восстановлен по книге XIX в. <b>«Способ наш · не проверен»</b>: ни в житии, ни в старых книгах способа не нашлось
  (или нашлись только отдельные приёмы), и мы собрали его сами по общим правилам бенгальской кухни. Такие рецепты
  сначала приготовьте на пробу; в рамке над шагами сказано, что именно подобрано нами и на что смотреть.</div></div>
  <div class="howto-item"><span class="howto-mark mark-warn">!</span><div>Значок <b>⚠</b> в примечаниях отмечает
  замены: где старая книга требует продукт, которого во времена Господа не было.</div></div>
</div>

<h3>Продукты эпохи и замены</h3>
<p>Кухня Махапрабху не знала продуктов, привезённых из Америки позже: чили, картофеля, томатов, кукурузы, арахиса,
ананаса. Где книга XIX в. их требует, мы заменяем:</p>
<table class="subst">
<thead><tr><th>Вместо</th><th>Берём</th></tr></thead>
<tbody>
<tr><td>чили</td><td>чёрный перец (<i>марича</i>), длинный перец (<i>пиппали</i>, <i>чаи</i>), свежий или сушёный имбирь</td></tr>
<tr><td>картофеля</td><td>сырой зелёный банан, ямс (<i>ол</i>), таро (<i>ман-качу</i>)</td></tr>
<tr><td>белого фабричного сахара</td><td><i>кханда</i> или <i>чини</i> домашней выварки, <i>мисри</i>, <i>гур</i> (тростниковый или финиковый)</td></tr>
<tr><td>томатов, кукурузы, арахиса, ананаса</td><td>не используются</td></tr>
<tr><td>розовой воды, изюма, фисташек, льда</td><td>опускаем; аромат дают камфора, кардамон, гвоздика — как в житии</td></tr>
<tr><td>лука и чеснока</td><td>вайшнавская кухня их не знает</td></tr>
</tbody></table>
<p>Масло — гхи и горчичное (для жарки овощей), иногда кунжутное. Все рецепты — на 4 порции; меры старых книг
пересчитаны: тола ≈ 11,7 г, чхатак ≈ 58 г, пой ≈ 233 г, сер ≈ 933 г.</p>

<h3>Как подносить</h3>
<p>Повар омывается и надевает чистую ткань; на чистой кухне во время стряпни ничего не пробуют и не нюхают —
Мадхавендра Пури устыдился даже желания узнать вкус кхира Гопинатхи прежде подношения (ЧЧ Мадхья 4.119–121).
Рис ставят горой посредине листа, вокруг — чашечки с блюдами; на рис и на каждое блюдо кладут лист или манджари
туласи, рядом — кувшин чистой благоуханной воды (ЧЧ Мадхья 3.56, 15.220). Только после подношения пища становится
прасадом, и её раздают.</p>
"""
    return """
<p class="lead">This book gathers the dishes which, according to the hagiographies, were served to Sri Chaitanya
Mahaprabhu and His associates: in Navadvipa by Shachi-mata, in Shantipur by Advaita Acharya, in Puri by Sarvabhauma,
Jagadananda and other devotees, at the chida festival in Panihati; and the sweets and relishes Damayanti packed for
the Lord in Puri year after year. Everything here is cooked not for ourselves but for Him: a dish becomes prasad
once it has been offered.</p>

<h3>How to read a recipe</h3>
<p>The hagiographies name dishes lavishly and lovingly, but almost never give quantities or steps. So every recipe
has two parts.</p>
<div class="howto">
  <div class="howto-item"><span class="howto-mark mark-hag">“</span><div><b>What the hagiography says</b> — only what
  stands in the Chaitanya-charitamrita or Chaitanya-bhagavata: the name of the dish, who served it, where and to
  whom, sometimes its ingredients. Above it, the panel “Where and to whom it was served” gives the verses.</div></div>
  <div class="howto-item"><span class="howto-mark mark-step">1</span><div><b>The method</b> — how Bengali housewives
  made such a dish according to the cookery books of the 19th century (Pak-pranali, Mishtanna-pak, Amish o niramish
  ahar), or from the hagiography itself where it describes the cooking. The source is given in small print below.
  </div></div>
  <div class="howto-item"><span class="howto-mark mark-badge">◆</span><div><b>“From the hagiography”</b> means the
  ingredients or method are given by the hagiography and the book only fixes the quantities. <b>“Reconstruction”</b>:
  the hagiography names the dish, and the method is restored from a 19th-c. book. <b>“Our method · untested”</b>:
  neither the hagiography nor the old books give the method (or only single techniques), and we put it together
  ourselves on the general rules of Bengali cooking. Cook these as a trial first; the box above the steps says what
  exactly is ours and what to watch for.</div></div>
  <div class="howto-item"><span class="howto-mark mark-warn">!</span><div>The sign <b>⚠</b> in the notes marks a
  substitution — where the old book calls for something unknown in the Lord’s time.</div></div>
</div>

<h3>Foods of the period and substitutions</h3>
<p>Mahaprabhu’s kitchen did not know the foods brought later from the Americas: chilli, potato, tomato, maize,
peanut, pineapple. Where a 19th-c. book calls for them, we substitute:</p>
<table class="subst">
<thead><tr><th>Instead of</th><th>Use</th></tr></thead>
<tbody>
<tr><td>chilli</td><td>black pepper (<i>maricha</i>), long pepper (<i>pippali</i>, <i>chai</i>), fresh or dry ginger</td></tr>
<tr><td>potato</td><td>green cooking banana, yam (<i>ol</i>), taro (<i>man-kachu</i>)</td></tr>
<tr><td>white factory sugar</td><td>home-boiled <i>khanda</i> or <i>chini</i>, <i>misri</i>, <i>gur</i> (cane or date-palm)</td></tr>
<tr><td>tomato, maize, peanut, pineapple</td><td>not used</td></tr>
<tr><td>rose water, raisins, pistachios, ice</td><td>left out; camphor, cardamom and clove give the scent, as in the hagiography</td></tr>
<tr><td>onion and garlic</td><td>unknown to the Vaishnava kitchen</td></tr>
</tbody></table>
<p>The fats are ghee and mustard oil (for frying vegetables), sometimes sesame oil. All recipes serve 4; the old
measures are converted: tola ≈ 11.7 g, chhatak ≈ 58 g, poa ≈ 233 g, ser ≈ 933 g.</p>

<h3>Offering</h3>
<p>The cook bathes and puts on clean cloth; in a clean kitchen nothing is tasted or even smelt while cooking —
Madhavendra Puri was ashamed of merely wishing to know the taste of Gopinatha’s kshira before it was offered
(CC Madhya 4.119–121). The rice is heaped in the middle of the leaf, the cups of dishes around it; a tulasi leaf or
manjari goes on the rice and on every dish, and beside them a jug of pure scented water (CC Madhya 3.56, 15.220).
Only after the offering does the food become prasad, and then it is shared out.</p>
"""


# ───────────────────────── помощники ─────────────────────────

def esc(s):
    return html.escape(str(s), quote=False)


def md(s):
    """Экранирование + *курсив* + ⚠ как значок."""
    s = esc(s)
    s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
    s = s.replace("⚠", '<span class="warn">⚠</span>')
    return s


def ref_en(ref):
    r = ref
    for a, b in [("ЧЧ", "CC"), ("ЧБ", "CB"), ("Мадхья", "Madhya"), ("Антья", "Antya"), ("Ади", "Adi"),
                 ("Джаянанда", "Jayananda"), ("фр.", "fr."), ("дв.", "v.")]:
        r = r.replace(a, b)
    return r


QTY_WORDS = [
    ("очищенных цветков", "cleaned florets"), ("рисовое зерно", "a rice grain"), ("крупинка с", "a grain the size of"),
    ("в тесто", "in the dough"), ("в сироп", "in the syrup"), ("выход", "yield"), ("мякоти", "pulp"),
    ("сколько нужно", "as needed"), ("по вкусу", "to taste"), ("несколько", "a few"), ("крупинка", "a grain"),
    ("щепоти", "pinches"), ("щепоть", "a pinch"), ("горсть", "a handful"), ("коробочек", "pods"),
    ("коробочки", "pods"), ("бутона", "buds"), ("листа", "leaves"), ("кокоса", "coconuts"), ("кокос", "coconut"),
    ("крупное", "large"), ("небольшая", "small"), ("небольшой", "small"), ("средний", "medium"),
    ("капли на комок", "drops a mouthful"), ("свежих", "fresh"),
    ("сухого", "dry"), ("сухих", "dry"), ("ростков", "sprouts"), ("чханы", "chhana"), ("сока", "juice"),
    ("ст. л.", "tbsp"), ("ч. л.", "tsp"), ("шт.", "pcs"), ("по ", "each "), ("до ", "up to "),
]


def qty(q, L):
    q = str(q)
    parts = q.split(" / ")
    if len(parts) > 1 and not re.search("[а-яё]", parts[-1], re.I):
        return parts[-1] if L == "en" else " / ".join(parts[:-1])
    if L == "ru":
        return q
    s = q
    for a, b in QTY_WORDS:
        s = s.replace(a, b)
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = re.sub(r"(?<=[\d½])\s*мл\b", " ml", s)
    s = re.sub(r"(?<=[\d½])\s*г\b", " g", s)
    s = re.sub(r"(?<=[\d½])\s*л\b", " l", s)
    s = re.sub(r"^each (.*?)( tsp| tbsp)$", r"\1\2 each", s)
    s = re.sub(r"(?<![\d.,])1 pcs", "1", s)
    if re.search("[а-яё]", s, re.I):
        print("  ! qty not translated:", q, "→", s, file=sys.stderr)
    return s


def load_cards():
    cards = {}
    for f in sorted(glob.glob(os.path.join(MC, "items", "*.yaml"))):
        for it in yaml.safe_load(open(f, encoding="utf-8")) or []:
            cards[it["id"]] = it
    return cards


def load_photos():
    p = os.path.join(BOOK, "img", "photos.yaml")
    if not os.path.exists(p):
        return []
    return yaml.safe_load(open(p, encoding="utf-8")) or []


def img_src(file):
    """Путь картинки относительно HTML книги."""
    if file.startswith("material-culture/"):
        return os.path.relpath(os.path.join(REPO, file), BOOK)
    return "img/" + file


def credit(ph, L):
    parts = []
    if ph.get("author"):
        parts.append(esc(ph["author"]))
    lic = ph.get("license", "")
    if ph.get("license_url"):
        parts.append(f'<a href="{esc(ph["license_url"])}">{esc(lic)}</a>')
    elif lic:
        parts.append(esc(lic))
    if ph.get("url"):
        host = re.sub(r"^https?://(www\.)?([^/]+).*$", r"\2", ph["url"])
        parts.append(f'<a href="{esc(ph["url"])}">{esc(host)}</a>')
    return " · ".join(parts)


def figure(ph, L, cls="photo"):
    cap = ph.get("caption", {}).get(L) or ""
    warn = ph.get("warn", {}).get(L) if ph.get("warn") else ""
    w = f' <span class="warn">⚠</span> {md(warn)}' if warn else ""
    pos = ph.get("position", "center")
    return (f'<figure class="{cls}"><img src="{esc(img_src(ph["file"]))}" alt="{esc(cap)}" '
            f'style="object-position:{esc(pos)}" loading="eager">'
            f'<figcaption><span class="cap">{md(cap)}{w}</span><span class="credit">{credit(ph, L)}</span>'
            f'</figcaption></figure>')


ORN = """<svg class="orn" viewBox="0 0 240 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1">
<path d="M4 12 H92"/><path d="M148 12 H236"/><path d="M92 12 c6 -6 12 -6 16 0 c-4 6 -10 6 -16 0z"/>
<path d="M148 12 c-6 -6 -12 -6 -16 0 c4 6 10 6 16 0z"/>
<path d="M120 2 c5 5 5 15 0 20 c-5 -5 -5 -15 0 -20z" fill="currentColor" fill-opacity=".25"/>
<path d="M120 7 c8 -2 12 2 14 5 c-2 3 -6 7 -14 5"/><path d="M120 7 c-8 -2 -12 2 -14 5 c2 3 6 7 14 5"/>
<circle cx="84" cy="12" r="1.6" fill="currentColor"/><circle cx="156" cy="12" r="1.6" fill="currentColor"/>
<circle cx="76" cy="12" r="1" fill="currentColor"/><circle cx="164" cy="12" r="1" fill="currentColor"/></g></svg>"""

LEAF = """<svg class="leaf" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22 C12 14 12 8 12 3" fill="none"
stroke="currentColor" stroke-width="1.2"/><path d="M12 12 C6 12 4 7 5 4 C9 4 12 7 12 12z" fill="currentColor"
fill-opacity=".85"/><path d="M12 16 C18 16 20 11 19 8 C15 8 12 11 12 16z" fill="currentColor" fill-opacity=".6"/></svg>"""

# Заставка-орнамент для рецептов без фото: лист с горкой риса и чашечками (стилизованно)
LEAF_PLATE = """<svg class="plate" viewBox="0 0 300 120" aria-hidden="true">
<g fill="none" stroke="currentColor" stroke-width="1.1">
<path d="M10 70 C60 18 240 18 290 70 C240 104 60 104 10 70z" fill="currentColor" fill-opacity=".07"/>
<path d="M14 70 H286" stroke-dasharray="2 3"/>
<g stroke-width=".7" opacity=".7"><path d="M60 70 L40 44"/><path d="M90 70 L76 36"/><path d="M120 70 L112 31"/>
<path d="M180 70 L188 31"/><path d="M210 70 L224 36"/><path d="M240 70 L260 44"/>
<path d="M60 70 L42 92"/><path d="M90 70 L78 98"/><path d="M210 70 L222 98"/><path d="M240 70 L258 92"/></g>
<path d="M126 70 C130 46 170 46 174 70z" fill="currentColor" fill-opacity=".18"/>
<circle cx="150" cy="47" r="2.2" fill="currentColor"/>
<ellipse cx="96" cy="74" rx="13" ry="6" fill="currentColor" fill-opacity=".12"/>
<ellipse cx="204" cy="74" rx="13" ry="6" fill="currentColor" fill-opacity=".12"/>
<ellipse cx="68" cy="66" rx="10" ry="5" fill="currentColor" fill-opacity=".12"/>
<ellipse cx="232" cy="66" rx="10" ry="5" fill="currentColor" fill-opacity=".12"/>
</g></svg>"""


# ───────────────────────── сборка HTML ─────────────────────────

def recipe_html(r, n, ch, L, U, photos, pages):
    t = r["title"]
    other = "en" if L == "ru" else None
    ev = r.get("evidence")
    badge = (f'<span class="badge badge-hag">{U["badge_hag"]}</span>' if ev == "hagiography"
             else f'<span class="badge badge-rec">{U["badge_rec"]}</span>')
    if r.get("method_ours"):
        badge += f'<span class="badge badge-ours">{U["badge_ours"]}</span>'
    out = [f'<section class="recipe" id="{r["id"]}">']
    out.append(f'<header class="r-head"><div class="r-kicker"><span class="r-num">№ {n}</span>'
               f'<span class="r-ch">{U["chapter"]} {ROMAN[ch[0]]} · {esc(ch[1][L])}</span>{badge}</div>')
    out.append(f'<h2 class="r-title">{md(t[L])}</h2>')
    if other:
        out.append(f'<div class="r-sub" lang="en">{md(t[other])}</div>')
    out.append("</header>")
    ph = [p for p in photos if p.get("recipe") == r["id"]]
    if ph:
        lay = ph[0].get("layout", "side")
        side = {"side": " side", "tall": " side tall", "banner": ""}[lay]
        out.append('<div class="r-photos' + (' two' if len(ph) > 1 else '') + side + '">' +
                   "".join(figure(p, L) for p in ph[:2]) + "</div>")
    else:
        out.append(f'<div class="r-orn">{LEAF_PLATE}</div>')
    # плашка подачи + житие
    out.append('<div class="r-top">')
    out.append(f'<div class="served"><h4>{U["served"]}</h4><ul>')
    for s in r["served"]:
        ref = s["ref"] if L == "ru" else ref_en(s["ref"])
        out.append(f'<li><span class="ref">{esc(ref)}</span> {md(s[L])}</li>')
    out.append("</ul></div>")
    out.append(f'<blockquote class="hag"><h4>{U["hag"]}</h4><p>{md(r["from_hagiography"][L])}</p></blockquote>')
    out.append("</div>")
    # ингредиенты
    out.append(f'<div class="ingr"><h3>{U["ingredients"]} <span class="for4">{U["for4"]}</span></h3><ul>')
    for i in r["ingredients"]:
        out.append(f'<li><span class="q">{md(qty(i.get("qty", ""), L))}</span><span class="n">{md(i[L])}</span></li>')
    out.append("</ul></div>")
    # шаги
    out.append(f'<div class="method"><h3>{U["method"]}</h3>')
    if r.get("method_ours"):
        out.append(f'<div class="ours"><b>{U["ours_h"]}.</b> {md(r["method_ours"][L])}</div>')
    out.append('<ol>')
    for st in r["method"][L]:
        out.append(f"<li>{md(st)}</li>")
    out.append("</ol></div>")
    # подношение и примечания
    out.append('<div class="r-bottom">')
    out.append(f'<div class="offering">{LEAF}<div><h4>{U["offering"]}</h4><p>{md(r["offering"][L])}</p></div></div>')
    if r.get("notes"):
        nt = r["notes"][L]
        cls = "notes has-warn" if "⚠" in nt else "notes"
        out.append(f'<div class="{cls}"><h4>{U["notes"]}</h4><p>{md(nt)}</p></div>')
    out.append("</div>")
    src = r.get("source_of_method", "")
    if L == "en":
        if src not in SRC_EN:
            print("  ! source_of_method without EN:", src, file=sys.stderr)
        src = SRC_EN.get(src, src)
    evtxt = U["ev_hag"] if ev == "hagiography" else U["ev_rec"]
    out.append(f'<p class="r-src"><b>{U["src"]}:</b> {md(src.rstrip("."))}. <span class="ev">◆ {evtxt.rstrip(".")}.</span></p>')
    out.append("</section>")
    return "\n".join(out)


def build_html(L, recipes, cards, photos, pages):
    U = UI[L]
    byid = {r["id"]: r for r in recipes}
    used = [i for c in CHAPTERS for i in c["ids"]]
    missing = set(byid) - set(used)
    if missing or len(used) != len(set(used)):
        sys.exit(f"Главы не покрывают рецепты: {missing}")
    pg = lambda anchor: f'<span class="pg">{pages[anchor]}</span>' if pages and anchor in pages else '<span class="pg"></span>'

    num = {}
    n = 0
    for c in CHAPTERS:
        for i in c["ids"]:
            n += 1
            num[i] = n

    H = []
    H.append(f"""<!doctype html>
<html lang="{L}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(U['title'])}</title>
<link rel="stylesheet" href="book.css">
</head><body>""")
    # обложка
    cover = [p for p in photos if p.get("place") == "cover"]
    H.append('<section class="cover" id="cover"><div class="cover-frame">')
    H.append(f'<div class="cover-top">{ORN}</div>')
    H.append(f'<h1>{esc(U["title"])}</h1><p class="cover-sub">{esc(U["subtitle"])}</p>')
    if cover:
        H.append(figure(cover[0], L, "cover-photo"))
    else:
        H.append(f'<div class="cover-plate">{LEAF_PLATE}</div>')
    H.append(f'<p class="cover-note">{esc(U["cover_note"])}</p>')
    H.append(f'<div class="cover-bottom">{ORN}<p>{esc(U["cover_foot"])}</p></div>')
    H.append("</div></section>")

    # оглавление
    H.append(f'<section class="toc" id="toc"><h2 class="sec-title">{U["toc"]}</h2>{ORN}<ol class="toc-list">')
    H.append(f'<li class="toc-front"><a href="#preface"><span class="t">{U["preface"]}</span><span class="dots"></span>{pg("preface")}</a></li>')
    for ci, c in enumerate(CHAPTERS):
        H.append(f'<li class="toc-ch"><a href="#ch-{c["key"]}"><span class="t"><span class="rn">{ROMAN[ci]}</span> '
                 f'{esc(c[L])}</span><span class="dots"></span>{pg("ch-" + c["key"])}</a><ol>')
        for i in c["ids"]:
            H.append(f'<li><a href="#{i}"><span class="t">{md(byid[i]["title"][L])}</span><span class="dots"></span>{pg(i)}</a></li>')
        H.append("</ol></li>")
    for key, name in [("index", U["index"]), ("glossary", U["glossary"]), ("sources", U["sources"])]:
        H.append(f'<li class="toc-front"><a href="#{key}"><span class="t">{name}</span><span class="dots"></span>{pg(key)}</a></li>')
    H.append("</ol></section>")

    # предисловие
    H.append(f'<section class="preface" id="preface"><h2 class="sec-title">{U["preface"]}</h2>{ORN}')
    H.append(preface_html(L))
    pre = [p for p in photos if p.get("place") == "preface"]
    for p in pre[:1]:
        H.append(figure(p, L, "photo wide"))
    H.append("</section>")

    # главы
    for ci, c in enumerate(CHAPTERS):
        op = [p for p in photos if p.get("chapter") == c["key"]]
        H.append(f'<section class="chapter-open" id="ch-{c["key"]}"><div class="ch-num">{U["chapter"]} {ROMAN[ci]}</div>'
                 f'<h2 class="ch-title">{esc(c[L])}</h2>{ORN}<p class="ch-intro">{esc(c["intro_" + L])}</p>')
        if op:
            H.append(figure(op[0], L, "photo ch-photo"))
        H.append(f'<div class="ch-list"><h4>{U["recipes_in"]}</h4><ol>')
        for i in c["ids"]:
            H.append(f'<li><a href="#{i}"><span class="n">№ {num[i]}</span> <span class="t">{md(byid[i]["title"][L])}</span>'
                     f'<span class="dots"></span>{pg(i)}</a></li>')
        H.append("</ol></div></section>")
        for i in c["ids"]:
            H.append(recipe_html(byid[i], num[i], (ci, c), L, U, photos, pages))

    # указатель
    entries = []
    for rid, (ru, en) in INDEX.items():
        for name in (ru if L == "ru" else en):
            entries.append((name, rid))
    entries.sort(key=lambda e: e[0].lower().replace("ё", "е"))
    H.append(f'<section class="index" id="index"><h2 class="sec-title">{U["index"]}</h2>{ORN}<ul class="idx">')
    letter = None
    for name, rid in entries:
        l0 = name[0].upper()
        if l0 != letter:
            letter = l0
            H.append(f'<li class="letter">{esc(l0)}</li>')
        H.append(f'<li><a href="#{rid}"><span class="t">{esc(name)}</span><span class="dots"></span>'
                 f'<span class="rno">№ {num[rid]}</span>{pg(rid)}</a></li>')
    H.append("</ul></section>")

    # словарик
    H.append(f'<section class="glossary" id="glossary"><h2 class="sec-title">{U["glossary"]}</h2>{ORN}<dl>')
    gl = sorted(GLOSSARY, key=lambda g: (g[0] if L == "ru" else g[1]).lower())
    for ru, en, card, dru, den in gl:
        if card not in cards:
            print("  ! glossary card missing:", card, file=sys.stderr)
        H.append(f'<div class="g"><dt>{esc(ru if L == "ru" else en)}</dt><dd>{esc(dru if L == "ru" else den)}</dd></div>')
    H.append("</dl></section>")

    # источники + иллюстрации
    H.append(f'<section class="sources" id="sources"><h2 class="sec-title">{U["sources"]}</h2>{ORN}')
    for head, items in SOURCES[L]:
        H.append(f"<h4>{esc(head)}</h4><ul>" + "".join(f"<li>{esc(x)}</li>" for x in items) + "</ul>")
    if photos:
        H.append(f'<h4>{U["photos"]}</h4><ul class="credits">')
        for p in photos:
            where = ""
            if p.get("recipe"):
                where = f'№ {num[p["recipe"]]}'
            elif p.get("chapter"):
                ci = [c["key"] for c in CHAPTERS].index(p["chapter"])
                where = f'{U["chapter"]} {ROMAN[ci]}'
            elif p.get("place") == "cover":
                where = "—"
            elif p.get("place") == "preface":
                where = U["preface"]
            cap = p.get("caption", {}).get(L, "")
            H.append(f'<li><b>{where}</b> {md(cap)}. {credit(p, L)}</li>')
        H.append("</ul>")
    H.append(f'<div class="colophon">{ORN}<p>{esc(U["title"])}</p></div>')
    H.append("</section>")
    H.append("</body></html>")
    return "\n".join(H)


# ───────────────────────── PDF ─────────────────────────

def render_pdf(html_path, pdf_path, tight=None):
    env = dict(os.environ)
    env["BOOK_TIGHT"] = ",".join(f"{k}:{v}" for k, v in (tight or {}).items())
    try:
        root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        env["NODE_PATH"] = root + (":" + env["NODE_PATH"] if env.get("NODE_PATH") else "")
    except FileNotFoundError:
        pass
    subprocess.run(["node", os.path.join(BOOK, "render.js"), html_path, pdf_path], check=True, env=env)


def short_spills(pdf_path, ids):
    """Рецепты, у которых на вторую страницу ушёл лишь хвост (меньше ~900 знаков)."""
    import pypdf
    r = pypdf.PdfReader(pdf_path)
    d = {k.lstrip("/"): r.get_destination_page_number(v) for k, v in r.named_destinations.items()}
    starts = sorted(set(d.values()))
    res = []
    for i in ids:
        p = d.get(i)
        if p is None:
            continue
        nxt = min([s for s in starts if s > p] + [len(r.pages)])
        if nxt - p == 2 and len(r.pages[p + 1].extract_text() or "") < 900:
            res.append(i)
    return res


def pdf_pages(pdf_path):
    import pypdf
    r = pypdf.PdfReader(pdf_path)
    res = {}
    for k, v in r.named_destinations.items():
        res[k.lstrip("/")] = r.get_destination_page_number(v) + 1
    return res, len(r.pages)


def write_credits(photos):
    """img/CREDITS.md — из img/photos.yaml (атрибуция для CC BY / BY-SA)."""
    L = ["# Иллюстрации книги «Кухня Махапрабху» — авторы и лицензии", "",
         "Файл создаётся `build_book.py` из `img/photos.yaml`. Изображения из `material-culture/img/` "
         "используются по лицензиям, указанным в карточках картотеки.", "",
         "| Файл | Где в книге | Что изображено | Автор | Лицензия | Источник |", "|---|---|---|---|---|---|"]
    for p in photos:
        where = p.get("recipe") or ("глава " + p["chapter"] if p.get("chapter") else p.get("place", ""))
        cap = p.get("caption", {}).get("ru", "")
        if p.get("warn"):
            cap += " (⚠ " + p["warn"]["ru"] + ")"
        lic = p.get("license", "")
        if p.get("license_url"):
            lic = f"[{lic}]({p['license_url']})"
        L.append(f"| `{p['file']}` | {where} | {cap} | {p.get('author', '')} | {lic} | <{p.get('url', '')}> |")
    open(os.path.join(BOOK, "img", "CREDITS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["ru", "en"], action="append")
    ap.add_argument("--no-pdf", action="store_true")
    a = ap.parse_args()
    langs = a.lang or ["ru", "en"]
    recipes = yaml.safe_load(open(os.path.join(RECIPES, "recipes.yaml"), encoding="utf-8"))
    cards = load_cards()
    for r in recipes:
        if r["card"] not in cards:
            print("  ! card missing:", r["card"], file=sys.stderr)
    photos = load_photos()
    for p in photos:
        f = os.path.join(REPO, p["file"]) if p["file"].startswith("material-culture/") else os.path.join(BOOK, "img", p["file"])
        if not os.path.exists(f):
            sys.exit(f"нет файла фото: {f}")
    write_credits(photos)
    for L in langs:
        out = os.path.join(BOOK, BOOK_NAME[L] + ".html")
        open(out, "w", encoding="utf-8").write(build_html(L, recipes, cards, photos, {}))
        print("HTML:", os.path.relpath(out, REPO))
        if a.no_pdf:
            continue
        pdf = os.path.join(BOOK, BOOK_NAME[L] + ".pdf")
        # проход 1 — узнаём страницы; проход 2 — с номерами страниц
        tmp = tempfile.mkdtemp()
        tmp_pdf = os.path.join(tmp, "pass1.pdf")
        tight = {}
        ids = [r["id"] for r in recipes]
        for _ in range(5):
            render_pdf(out, tmp_pdf, tight)
            spill = [i for i in short_spills(tmp_pdf, ids) if tight.get(i, 0) < 4]
            if not spill:
                break
            for i in spill:
                tight[i] = tight.get(i, 0) + 1
            print("  ужимаю:", ", ".join(f"{i}:{tight[i]}" for i in spill))
        pages, n1 = pdf_pages(tmp_pdf)
        open(out, "w", encoding="utf-8").write(build_html(L, recipes, cards, photos, pages))
        render_pdf(out, pdf, tight)
        pages2, n2 = pdf_pages(pdf)
        bad = [k for k in pages if pages2.get(k) != pages[k]]
        if bad:
            print("  ! страницы сдвинулись после второго прохода:", bad[:5], file=sys.stderr)
        shutil.rmtree(tmp, ignore_errors=True)
        print(f"PDF: {os.path.relpath(pdf, REPO)} — {n2} стр., {os.path.getsize(pdf) / 1e6:.1f} МБ")


if __name__ == "__main__":
    main()
