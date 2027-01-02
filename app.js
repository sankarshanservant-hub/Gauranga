/* Лента эпизодов и лил, окно чтения. Данные — data/timeline.json и data/verses/*.json (site/tools/build_data.py). */
(function () {
  'use strict';
  // новое поведение (vendor/hk-feel, «Было · Стало»; прежнее — ?feel=old): свиток сворачивается так же, как разворачивался,
  // «назад» сворачивает свиток, музыка — только по кнопке ♪
  function FEEL() { return !!(window.HKFeel && window.HKFeel.on()); }
  function REDUCED() { return matchMedia('(prefers-reduced-motion: reduce)').matches; }
  function readerPush() { if (FEEL() && !(history.state && history.state.glReader)) history.pushState(Object.assign({}, history.state, { glReader: 1 }), '', location.href); }

  const T = {
    ru: {
      title: 'Гаура-лила', subtitle: 'Лилы Шри Чайтаньи Махапрабху по писаниям',
      jumpLabel: 'Перейти к лиле', ribbon: 'Лента лил',
      hint: 'Листайте ленту. Нажмите на эпизод, чтобы раскрыть его лилы, а на название лилы — чтобы увидеть писания.',
      legend: 'Достоверность источника:', authA: 'канонический', authB: 'принятый традицией', authC: 'с оговорками', authD: 'сомнительный',
      layers: { orig: 'Оригинал', translit: 'Транслитерация', wbw: 'Пословный', text: 'Перевод', notes: 'Примечания' },
      wbw: 'пословно', before: 'до явления', atBirth: 'при рождении',
      yearsOld: (a, b) => a === b ? `${a} ${plural(a, 'год', 'года', 'лет')}` : `${a}–${b} ${plural(b, 'год', 'года', 'лет')}`,
      approx: '≈', yr: ' г.', sources: n => `${n} ${plural(n, 'писание', 'писания', 'писаний')}`,
      lilas: n => `${n} ${plural(n, 'лила', 'лилы', 'лил')}`,
      open: 'раскрыть', fold: 'свернуть',
      noEn: '', enExt: 'Английский перевод (Бхумипати Дас, wisdomlib.org) ↗', close: 'Закрыть', illus: 'Иллюстрация готовится', prev: 'Назад', next: 'Вперёд',
      passages: n => `${n} ${plural(n, 'отрывок', 'отрывка', 'отрывков')}`, loading: 'Загружаю стихи…', failed: 'Не удалось загрузить стихи. Обновите страницу.',
      people: 'Участники лилы', peopleEp: 'Участники эпизода', bio: 'Кратко',
      draft: 'Временный текст — будет заменён описанием из выбранных источников.', noBio: 'Описание готовится.',
      ggd: '«Гаура-ганоддеша-дипика» Кави Карнапуры — кем был прежде', ggdOnlyRu: '',
      of: (i, n) => `${i} из ${n}`,
      tabLilas: 'Лилы', tabMap: 'Карта', tabPeople: 'Спутники', tabLib: 'Писания', tabWorld: 'Мир', share: 'Поделиться ссылкой', shared: 'Ссылка на это место скопирована', tabGame: 'Игра', around: 'Что вокруг', aroundT: 'Что вокруг этой лилы', back: '‹ Назад', hintWorld: 'Мир, в котором шли лилы: дома, дороги, праздники, люди. Любое подчёркнутое слово открывается.',
      gameKicker: 'Игра по Гаура-лиле · пробная глава', gameTitle: 'Незримый гость', gamePlay: 'Играть ▸', gameLila: 'Эта лила в писаниях', gameBack: '‹ К описанию', gameOut: 'В отдельной вкладке ↗',
      gameLead: 'Вы — молодой гандхарва, небесный музыкант. Вам позволили незримо спуститься в глиняный двор Джаганнатхи Мишры в Навадвипе около 1490 года и увидеть, как маленький Нимай трижды съедает подношение странствующего брахмана — и в третий раз, ночью, являет ему Свой восьмирукий облик («Шри Чайтанья-бхагавата», Ади 5).',
      gamePoints: ['Реплики — словами писания — вы листаете щелчком, в своём темпе; когда лила ждёт, на земле горит золотой круг: подойдите к нему или нажмите «Дальше ▸»', 'Предметы быта той эпохи — с карточками «Как это было» из исторической базы', 'Кухня и комнаты — изнутри; день, сумерки и ночь; небесное зрение — Нидра-деви и Читрасена', 'Тихая музыка в раге по времени суток и звуки бенгальской природы'],
      gameNote: 'Работает на компьютере и телефоне (сама игра — на harekrishna.info). Лучше всего — на большом экране со звуком. Пробная глава: дальше — новые лилы по порядку.',
      hintGame: 'Реплики — щелчком, дальше — золотой круг или «Дальше ▸». На весь экран — «В отдельной вкладке».',
      libToc: 'Оглавление', libAll: '← Все писания', libTitle: 'Писания', libIntro: 'Все наши переводы — целиком, по главам. Выберите писание слева.',
      libChapters: n => `${n} ${plural(n, 'глава', 'главы', 'глав')}`, libEn: '', libNoEn: '', libStart: 'Читать с начала',
      libRuOnly: '', libAbout: 'О писании', libFacts: 'Кратко', toBio: 'Жизнеописание', portrait: 'Портрет', toLilas: n => `Лилы · ${n}`, readChapter: 'Читать главу целиком →', hintLib: 'Выберите писание и главу. Кнопки над текстом включают оригинал, транслитерацию, пословный перевод и примечания.',
      article: 'Жизнеописание', loadingArticle: 'Загружаю жизнеописание…', withArticle: 'Только с жизнеописанием',
      appearance: 'Явление', disappearance: 'Уход', hasArticle: 'жизнеописание',
      mapNote: 'Святыни — по таблице раздела «Путешествие» (Holy Spots и исследование миссии); пунктир — точка ещё не сверена.',
      regions: { india: 'Вся Индия', gauda: 'Бенгалия', navadvipa: 'Навадвипа', kshetra: 'Орисса', puri: 'Пури', vraja: 'Врадж', south: 'Юг' },
      mapLayers: 'Слои и условные знаки', basePaper: 'Карта', baseSat: 'Спутник', lgExact: 'выверено', lgApprox: 'приблизительно', lgUnver: 'не сверено', mapSearch: 'Найти место…', hsLayer: 'Святые места сегодня',
      hsNote: 'святое место (раздел «Путешествие»)', hsOpen: 'На сайте «Путешествие»', showOnMap: 'Показать на карте',
      unverifiedNote: 'Точка взята из OpenStreetMap и ещё не сверена со старыми картами и писаниями — может быть неточной.',
      mapFail: 'Карта не загрузилась. Проверьте подключение к интернету.',
      amsLayer: 'Топокарта 1955 г. (лист «Бурдван»)', peopleTitle: 'Спутники и участники лил', search: 'Поиск',
      searchPh: 'Поиск по имени', place: 'Место лил', allLilas: n => `Лилы · ${n}`, allPlaces: n => `Места · ${n}`,
      onMap: 'Места на карте', openPerson: 'Все лилы и места спутника →', noPlaces: 'Мест с координатами пока нет.',
      geoStatus: { exact: 'точка выверена', tradition: 'место по традиции', approx: 'приблизительно', unverified: 'координата предварительная, не сверена' },
      within: 'Святые места внутри', focus: n => `Места: ${n}`, clear: 'Показать все места',
      sections: { 'Семья': 'Семья Господа', 'Спутники': 'Спутники', 'Ачарьи-предшественники': 'Ачарьи-предшественники', 'Ачарьи-преемники': 'Ачарьи-преемники', 'Небожители и мудрецы': 'Небожители и мудрецы', 'Господь и Его формы': 'Божества и формы Господа' },
      hintMap: 'Нажмите на место, чтобы увидеть его лилы. Колесо или щипок — масштаб.',
      hintPeople: 'Нажмите на имя, чтобы увидеть лилы спутника и его места на карте.',
    },
    en: {
      title: 'Gaura-lila', subtitle: 'Pastimes of Sri Chaitanya Mahaprabhu in the scriptures',
      jumpLabel: 'Go to a pastime', ribbon: 'Timeline of pastimes',
      hint: 'Swipe the scroll. Tap an episode to unfold its pastimes, and a pastime’s name to see the scriptures.',
      legend: 'Source reliability:', authA: 'canonical', authB: 'accepted by tradition', authC: 'with reservations', authD: 'doubtful',
      layers: { orig: 'Original', translit: 'Transliteration', wbw: 'Word for word', text: 'Translation', notes: 'Notes' },
      wbw: 'word for word', before: 'before the advent', atBirth: 'at birth',
      yearsOld: (a, b) => a === b ? `age ${a}` : `age ${a}–${b}`,
      approx: 'c.', yr: ' CE', sources: n => `${n} scripture${n === 1 ? '' : 's'}`,
      lilas: n => `${n} pastime${n === 1 ? '' : 's'}`,
      open: 'unfold', fold: 'fold',
      noEn: 'No English translation yet — shown in Russian.', enExt: 'Read in English (tr. Bhumipati Dasa, wisdomlib.org) ↗', close: 'Close', illus: 'Illustration in preparation', prev: 'Back', next: 'Forward',
      passages: n => `${n} passage${n === 1 ? '' : 's'}`, loading: 'Loading verses…', failed: 'Could not load the verses. Please reload the page.',
      people: 'Participants', peopleEp: 'Participants of the episode', bio: 'In brief',
      draft: 'Provisional text — to be replaced with descriptions from the chosen sources.', noBio: 'Description in preparation.',
      ggd: 'Gaura-ganoddesha-dipika of Kavi Karnapura — who they were before', ggdOnlyRu: 'Translated into Russian only so far.',
      of: (i, n) => `${i} of ${n}`,
      tabLilas: 'Pastimes', tabMap: 'Map', tabPeople: 'Associates', tabLib: 'Scriptures', tabWorld: 'World', share: 'Share a link', shared: 'Link to this place copied', tabGame: 'Game', around: 'Around it', aroundT: 'Around this pastime', back: '‹ Back', hintWorld: 'The world where the pastimes took place: houses, roads, festivals, people. Every underlined word opens.',
      gameKicker: 'A game of Gaura-lila · trial chapter', gameTitle: 'The Unseen Guest', gamePlay: 'Play ▸', gameLila: 'This pastime in the scriptures', gameBack: '‹ Back to the description', gameOut: 'Open in a new tab ↗',
      gameLead: 'You are a young gandharva, a celestial musician, allowed to descend unseen into the clay courtyard of Jagannatha Mishra in Navadvipa around 1490 and to witness how little Nimai three times eats the offering of a wandering brahmana — and the third time, at night, reveals to him His eight-armed form (Sri Chaitanya-bhagavata, Adi 5).',
      gamePoints: ['You turn the lines — in the words of the scripture — with a click, at your own pace; when the pastime is waiting, a golden circle glows on the ground: walk to it or press “Continue ▸”', 'Objects of daily life of the period — with “How it was” cards from our historical base', 'The kitchen and rooms from inside; day, dusk and night; celestial vision — Nidra Devi and Chitrasena', 'Quiet music in the raga of the hour and the sounds of Bengal'],
      gameNote: 'Works on computers and phones (the game itself lives on harekrishna.info). Best on a large screen with sound. A trial chapter: more pastimes will follow in order.',
      hintGame: 'Click to turn the lines; to go on — the golden circle or “Continue ▸”. Full screen — “Open in a new tab”.',
      libToc: 'Contents', libAll: '← All scriptures', libTitle: 'Scriptures', libIntro: 'All our translations, complete, chapter by chapter. Choose a scripture on the left.',
      libChapters: n => `${n} chapter${n === 1 ? '' : 's'}`, libEn: 'EN', libNoEn: 'Russian only so far', libStart: 'Start reading',
      libRuOnly: 'No English translation yet — shown in Russian.', libAbout: 'About the scripture', libFacts: 'In brief', toBio: 'Life', portrait: 'Portrait', toLilas: n => `Pastimes · ${n}`, readChapter: 'Read the whole chapter →', hintLib: 'Choose a scripture and a chapter. The buttons above the text turn on the original, transliteration, word-for-word and notes.',
      article: 'Life', loadingArticle: 'Loading the life…', withArticle: 'Only with a full life',
      appearance: 'Appearance', disappearance: 'Departure', hasArticle: 'life',
      mapNote: 'Holy places — from the table of the “Travel” section (Holy Spots and the mission’s research); dashed — not yet checked.',
      regions: { india: 'All India', gauda: 'Bengal', navadvipa: 'Navadvipa', kshetra: 'Orissa', puri: 'Puri', vraja: 'Vraja', south: 'South' },
      mapLayers: 'Layers and legend', basePaper: 'Map', baseSat: 'Satellite', lgExact: 'verified', lgApprox: 'approximate', lgUnver: 'not checked', mapSearch: 'Find a place…', hsLayer: 'Holy places today',
      hsNote: 'holy place (“Travel” section)', hsOpen: 'On the “Travel” site', showOnMap: 'Show on the map',
      unverifiedNote: 'This point comes from OpenStreetMap and has not yet been checked against old maps and the scriptures — it may be inaccurate.',
      mapFail: 'The map failed to load. Please check your internet connection.',
      amsLayer: 'Topographic map, 1955 (sheet “Burdwan”)', peopleTitle: 'Associates and participants of the pastimes', search: 'Search',
      searchPh: 'Search by name', place: 'Place of pastimes', allLilas: n => `Pastimes · ${n}`, allPlaces: n => `Places · ${n}`,
      onMap: 'Places on the map', openPerson: 'All pastimes and places →', noPlaces: 'No places with coordinates yet.',
      geoStatus: { exact: 'point verified', tradition: 'place according to tradition', approx: 'approximate', unverified: 'provisional coordinate, not yet checked' },
      within: 'Holy places within', focus: n => `Places: ${n}`, clear: 'Show all places',
      sections: { 'Семья': 'The Lord’s family', 'Спутники': 'Associates', 'Ачарьи-предшественники': 'Earlier acharyas', 'Ачарьи-преемники': 'Acharyas of the succession', 'Небожители и мудрецы': 'Celestials and sages', 'Господь и Его формы': 'Deities and forms of the Lord' },
      hintMap: 'Tap a place to see its pastimes. Wheel or pinch to zoom.',
      hintPeople: 'Tap a name to see the associate’s pastimes and places on the map.',
    },
  };
  function plural(n, one, few, many) {
    return n % 10 === 1 && n % 100 !== 11 ? one : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? few : many;
  }

  // Иллюстрации: id лилы или эпизода → файл (PNG/WebP с прозрачным фоном). Пока пусто — везде заглушки.
  const IMAGES = {
    'ev-gaura-appearance': 'assets/img/ev-gaura-appearance.webp',
  };
  const LAYERS = ['orig', 'translit', 'wbw', 'text', 'notes'];
  const ORN = '<svg class="orn-line" viewBox="0 0 200 10" aria-hidden="true"><path d="M0 5h86M114 5h86" stroke="currentColor" stroke-width=".8"/><path d="M100 1l4 4-4 4-4-4z" fill="currentColor"/></svg>';
  const LOTUS = '<svg class="ph" viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"><circle cx="50" cy="50" r="46" stroke-dasharray="2 4"/><path d="M50 22c8 10 10 22 0 40-10-18-8-30 0-40Z"/><path d="M50 62c5-14 16-22 30-22-3 14-14 23-30 22Z"/><path d="M50 62C34 63 23 54 20 40c14 0 25 8 30 22Z"/><path d="M28 70h44M34 76h32"/></g></svg>';
  const PETALS = Array.from({ length: 16 }, (_, i) => `<path transform="rotate(${i * 22.5} 60 60)" d="M60 4c3 4 3 7 0 10-3-3-3-6 0-10Z" stroke-width=".8"/>`).join('');
  const MEDALLION = n => `<svg class="ph ph--ep" viewBox="0 0 120 120" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-linecap="round"><circle cx="60" cy="60" r="56" stroke-width="1.4"/><circle cx="60" cy="60" r="50" stroke-width=".7" stroke-dasharray="1.5 3.5"/>${PETALS}<path d="M60 30c8 9 10 20 0 36-10-16-8-27 0-36Z" stroke-width="1.2"/><path d="M60 66c5-12 15-19 27-19-3 12-13 20-27 19Z" stroke-width="1.2"/><path d="M60 66c-14 1-24-7-27-19 12 0 22 7 27 19Z" stroke-width="1.2"/><path d="M42 73h36" stroke-width="1.2"/></g><text x="60" y="92" text-anchor="middle" fill="currentColor" font-size="13" font-family="Cormorant Garamond, Georgia, serif" font-weight="600" letter-spacing="1.5">${n}</text></svg>`;

  const S = { data: null, lang: 'ru', layers: { orig: true, translit: false, wbw: false, text: true, notes: false }, ep: null, open: null, reader: null, chunks: {} };
  try {
    const saved = JSON.parse(localStorage.getItem('gl-prefs') || 'null');
    if (saved) { if (saved.lang) S.lang = saved.lang; if (saved.layers) Object.assign(S.layers, saved.layers); }
  } catch (e) { /* хранилище недоступно */ }
  // ?lang=en|ru — язык задан снаружи: рамка harekrishna.info (/en/apps/gaura-lila/ → ?lang=en) или ссылка; запоминается
  try { const q = new URLSearchParams(location.search).get('lang'); if (q === 'en' || q === 'ru') { S.lang = q; savePrefs(); } } catch (e) { /* ничего */ }
  function savePrefs() { try { localStorage.setItem('gl-prefs', JSON.stringify({ lang: S.lang, layers: S.layers })); } catch (e) { /* ничего */ } }

  const $ = id => document.getElementById(id);
  const ribbon = $('ribbon'), track = $('track'), jump = $('jump'), mbooks = $('mbooks');
  const t = () => T[S.lang];
  const L = (o, k) => (S.lang === 'en' && o[k + '_en']) || o[k];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const findEv = id => { for (const ep of S.data.episodes) { const ev = ep.events.find(e => e.id === id); if (ev) return [ep, ev]; } return [null, null]; };
  const findEp = id => S.data.episodes.find(e => e.id === id);
  const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

  function when(o) {
    const y = o.years, a = o.age, tt = t();
    const ys = y ? (y[0] === y[1] ? `${y[0]}` : `${y[0]}–${y[1]}`) : '';
    const approx = o.date_conf === 'оценка' ? tt.approx + ' ' : '';
    let age = '';
    if (o.before) age = tt.before;
    else if (a && a[1] === 0) age = tt.atBirth;
    else if (a) age = tt.yearsOld(a[0], a[1]);
    else if (y) { const a0 = Math.max(0, y[0] - 1486), a1 = Math.max(0, y[1] - 1486); age = a1 === 0 ? tt.atBirth : tt.yearsOld(a0, a1); }
    return [age, ys && approx + ys + tt.yr].filter(Boolean).join(' · ');
  }

  /* ——— лента ——— */
  function fig(id, ph) {
    const img = IMAGES[id];
    return img ? `<img src="${img}" alt="" draggable="false">` : ph + `<span class="sr">${t().illus}</span>`;
  }
  function peopleBtn(kind, o) {
    const n = (o.persons || []).length;
    return n ? `<button type="button" class="people-btn" data-people="${kind}:${o.id}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.2"/><circle cx="16.5" cy="9" r="2.6"/><path d="M3.5 19c.6-3.4 2.8-5.3 5.5-5.3s4.9 1.9 5.5 5.3M14 14.2c.8-.5 1.6-.7 2.5-.7 2.2 0 3.8 1.5 4.3 4.5"/></svg>${kind === 'ep' ? t().peopleEp : t().people} · ${n}</button>` : '';
  }
  // «Что вокруг»: быт, история и статьи к лиле — раздел «Мир» (world.js, data/world/links.json)
  function aroundBtn(ev) {
    const n = GLWorld.count(S.wlinks, ev.id);
    return n ? `<button type="button" class="people-btn around-btn" data-around="${ev.id}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11.5 12 5l8.5 6.5M6 10v9h12v-9M10 19v-5h4v5"/></svg>${t().around} · ${n}</button>` : '';
  }
  function booksHtml(ev) {
    const pb = peopleBtn('ev', ev), ab = aroundBtn(ev);
    return (pb ? `<li>${pb}</li>` : '') + (ab ? `<li>${ab}</li>` : '') + ev.sources.map(s => `<li><button type="button" class="book" data-ev="${ev.id}" data-src="${s.id}"><b class="auth auth--${s.authority}" title="${s.authority}">${s.authority}</b><span class="book__t">${esc(L(s, 'title'))}</span><span class="book__author">${esc(L(s, 'author'))}</span></button></li>`).join('');
  }
  function lilaCard(ev) {
    const on = S.open === ev.id, tt = t();
    return `<div class="card${on ? ' is-open' : ''}" id="card-${ev.id}" data-ev="${ev.id}">
      <figure class="card__fig">${fig(ev.id, LOTUS)}</figure>
      <div class="card__cap"><button type="button" class="card__name" aria-expanded="${on}">${esc(L(ev, 'title'))}</button>
      <p class="card__when">${when(ev)}</p><p class="card__count">${tt.sources(ev.sources.length)}</p></div>
      <ul class="books">${on ? booksHtml(ev) : ''}</ul></div>`;
  }
  function roman(n) {
    return [['X', 10], ['IX', 9], ['V', 5], ['IV', 4], ['I', 1]].reduce((s, [r, v]) => { while (n >= v) { s += r; n -= v; } return s; }, '');
  }
  function renderRibbon() {
    const tt = t();
    let h = '<div class="cap cap--start" aria-hidden="true"></div><div class="paper">';
    S.data.episodes.forEach((ep, i) => {
      const on = S.ep === ep.id;
      h += `<div class="episode${on ? ' is-open' : ''}" id="card-${ep.id}" data-ep="${ep.id}">
        <figure class="card__fig">${fig(ep.id, MEDALLION(roman(i + 1)))}</figure>
        <div class="card__cap"><button type="button" class="episode__name" aria-expanded="${on}">${esc(L(ep, 'title'))}</button>
        <p class="card__when">${when(ep)}</p>
        <p class="episode__more">${tt.lilas(ep.events.length)} · <span>${on ? tt.fold : tt.open}</span></p>
        ${on ? peopleBtn('ep', ep) : ''}</div></div>`;
      if (on) h += `<div class="chapter" role="group" aria-label="${esc(L(ep, 'title'))}">${ep.events.map(lilaCard).join('')}</div>`;
    });
    h += '</div><div class="cap cap--end" aria-hidden="true"></div>';
    track.innerHTML = h;
    renderMobileBooks();
    jump.innerHTML = `<option value="" disabled>${tt.jumpLabel}…</option>` + S.data.episodes.map(ep => `<optgroup label="${esc(L(ep, 'title'))}">` + ep.events.map(e => `<option value="${e.id}">${esc(L(e, 'title'))}</option>`).join('') + '</optgroup>').join('');
    jump.value = S.open || '';
  }
  // телефон, новое поведение (vendor/hk-feel; прежнее — ?feel=old): раскрытая лила — своя страница во весь экран.
  // Выбор владельца 18.11.2026 из прототипа «Детенты · Страница · Полка»: большая картинка, название, писания крупными строками.
  // «‹ Лилы», смахивание вниз или «назад» (жест, кнопка браузера) — к ленте, лила сворачивается. Свиток открывается поверх.
  const phone = () => matchMedia('(max-width: 700px)').matches;
  const sheetMode = () => FEEL() && phone();
  let lp = null;
  function lpFill(ev) {
    const tt = t();
    lp.el.innerHTML = `<div class="lpage__scroll"><figure class="lpage__hero">${fig(ev.id, LOTUS)}</figure>
      <div class="lpage__head"><p class="lpage__k">${S.lang === 'en' ? 'Lila' : 'Лила'}</p><h2>${esc(L(ev, 'title'))}</h2><p>${esc(when(ev))}</p></div>
      <div class="lpage__sec"><h3>${esc(tt.sources(ev.sources.length))}</h3><ul class="lpage__list">${booksHtml(ev)}</ul></div></div>
      <header class="lpage__bar"><button type="button" class="lpage__back" aria-label="${S.lang === 'en' ? 'Back to the ribbon' : 'Назад к ленте'}">‹ ${S.lang === 'en' ? 'Lilas' : 'Лилы'}</button><b>${esc(L(ev, 'title'))}</b><button type="button" class="lpage__back lpage__share" data-share aria-label="${tt.share}">${document.querySelector('.corner [data-share]').innerHTML}</button></header>`;
    const sc = lp.el.querySelector('.lpage__scroll'), bar = lp.el.querySelector('.lpage__bar'), hero = lp.el.querySelector('.lpage__hero');
    sc.addEventListener('scroll', () => {
      const y = sc.scrollTop;
      bar.classList.toggle('is-solid', y > hero.offsetHeight - 70);
      if (!reduced()) hero.style.transform = `translate3d(0,${(y * 0.35).toFixed(1)}px,0)`;  // картинка уходит медленнее текста
    }, { passive: true });
    lp.el.setAttribute('aria-label', L(ev, 'title'));
    markCurrentBook();
  }
  function lpClose() {
    if (!lp || !lp.ctl.open) return;
    if (history.state && history.state.glLila) { history.back(); return; }  // закроет popstate
    lp.ctl.hide();
  }
  window.addEventListener('popstate', (e) => { if (lp && lp.ctl.open && !(e.state && e.state.glLila)) lp.ctl.hide(); });
  function lilaPage(ev) {
    if (lp) { lpFill(ev); if (!lp.ctl.open) lp.ctl.show(); return; }
    const el = document.createElement('section');
    el.className = 'lpage'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true');
    document.body.appendChild(el);
    const ctl = window.HKFeel.sheet({ el, size: () => innerHeight, threshold: 0.28, scroller: () => el.querySelector('.lpage__scroll'), skip: '.lpage__back',
      onClosed: () => {
        if (ctl.open) return;
        el.remove(); lp = null; document.body.classList.remove('lp-open');
        if (history.state && history.state.glLila) history.back();  // смахнули — убрать и запись в истории
        if (S.open) openLila(S.open);
      } });
    el.addEventListener('click', (e) => {
      const tg = e.target instanceof Element ? e.target : null; if (!tg) return;
      if (tg.closest('[data-share]')) return;
      if (tg.closest('.lpage__back')) { lpClose(); return; }
      const ab = tg.closest('[data-around]'); if (ab) { openAround(ab.dataset.around); return; }
      const pb = tg.closest('.people-btn'); if (pb) { openPeople(pb.dataset.people); return; }
      const b = tg.closest('.book'); if (b) openReader(b.dataset.ev, b.dataset.src);
    });
    lp = { el, ctl };
    lpFill(ev);
    document.body.classList.add('lp-open');
    if (!(history.state && history.state.glLila)) history.pushState(Object.assign({}, history.state, { glLila: 1 }), '', location.href);
    ctl.show();
  }
  function renderMobileBooks() {
    const [, ev] = S.open ? findEv(S.open) : [null, null];
    if (!sheetMode()) { mbooks.innerHTML = ev ? booksHtml(ev) : ''; markCurrentBook(); return; }
    mbooks.innerHTML = '';
    if (ev) lilaPage(ev); else if (lp) lpClose();
  }

  function xOf(el) { return el.getBoundingClientRect().left - ribbon.getBoundingClientRect().left + ribbon.scrollLeft; }
  function centerOn(id, smooth) {
    const card = $('card-' + id);
    if (!card) return;
    ribbon.scrollTo({ left: xOf(card) + card.offsetWidth / 2 - ribbon.clientWidth / 2, behavior: smooth && !reduced() ? 'smooth' : 'auto' });
  }
  function keepPlace(id, fn) { // перерисовать, не сдвинув элемент id на экране
    const before = id && $('card-' + id), x0 = before ? before.getBoundingClientRect().left : null;
    fn();
    const after = id && $('card-' + id);
    if (after && x0 !== null) ribbon.scrollLeft += after.getBoundingClientRect().left - x0;
  }

  function toggleEpisode(id) {
    const opening = S.ep !== id;
    keepPlace(id, () => { S.ep = opening ? id : null; S.open = null; renderRibbon(); });
    if (S.reader) closeReader();
    history.replaceState(null, '', '#' + id);
    if (opening) {
      const first = $('card-' + findEp(id).events[0].id), ep = $('card-' + id);
      ribbon.scrollTo({ left: xOf(ep) - 24, behavior: reduced() ? 'auto' : 'smooth' });
      if (first) first.querySelector('.card__name').focus({ preventScroll: true });
    }
    updateCenter();
  }
  function openLila(id, smooth = true, force = false) {
    const [ep] = findEv(id);
    if (!ep) return;
    S.open = (S.open === id && !force) ? null : id;
    if (S.ep !== ep.id) { S.ep = ep.id; renderRibbon(); }
    else {
      document.querySelectorAll('.card').forEach(c => {
        const on = c.dataset.ev === S.open;
        c.classList.toggle('is-open', on);
        c.querySelector('.card__name').setAttribute('aria-expanded', on);
        c.querySelector('.books').innerHTML = on ? booksHtml(findEv(c.dataset.ev)[1]) : '';
      });
      renderMobileBooks();
    }
    if (S.open) { jump.value = S.open; history.replaceState(history.state, '', '#' + S.open); }  // состояние не теряем: в нём отметка страницы лилы (glLila)
    setTimeout(() => S.open && centerOn(S.open, smooth), reduced() ? 0 : 470);
  }

  function updateCenter() {
    const mid = ribbon.getBoundingClientRect().left + ribbon.clientWidth / 2;
    let best = null, bd = Infinity;
    document.querySelectorAll('.card, .episode').forEach(c => {
      const r = c.getBoundingClientRect(), d = Math.abs(r.left + r.width / 2 - mid);
      if (d < bd) { bd = d; best = c; }
    });
    document.querySelectorAll('.is-center').forEach(c => c !== best && c.classList.remove('is-center'));
    if (best) best.classList.add('is-center');
  }

  // перетаскивание мышью; на сенсорных экранах — родная прокрутка
  let drag = null, justDragged = false;
  ribbon.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    drag = { x: e.clientX, left: ribbon.scrollLeft, moved: false };
  });
  window.addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    if (!drag.moved && Math.abs(dx) > 5) { drag.moved = true; ribbon.classList.add('is-drag'); }
    if (drag.moved) ribbon.scrollLeft = drag.left - dx;
  });
  window.addEventListener('pointerup', () => {
    if (drag && drag.moved) { ribbon.classList.remove('is-drag'); justDragged = true; setTimeout(() => { justDragged = false; }, 0); }
    drag = null;
  });
  ribbon.addEventListener('click', e => {
    if (justDragged) { e.preventDefault(); e.stopPropagation(); return; }
    const abtn = e.target.closest('[data-around]'); if (abtn) { openAround(abtn.dataset.around); return; }
    const pbtn = e.target.closest('.people-btn');
    if (pbtn) { openPeople(pbtn.dataset.people); return; }
    const book = e.target.closest('.book');
    if (book) { openReader(book.dataset.ev, book.dataset.src); return; }
    const name = e.target.closest('.card__name');
    if (name) { openLila(name.closest('.card').dataset.ev); return; }
    const ep = e.target.closest('.episode');
    if (ep) toggleEpisode(ep.dataset.ep);
  }, true);
  ribbon.addEventListener('wheel', e => {
    if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && !e.target.closest('.books')) { ribbon.scrollLeft += e.deltaY; e.preventDefault(); }
  }, { passive: false });
  let raf = 0;
  ribbon.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(updateCenter); });
  ribbon.addEventListener('keydown', e => {
    if (e.target !== ribbon) return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { step(e.key === 'ArrowRight' ? 1 : -1); e.preventDefault(); }
  });
  function step(dir) {
    const items = [...document.querySelectorAll('.card, .episode')];
    let i = Math.max(0, items.indexOf(document.querySelector('.is-center')));
    i = Math.max(0, Math.min(items.length - 1, i + dir));
    centerOn(items[i].dataset.ev || items[i].dataset.ep, true);
  }
  $('prev').addEventListener('click', () => step(-1));
  $('next').addEventListener('click', () => step(1));
  jump.addEventListener('change', () => openLila(jump.value, true, true));
  mbooks.addEventListener('click', e => {
    const ab = e.target.closest('[data-around]'); if (ab) { openAround(ab.dataset.around); return; }
    const pb = e.target.closest('.people-btn'); if (pb) { openPeople(pb.dataset.people); return; }
    const b = e.target.closest('.book'); if (b) openReader(b.dataset.ev, b.dataset.src);
  });

  /* ——— окно чтения ——— */
  function loadChunk(name) {
    if (!S.chunks[name]) {
      S.chunks[name] = fetch(`data/verses/${name}.json?v=6755159a3-1798883289`)
        .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(err => { delete S.chunks[name]; throw err; });
    }
    return S.chunks[name];
  }
  function verses(p) {
    if (S.lang === 'en' && p.verses_en && p.verses_en.length) return { list: p.verses_en, fallback: false };
    return { list: p.verses, fallback: S.lang === 'en' };
  }
  function present(passages, layer) {
    return passages.some(p => verses(p).list.some(v => v[layer] && (layer !== 'notes' || v.notes.length)));
  }

  function openReader(evId, srcId) {
    const same = S.reader && S.reader.mode === 'books' && S.reader.ev === evId;
    S.reader = { mode: 'books', ev: evId, src: srcId, all: same ? S.reader.all : null };
    $('reader').hidden = false; document.body.classList.add('is-reading'); readerPush();
    renderReader(); $('r-body').scrollTop = 0;
    markCurrentBook();
    $('r-close').focus({ preventScroll: true });
    if (same && S.reader.all) return;
    const [, ev] = findEv(evId);
    loadChunk(ev.chunk).then(d => {
      if (!S.reader || S.reader.ev !== evId) return;
      S.reader.all = d[evId] || {};
      renderReader(); $('r-body').scrollTop = 0;
    }).catch(() => { if (S.reader && S.reader.ev === evId) $('r-body').innerHTML = `<p class="scroll__msg">${t().failed}</p>`; });
  }
  // свиток: «назад» (жест, кнопка) сворачивает его, а не уводит со страницы; сворачивается тем же путём, что разворачивался
  window.addEventListener('popstate', (e) => { if (S.reader && !(e.state && e.state.glReader)) closeReaderAnim(); });
  function closeReader() {
    if (FEEL() && history.state && history.state.glReader) { history.back(); return; }  // закроет popstate
    closeReaderAnim();
  }
  let rollTok = 0;
  function closeReaderAnim() {
    const sc = document.querySelector('#reader .scroll');
    if (!FEEL() || REDUCED() || !sc || $('reader').hidden) { closeReaderNow(); return; }
    const tok = ++rollTok, was = S.reader;
    sc.classList.add('rollup');
    setTimeout(() => { sc.classList.remove('rollup'); if (tok === rollTok && S.reader === was) closeReaderNow(); }, 260);
  }
  function closeReaderNow() {
    const r = S.reader;
    $('reader').hidden = true; document.body.classList.remove('is-reading'); S.reader = null; markCurrentBook();
    if (r && r.mode === 'place' && S.tab === 'map') { history.replaceState(null, '', '#map'); drawPlaces(); }
    if (r) { const b = document.querySelector(`.book[data-ev="${r.ev}"][data-src="${r.src}"]`); if (b) b.focus({ preventScroll: true }); }
  }
  function markCurrentBook() {
    const r = S.reader && S.reader.mode === 'books' ? S.reader : null;
    document.querySelectorAll('.book').forEach(b => b.setAttribute('aria-current', !!r && b.dataset.ev === r.ev && b.dataset.src === r.src));
    const pk = S.reader && S.reader.mode === 'people' ? S.reader.key : '';
    document.querySelectorAll('.people-btn').forEach(b => b.setAttribute('aria-current', b.dataset.people === pk));
  }

  /* ——— участники лилы / эпизода: тот же свиток; сверху — кнопки с именами, ниже — описание выбранного ——— */
  function peopleOf(key) {
    const [kind, id] = key.split(':');
    const o = kind === 'ep' ? findEp(id) : findEv(id)[1];
    return { kind, o, list: (o && o.persons) || [] };
  }
  function openPeople(key) {
    const { list } = peopleOf(key);
    if (!list.length) return;
    S.reader = { mode: 'people', key, person: list[0] };
    $('reader').hidden = false; document.body.classList.add('is-reading'); readerPush();
    renderReader(); $('r-body').scrollTop = 0;
    markCurrentBook();
    $('r-close').focus({ preventScroll: true });
  }
  function lifeLine(p) {
    const tt = t(), l = p.life;
    if (!l) return '';
    const part = (k, lab) => {
      const v = l[k]; if (!v) return '';
      const pl = v.place && S.places && S.places[v.place] ? L(S.places[v.place], 'name') : '';
      return `<span><b>${lab}:</b> ${esc([v.date, pl].filter(Boolean).join(' · '))}</span>`;
    };
    return `<p class="person__life">${part('appearance', tt.appearance)}${part('disappearance', tt.disappearance)}</p>`;
  }
  const ARTICLES = {};
  function loadArticle(tag) {
    const p = (S.persons || {})[tag] || {}, lang = S.lang === 'en' && (p.article || []).includes('en') ? 'en' : 'ru';
    const key = tag.slice(1) + '-' + lang;
    if (!ARTICLES[key]) ARTICLES[key] = fetch(`data/parshadas/${key}.json?v=6755159a3-1798883289`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .catch(err => { delete ARTICLES[key]; throw err; });
    return ARTICLES[key];
  }
  function personBody(tag) {
    const tt = t(), p = (S.persons || {})[tag] || {};
    if (p.article) {
      const box = `art-${tag.slice(1)}-${Date.now()}`;
      loadArticle(tag).then(a => { const el = document.getElementById(box); if (el) el.innerHTML = a.html; })
        .catch(() => { const el = document.getElementById(box); if (el) el.innerHTML = `<p class="person__draft">${tt.failed}</p>`; });
      let h = lifeLine(p) + `<div class="article" id="${box}"><p class="person__draft">${tt.loadingArticle}</p></div>`;
      if (p.ggd && p.ggd.length) {
        h += ORN + `<h4 class="person__src">${tt.ggd}</h4>` + (tt.ggdOnlyRu ? `<p class="passage__noen">${tt.ggdOnlyRu}</p>` : '');
        h += p.ggd.map(v => `<p class="verse__text"><span class="verse__n">${esc(v.n)}</span>${v.text}</p>`).join('');
      }
      return h;
    }
    const bio = (S.lang === 'en' && p.bio_en) || p.bio;
    let h = lifeLine(p) + `<h4 class="person__src">${tt.bio}</h4>`;
    h += bio ? bio.map(x => `<p class="verse__text">${x}</p>`).join('') + `<p class="person__draft">${tt.draft}</p>` : `<p class="person__draft">${tt.noBio}</p>`;
    if (p.ggd && p.ggd.length) {
      h += ORN + `<h4 class="person__src">${tt.ggd}</h4>` + (tt.ggdOnlyRu ? `<p class="passage__noen">${tt.ggdOnlyRu}</p>` : '');
      h += p.ggd.map(v => `<p class="verse__text"><span class="verse__n">${esc(v.n)}</span>${v.text}</p>`).join('');
    }
    return h;
  }
  function renderPeople() {
    const tt = t(), { kind, o, list } = peopleOf(S.reader.key);
    const P = S.persons || {};
    const name = tag => (P[tag] ? L(P[tag], 'name') : tag.slice(1));
    const cur = S.reader.person, idx = list.indexOf(cur), p = P[cur] || {};
    $('r-lila').innerHTML = esc(L(o, 'title'));
    $('r-title').textContent = kind === 'ep' ? tt.peopleEp : tt.people;
    $('r-author').textContent = '';
    $('layers').innerHTML = list.map(tag => `<button type="button" data-person="${tag}" aria-pressed="${tag === cur}">${esc(name(tag))}</button>`).join('');
    $('r-body').innerHTML = `<section class="person"><h3 class="person__name">${esc(name(cur))}</h3>` + personBody(cur) +
      `<p class="person__more"><button type="button" class="link-btn" data-open-person="${cur}">${tt.openPerson}</button></p></section>`;
    $('r-ref').textContent = tt.of(idx + 1, list.length);
    $('r-prev').disabled = idx <= 0; $('r-next').disabled = idx >= list.length - 1;
    $('r-prev').dataset.person = idx > 0 ? list[idx - 1] : '';
    $('r-next').dataset.person = idx < list.length - 1 ? list[idx + 1] : '';
  }

  function renderReader() {
    if (!S.reader) return;
    $('reader').classList.toggle('is-people', S.reader.mode === 'people');
    if (S.reader.mode === 'people') return renderPeople();
    if (S.reader.mode === 'person') return renderPerson();
    if (S.reader.mode === 'place') return renderPlace();
    if (S.reader.mode === 'around') return renderAround();
    const [, ev] = findEv(S.reader.ev), tt = t();
    const idx = ev.sources.findIndex(s => s.id === S.reader.src);
    const src = ev.sources[idx];
    const passages = S.reader.all ? S.reader.all[src.id] || [] : null;
    $('r-lila').innerHTML = esc(L(ev, 'title')) + `<span class="scroll__when"> · ${when(ev)}</span>`;
    $('r-title').textContent = L(src, 'title');
    $('r-author').textContent = L(src, 'author');
    $('layers').innerHTML = LAYERS.map(k => {
      const has = passages ? present(passages, k) : k === 'text';
      return `<button type="button" data-layer="${k}" aria-pressed="${has && S.layers[k]}" ${has ? '' : 'disabled'}>${tt.layers[k]}</button>`;
    }).join('');
    $('r-prev').disabled = idx <= 0; $('r-next').disabled = idx >= ev.sources.length - 1;
    $('r-prev').dataset.src = idx > 0 ? ev.sources[idx - 1].id : '';
    $('r-next').dataset.src = idx < ev.sources.length - 1 ? ev.sources[idx + 1].id : '';
    if (!passages) { $('r-body').innerHTML = `<p class="scroll__msg">${tt.loading}</p>`; $('r-ref').textContent = ''; return; }
    const showText = S.layers.text || !LAYERS.some(k => k !== 'text' && S.layers[k] && present(passages, k));
    const multi = passages.length > 1 || src.id === 'padas';
    $('r-body').innerHTML = passages.map(p => {
      const vs = verses(p);
      const head = multi ? `<div class="passage__head"><h3>${esc(p.poet || p.title)}</h3><p>${esc(p.ref)}</p></div>` : '';
      const ext = p.en_link ? `<p class="passage__noen"><a href="${esc(p.en_link)}" target="_blank" rel="noopener">${tt.enExt}</a></p>` : '';
      const note = (vs.fallback && tt.noEn ? `<p class="passage__noen">${tt.noEn}</p>` : '') + ext;
      const body = vs.list.map(v => {
        let h = '';
        if (S.layers.orig && v.orig) h += `<p class="verse__orig" lang="${/[ঀ-৿]/.test(v.orig) ? 'bn' : 'sa'}">${v.orig}</p>`;
        if (S.layers.translit && v.translit) h += `<p class="verse__translit">${v.translit}</p>`;
        if (S.layers.wbw && v.wbw) h += `<p class="verse__wbw" data-label="${tt.wbw}">${v.wbw}</p>`;
        if (showText) h += `<p class="verse__text">${v.n ? `<span class="verse__n">${esc(v.n)}</span>` : ''}${v.text}</p>`;
        if (S.layers.notes && v.notes && v.notes.length) h += `<div class="verse__notes">${v.notes.map(n => `<p>${n}</p>`).join('')}</div>`;
        return h ? `<div class="verse">${h}</div>` : '';
      }).filter(Boolean).join(ORN);
      const loc = LIB.index && p.file && LIB.index.files[p.file];
      const more = loc ? `<p class="passage__more"><button type="button" class="link-btn" data-lib="${loc[0]}|${loc[1]}|${loc[2]}|${esc(p.from || '')}">${tt.readChapter}</button></p>` : '';
      return `<section class="passage">${head}${note}${body}${more}</section>`;
    }).join(ORN);
    $('r-ref').textContent = passages.length === 1 ? passages[0].ref : tt.passages(passages.length);
  }
  $('layers').addEventListener('click', e => {
    const pb = e.target.closest('button[data-person]');
    if (pb) { S.reader.person = pb.dataset.person; renderReader(); $('r-body').scrollTop = 0; return; }
    const b = e.target.closest('button[data-layer]');
    if (!b || b.disabled) return;
    S.layers[b.dataset.layer] = !S.layers[b.dataset.layer];
    savePrefs(); renderReader();
  });
  $('r-close').addEventListener('click', closeReader);
  ['r-prev', 'r-next'].forEach(id => $(id).addEventListener('click', e => {
    if (S.reader && S.reader.mode === 'people') {
      const p = e.currentTarget.dataset.person; if (p) { S.reader.person = p; renderReader(); $('r-body').scrollTop = 0; }
      return;
    }
    const s = e.currentTarget.dataset.src; if (s) { S.reader.src = s; renderReader(); $('r-body').scrollTop = 0; markCurrentBook(); }
  }));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && S.reader) closeReader(); });

  /* ——— общее для карты и спутников: списки лил по эпизодам ——— */
  const pname = tag => { const p = (S.persons || {})[tag]; return p ? L(p, 'name') : tag.slice(1); };
  const plname = tag => { const p = (S.places || {})[tag]; return p ? L(p, 'name') : tag.slice(1); };
  function lilasOfPerson(tag) { return S.data.episodes.flatMap(ep => ep.events.filter(e => (e.persons || []).includes(tag))); }
  function lilaList(ids) {
    const set = new Set(ids);
    return S.data.episodes.map(ep => {
      const evs = ep.events.filter(e => set.has(e.id));
      if (!evs.length) return '';
      return `<h4 class="person__src">${esc(L(ep, 'title'))}</h4><ul class="lila-list">` +
        evs.map(e => `<li><button type="button" class="link-btn" data-goto-lila="${e.id}">${esc(L(e, 'title'))}</button><span class="lila-list__when">${when(e)}</span></li>`).join('') + '</ul>';
    }).join('');
  }
  function openSide(state) {
    S.reader = state;
    $('reader').hidden = false; document.body.classList.add('is-reading'); readerPush();
    renderReader(); $('r-body').scrollTop = 0; markCurrentBook();
  }
  function openPerson(tag) { openSide({ mode: 'person', tag }); }
  function renderPerson() {
    const tt = t(), tag = S.reader.tag, p = (S.persons || {})[tag] || {};
    const evs = lilasOfPerson(tag);
    const places = placesOfEvents(evs);
    $('r-lila').textContent = (tt.sections[p.section] || '') + (p.note ? ' · ' + p.note : '');
    $('r-title').textContent = pname(tag);
    $('r-author').textContent = '';
    $('layers').innerHTML = (p.article ? `<button type="button" data-act="goto-bio">${tt.toBio}</button>` : '') +
      (evs.length ? `<button type="button" data-act="goto-lilas">${tt.toLilas(evs.length)}</button>` : '') +
      (places.length ? `<button type="button" data-act="person-map">${tt.onMap} · ${places.length}</button>` : '') +
      (S.wlinks && S.wlinks.people[tag] ? `<button type="button" data-act="goto-portrait">${tt.portrait}</button>` : '');
    $('r-body').innerHTML = `<section class="person"><div id="p-bio">${personBody(tag)}</div>${ORN}<h3 class="person__name" id="p-lilas">${tt.allLilas(evs.length)}</h3>${lilaList(evs.map(e => e.id))}</section>`;
    $('r-ref').textContent = ''; $('r-prev').disabled = $('r-next').disabled = true;
    $('r-prev').dataset.person = $('r-next').dataset.person = '';
  }
  function placesOfEvents(evs) {
    const P = S.places || {}, out = [];
    for (const e of evs) for (let tag of e.places || []) {
      if (P[tag] && P[tag].parent && P[tag].lat == null) tag = P[tag].parent;
      if (P[tag] && P[tag].lat != null && !out.includes(tag)) out.push(tag);
    }
    return out;
  }
  function openPlace(tag) {
    openSide({ mode: 'place', tag });
    if (S.tab === 'map') { history.replaceState(null, '', '#map/' + tag.slice(1)); flyToPlace(tag); drawPlaces(); }
  }
  function renderPlace() {
    const tt = t(), tag = S.reader.tag, P = S.places || {}, p = P[tag] || {};
    $('r-lila').textContent = tt.place + (p.status ? ' · ' + tt.geoStatus[p.status] : '');
    $('r-title').textContent = plname(tag);
    $('r-author').textContent = p.note || '';
    $('layers').innerHTML = p.lat != null ? `<button type="button" data-act="place-fly">${tt.showOnMap}</button>` : '';
    let h = p.geo_note ? `<p class="person__draft">${esc(p.geo_note)}</p>` : '';
    if (p.lat != null) {
      h += `<p class="place__geo">${p.lat.toFixed(5)}, ${p.lon.toFixed(5)} · ${extLinks(p.lat, p.lon)}` +
        (p.url ? ` · <a href="${esc(p.url)}" target="_blank" rel="noopener">${tt.hsOpen}</a>` : '') + '</p>';
      if (p.status === 'unverified') h += `<p class="place__warn">${tt.unverifiedNote}</p>`;
    }
    h += `<h3 class="person__name">${tt.allLilas((p.lilas || []).length)}</h3>` + lilaList(p.lilas || []);
    const subs = Object.entries(P).filter(([, v]) => v.parent === tag && (v.lilas || []).length);
    if (subs.length) {
      h += ORN + `<h3 class="person__name">${tt.within}</h3>`;
      h += subs.map(([k, v]) => `<h4 class="person__src">${esc(L(v, 'name'))}</h4>` + lilaList(v.lilas).replace(/<h4 class="person__src">[^<]*<\/h4>/g, '')).join('');
    }
    $('r-body').innerHTML = `<section class="person">${h}</section>`;
    $('r-ref').textContent = ''; $('r-prev').disabled = $('r-next').disabled = true;
  }
  $('r-body').addEventListener('click', e => {
    const lb = e.target.closest('[data-lib]');
    if (lb) {
      const [book, lang, idx, from] = lb.dataset.lib.split('|');
      closeReader(); showTab('lib'); openLib(book, +idx, from, lang); return;
    }
    const fa = e.target.closest('.article sup.fn a');
    if (fa) { e.preventDefault(); const el = $('r-body').querySelector('#fn-' + fa.dataset.fn); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
    const g = e.target.closest('[data-goto-lila]');
    if (g) { closeReader(); showTab('lilas'); openLila(g.dataset.gotoLila, true, true); return; }
    const op = e.target.closest('[data-open-person]');
    if (op) openPerson(op.dataset.openPerson);
  });

  /* ——— «Что вокруг» лилы: список и сами карточки раздела «Мир» — в том же свитке, лила остаётся на месте ——— */
  function openAround(id) { openSide({ mode: 'around', id, stack: [] }); $('r-close').focus({ preventScroll: true }); }
  function renderAround() {
    const r = S.reader, tt = t(), [, ev] = findEv(r.id), path = r.stack[r.stack.length - 1];
    $('r-lila').textContent = L(ev, 'title'); $('r-author').textContent = ''; $('r-ref').textContent = '';
    $('r-prev').disabled = $('r-next').disabled = true; $('r-prev').dataset.src = $('r-next').dataset.src = '';
    $('layers').innerHTML = path ? `<button type="button" data-act="w-back">${tt.back}</button>` : '';
    if (!path) $('r-title').textContent = tt.aroundT;
    $('r-body').innerHTML = `<p class="scroll__msg">${tt.loading}</p>`;
    const cur = () => S.reader === r && r.stack[r.stack.length - 1] === path;
    (path ? GLWorld.page(path) : GLWorld.around(ev)).then(p => {
      if (!cur()) return;
      if (path && p) $('r-title').textContent = p.t;
      $('r-body').innerHTML = `<div class="w-page w-page--side">${path ? (p ? (p.sub ? `<p class="w-sub">${esc(p.sub)}</p>` : '') + p.html : '') : p}</div>`;
      $('r-body').scrollTop = r.tops && r.tops[r.stack.length] || 0;
    }).catch(() => { if (cur()) $('r-body').innerHTML = `<p class="scroll__msg">${tt.failed}</p>`; });
  }
  $('r-body').addEventListener('click', e => {
    const r = S.reader; if (!r || r.mode !== 'around') return;
    GLWorld.click(e, path => {
      r.tops = r.tops || []; r.tops[r.stack.length] = $('r-body').scrollTop; r.stack.push(path); r.tops[r.stack.length] = 0;
      renderAround();
    });
  });
  $('layers').addEventListener('click', e => { if (e.target.closest('[data-act="w-back"]') && S.reader && S.reader.mode === 'around') { S.reader.stack.pop(); renderAround(); } });

  /* ——— вкладки ——— */
  const TABS = ['lilas', 'lib', 'map', 'people', 'world', 'game'];
  function showTab(tab, push = true) {
    S.tab = tab;
    TABS.forEach(x => { $('view-' + x).hidden = x !== tab; });
    document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-current', b.dataset.tab === tab ? 'page' : 'false'));
    document.body.dataset.tab = tab;
    const hint = document.querySelector('.foot .hint');
    hint.textContent = tab === 'map' ? t().hintMap : tab === 'people' ? t().hintPeople : tab === 'lib' ? t().hintLib : tab === 'game' ? t().hintGame : tab === 'world' ? t().hintWorld : t().hint;
    if (tab === 'map') initMap();
    if (tab === 'people') renderPeopleList();
    if (tab === 'game') renderGame();
    if (tab === 'lib') renderLib();
    if (tab === 'world') GLWorld.show();
    if (push && tab === 'lib') libHash();
    else if (push && tab === 'world') history.replaceState(null, '', GLWorld.hash());
    else if (push && tab !== 'lilas') history.replaceState(null, '', '#' + tab);
    if (push && tab === 'lilas') history.replaceState(null, '', '#' + (S.open || S.ep || ''));
  }
  document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {
    if (b.dataset.tab === 'world' && S.tab === 'world') { GLWorld.go('', true); return; }  // повторное нажатие — к началу раздела
    if (S.reader && S.reader.mode === 'books') closeReader();
    showTab(b.dataset.tab);
  }));
  jump.addEventListener('change', () => { if (S.tab !== 'lilas') showTab('lilas'); }, true);

  /* ——— игра «Незримый гость» (репозиторий Gauranga, game/; выложена на harekrishna.info/apps/unseen-guest/app/) ——— */
  const GAME_URL = 'https://harekrishna.info/apps/unseen-guest/app/';
  // игра — прямо во вкладке (рамка; harekrishna.info разрешает её только этому сайту, deploy/nginx-site.conf в HareKrishna);
  // «В отдельной вкладке» — на весь экран. Рамка грузится только по «Играть» (≈ 30 МБ), «К описанию» — выгружает её.
  const gameSrc = () => GAME_URL + (S.lang === 'en' ? '?lang=en' : '');
  function renderGame() {
    $('game-points').innerHTML = t().gamePoints.map(p => `<li>${esc(p)}</li>`).join('');
    $('game-play').href = $('game-out').href = gameSrc();
  }
  function gameShow(on) {
    $('game-frame').hidden = !on; document.querySelector('.sheet--game .game').hidden = on;
    const fr = $('game-iframe');
    if (on) { if (fr.src !== gameSrc()) fr.src = gameSrc(); fr.focus(); } else fr.src = 'about:blank';
  }
  $('game-play').addEventListener('click', (e) => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); gameShow(true); });
  $('game-back').addEventListener('click', () => gameShow(false));
  $('game-lila').addEventListener('click', () => { showTab('lilas'); openLila('ev-tirthika-brahmana', true, true); });

  /* ——— спутники ——— */
  const SECTION_ORDER = ['Семья', 'Спутники', 'Ачарьи-предшественники', 'Ачарьи-преемники', 'Небожители и мудрецы', 'Господь и Его формы'];
  function renderPeopleList() {
    if (!S.persons || !S.data) return;
    const q = ($('people-q').value || '').trim().toLowerCase();
    $('people-q').placeholder = t().searchPh;
    const count = {};
    S.data.episodes.forEach(ep => ep.events.forEach(e => (e.persons || []).forEach(p => { count[p] = (count[p] || 0) + 1; })));
    const groups = {}, onlyArt = $('people-art') && $('people-art').checked;
    if ($('people-art-l')) $('people-art-l').textContent = t().withArticle;
    Object.entries(S.persons).forEach(([tag, p]) => {
      if (q && !(p.name + ' ' + p.name_en + ' ' + (p.note || '')).toLowerCase().includes(q)) return;
      if (onlyArt && !p.article) return;
      (groups[p.section] = groups[p.section] || []).push(tag);
    });
    $('people-list').innerHTML = SECTION_ORDER.filter(s => groups[s]).map(sec => {
      const art = tag => (S.persons[tag].article ? 1 : 0);
      const tags = groups[sec].sort((a, b) => art(b) - art(a) || (count[b] || 0) - (count[a] || 0) || pname(a).localeCompare(pname(b)));
      return `<section class="people-group"><h3>${t().sections[sec]} <span>· ${tags.length}</span></h3><div class="people-grid">` +
        tags.map(tag => `<button type="button" class="book person-card" data-person-open="${tag}"><span class="book__t">${esc(pname(tag))}</span><span class="book__author">${S.persons[tag].article ? `<b class="art-badge">✦ ${t().hasArticle}</b> · ` : ''}${t().allLilas(count[tag] || 0)}</span></button>`).join('') +
        '</div></section>';
    }).join('');
  }
  $('people-q').addEventListener('input', renderPeopleList);
  if ($('people-art')) $('people-art').addEventListener('change', renderPeopleList);
  $('people-list').addEventListener('click', e => { const b = e.target.closest('[data-person-open]'); if (b) openPerson(b.dataset.personOpen); });

  /* ——— карта (MapLibre GL, подложка OpenFreeMap без ключа; решения — как в разделе «Путешествие» сайта
     Шрилы Авадхута Махараджа: maps/ref/avadhut-travel) ——— */
  const MAPC = { map: null, ml: null, markers: {}, focus: null, sat: false, ams: false, hs: true, loading: null, ready: false };
  const OMT = 'https://tiles.openfreemap.org';
  const REGIONS = {
    india: [[68, 8], [93, 31]], gauda: [[86.7, 21.6], [92.6, 26.1]], navadvipa: [[88.3, 23.37], [88.47, 23.47]],
    kshetra: [[84.6, 19.3], [87.4, 22.3]], puri: [[85.795, 19.785], [85.85, 19.825]], vraja: [[77.3, 27.4], [77.8, 27.76]],
    south: [[72.5, 7.8], [84.5, 19.6]],
  };
  const KIND_ICON = {   // как на сайте «Путешествие»
    temple: 'M12 3l2 3h-4zM8 9h8l1 3H7zM6 12h12v8H6zM10 20v-4h4v4',
    kund: 'M3 10c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 6 0M3 15c2 1.5 4 1.5 6 0s4-1.5 6 0 4 1.5 6 0M5 5h14',
    ghat: 'M3 20h18M5 20v-3h4v-3h4v-3h4V8h2M3 8c1.5 1 3 1 4.5 0',
    samadhi: 'M12 3c-2 3-2 5 0 7 2-2 2-4 0-7zM6 12h12M8 12v8h8v-8M5 20h14',
    hill: 'M3 19l6-9 4 5 3-4 5 8z',
    forest: 'M12 3l5 7h-3l4 5H6l4-5H7zM12 15v6',
    birthplace: 'M12 3l2.5 5.5 6 .6-4.5 4 1.3 6L12 16l-5.3 3.1 1.3-6-4.5-4 6-.6z',
    math: 'M4 11l8-6 8 6M6 10v10h12V10M10 20v-5h4v5',
    river: 'M3 7c3 2 6-2 9 0s6 2 9 0M3 12c3 2 6-2 9 0s6 2 9 0M3 17c3 2 6-2 9 0s6 2 9 0',
    house: 'M4 11l8-7 8 7M6 10v10h12V10M10 20v-6h4v6',
    other: 'M12 7a5 5 0 100 10 5 5 0 000-10z',
  };
  const kindSvg = k => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${KIND_ICON[k] || KIND_ICON.other}"/></svg>`;
  function siteKind(p) {
    if (p.kind && p.kind !== 'other') return p.kind;
    const n = p.name_en.toLowerCase();
    return /house/.test(n) ? 'house' : /kunda|sarovara|lake/.test(n) ? 'kund' : /temple/.test(n) ? 'temple' :
      /parvata|hill|tila/.test(n) ? 'hill' : /garden|vata|grove/.test(n) ? 'forest' : 'other';
  }
  const labelField = () => S.lang === 'en'
    ? ['coalesce', ['get', 'name:en'], ['get', 'name:latin'], ['get', 'name']]
    : ['coalesce', ['get', 'name:ru'], ['get', 'name:en'], ['get', 'name:latin'], ['get', 'name']];
  const INK = '#5a3a1c', PAPER = '#f1e2bb', WATER = '#9fb8b0', RIVER = '#5f8a8e';
  function mapStyle() {   // своя «бумажная» подложка поверх векторных плиток OpenMapTiles: без нынешних границ и дорог
    const lab = (id, minzoom, filter, size, extra = {}) => ({ id, type: 'symbol', source: 'omt', 'source-layer': 'place', minzoom, filter,
      layout: { 'text-field': labelField(), 'text-font': [extra.bold ? 'Noto Sans Bold' : 'Noto Sans Regular'], 'text-size': size,
        'text-max-width': 8, 'text-padding': 3, ...(extra.layout || {}) },
      paint: { 'text-color': extra.color || INK, 'text-halo-color': 'rgba(241,226,187,.9)', 'text-halo-width': 1.4 } });
    return {
      version: 8, glyphs: OMT + '/fonts/{fontstack}/{range}.pbf',
      sources: {
        omt: { type: 'vector', url: OMT + '/planet', attribution: '© <a href="https://openfreemap.org">OpenFreeMap</a> © OpenMapTiles © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' },
        relief: { type: 'raster', tiles: [OMT + '/natural_earth/ne2sr/{z}/{x}/{y}.png'], tileSize: 256, maxzoom: 6, attribution: 'Natural Earth' },
        sat: { type: 'raster', tiles: ['https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'], tileSize: 256, maxzoom: 19, attribution: 'Esri, Maxar, Earthstar Geographics' },
        ams: { type: 'image', url: 'assets/img/ams-nf-45-03.jpg', coordinates: [[87, 24], [88.5, 24], [88.5, 23], [87, 23]] },
      },
      layers: [
        { id: 'bg', type: 'background', paint: { 'background-color': PAPER } },
        { id: 'relief', type: 'raster', source: 'relief', maxzoom: 9, paint: { 'raster-opacity': ['interpolate', ['linear'], ['zoom'], 4, .55, 8, 0], 'raster-saturation': -.75, 'raster-hue-rotate': 15, 'raster-contrast': -.15 } },
        { id: 'wood', type: 'fill', source: 'omt', 'source-layer': 'landcover', minzoom: 9, filter: ['match', ['get', 'class'], ['wood', 'forest'], true, false],
          paint: { 'fill-color': '#c9c08c', 'fill-opacity': .35 } },
        { id: 'water', type: 'fill', source: 'omt', 'source-layer': 'water', paint: { 'fill-color': WATER, 'fill-outline-color': RIVER } },
        { id: 'river', type: 'line', source: 'omt', 'source-layer': 'waterway', filter: ['==', ['get', 'class'], 'river'],
          paint: { 'line-color': RIVER, 'line-width': ['interpolate', ['exponential', 1.5], ['zoom'], 5, .6, 9, 1.3, 14, 4] } },
        { id: 'stream', type: 'line', source: 'omt', 'source-layer': 'waterway', minzoom: 11, filter: ['match', ['get', 'class'], ['stream', 'canal'], true, false],
          paint: { 'line-color': RIVER, 'line-width': .7, 'line-opacity': .7 } },
        { id: 'roads', type: 'line', source: 'omt', 'source-layer': 'transportation', minzoom: 11.5,
          filter: ['match', ['get', 'class'], ['primary', 'secondary', 'tertiary', 'minor', 'trunk', 'motorway'], true, false],
          paint: { 'line-color': 'rgba(122,82,42,.22)', 'line-width': ['interpolate', ['linear'], ['zoom'], 12, .6, 16, 3] } },
        { id: 'paths', type: 'line', source: 'omt', 'source-layer': 'transportation', minzoom: 14,
          filter: ['match', ['get', 'class'], ['path', 'track', 'service'], true, false],
          paint: { 'line-color': 'rgba(122,82,42,.2)', 'line-width': .7, 'line-dasharray': [2, 2] } },
        { id: 'building', type: 'fill', source: 'omt', 'source-layer': 'building', minzoom: 14.5, paint: { 'fill-color': 'rgba(122,82,42,.13)' } },
        { id: 'sat', type: 'raster', source: 'sat', layout: { visibility: MAPC.sat ? 'visible' : 'none' } },
        { id: 'ams', type: 'raster', source: 'ams', layout: { visibility: MAPC.ams ? 'visible' : 'none' }, paint: { 'raster-opacity': .9 } },
        { id: 'river-name', type: 'symbol', source: 'omt', 'source-layer': 'waterway', minzoom: 8, filter: ['==', ['get', 'class'], 'river'],
          layout: { 'symbol-placement': 'line', 'text-field': labelField(), 'text-font': ['Noto Sans Italic'], 'text-size': 13, 'symbol-spacing': 420 },
          paint: { 'text-color': '#2f5a60', 'text-halo-color': 'rgba(241,226,187,.85)', 'text-halo-width': 1.2 } },
        { id: 'water-name', type: 'symbol', source: 'omt', 'source-layer': 'water_name', filter: ['match', ['geometry-type'], ['Point', 'MultiPoint'], true, false],
          layout: { 'text-field': labelField(), 'text-font': ['Noto Sans Italic'], 'text-size': 14, 'text-max-width': 9 },
          paint: { 'text-color': '#2f5a60', 'text-halo-color': 'rgba(241,226,187,.7)', 'text-halo-width': 1 } },
        lab('hamlet', 13, ['match', ['get', 'class'], ['hamlet', 'isolated_dwelling', 'neighbourhood', 'quarter'], true, false], 11.5, { color: '#6d5136' }),
        lab('village', 10.5, ['==', ['get', 'class'], 'village'], ['interpolate', ['linear'], ['zoom'], 10.5, 11, 14, 14]),
        lab('suburb', 12, ['==', ['get', 'class'], 'suburb'], 12, { color: '#6d5136' }),
        lab('town', 8, ['==', ['get', 'class'], 'town'], ['interpolate', ['linear'], ['zoom'], 8, 11.5, 13, 16]),
        lab('city', 5, ['==', ['get', 'class'], 'city'], ['interpolate', ['linear'], ['zoom'], 5, 12, 12, 18], { bold: true }),
      ],
    };
  }
  function satPaint() {   // подписи на спутнике — светлые с тёмным ореолом
    const m = MAPC.map; if (!m || !m.isStyleLoaded()) return;
    ['hamlet', 'village', 'suburb', 'town', 'city', 'river-name', 'water-name'].forEach(id => {
      m.setPaintProperty(id, 'text-color', MAPC.sat ? '#fff7e6' : (id.includes('name') ? '#2f5a60' : INK));
      m.setPaintProperty(id, 'text-halo-color', MAPC.sat ? 'rgba(20,12,4,.85)' : 'rgba(241,226,187,.9)');
    });
    m.setLayoutProperty('sat', 'visibility', MAPC.sat ? 'visible' : 'none');
    $('view-map').classList.toggle('is-sat', MAPC.sat);
    document.querySelectorAll('[data-base]').forEach(b => b.setAttribute('aria-pressed', String((b.dataset.base === 'sat') === MAPC.sat)));
  }
  function loadMapLib() {
    if (window.maplibregl) return Promise.resolve(window.maplibregl);
    if (MAPC.loading) return MAPC.loading;
    const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = 'vendor/maplibre/maplibre-gl.css'; document.head.appendChild(css);
    return MAPC.loading = new Promise((ok, no) => {
      const s = document.createElement('script'); s.src = 'vendor/maplibre/maplibre-gl.js';
      s.onload = () => ok(window.maplibregl); s.onerror = no; document.head.appendChild(s);
    });
  }
  function initMap() {
    if (MAPC.map) { setTimeout(() => MAPC.map.resize(), 50); return; }
    if (MAPC.loading) return;
    Promise.all([loadMapLib(),
      S.places ? Promise.resolve(S.places) : fetch('data/places.json?v=6755159a3-1798883289').then(r => r.json()),
      fetch('data/holyspots.json?v=6755159a3-1798883289').then(r => r.json()).catch(() => [])]).then(([ml, pl, hs]) => {
      S.places = pl; MAPC.ml = ml; MAPC.spots = hs;
      const map = MAPC.map = new ml.Map({ container: 'map', style: mapStyle(), bounds: REGIONS.gauda, fitBoundsOptions: { padding: 20 },
        maxBounds: [[55, -2], [106, 40]], minZoom: 3.5, maxZoom: 18.5, attributionControl: { compact: true }, dragRotate: false,
        pitchWithRotate: false, cooperativeGestures: false });
      map.touchZoomRotate.disableRotation();
      map.addControl(new ml.NavigationControl({ showCompass: false }), 'top-right');
      map.addControl(new ml.ScaleControl({ unit: 'metric' }), 'bottom-right');
      map.on('load', () => {
        addOverlays(); satPaint(); MAPC.ready = true; drawPlaces(); routeMap();
        const at = $('map').querySelector('.maplibregl-ctrl-attrib'); if (at && window.innerWidth <= 700) at.classList.remove('maplibregl-compact-show');
      });
      map.on('zoom', zoomClass); zoomClass(); map.on('moveend', layoutLabels);
      map.on('error', e => { if (e && e.error && /Failed to fetch|NetworkError|AJAXError/i.test(String(e.error.message || e.error))) $('view-map').classList.add('no-tiles'); });
      buildMapUi();
    }).catch(() => { $('map').innerHTML = `<p class="scroll__msg">${t().mapFail}</p>`; });
  }
  function zoomClass() {
    const z = MAPC.map.getZoom(), el = $('map');
    el.dataset.z = z < 6 ? 'lo' : z < 9 ? 'mid' : z < 12 ? 'hi' : 'max';
  }
  function addOverlays() {   // путь спутника и святые места сегодня — слоями карты (поверх подписей подложки)
    const map = MAPC.map;
    map.addSource('path', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({ id: 'path', type: 'line', source: 'path', paint: { 'line-color': '#7a3d0e', 'line-width': 1.6, 'line-opacity': .7, 'line-dasharray': [2, 3] } });
    const feats = (MAPC.spots || []).filter(s => !s.t).map(s => ({ type: 'Feature', geometry: { type: 'Point', coordinates: s.c },
      properties: { id: s.id, n: S.lang === 'en' ? s.ne : s.n, x: s.x } }));
    map.addSource('hs', { type: 'geojson', data: { type: 'FeatureCollection', features: feats } });
    map.addLayer({ id: 'hs', type: 'circle', source: 'hs', minzoom: 11.5, layout: { visibility: MAPC.hs ? 'visible' : 'none' },
      paint: { 'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 2.5, 16, 5], 'circle-color': '#c9962e', 'circle-stroke-color': '#5a3a1c', 'circle-stroke-width': 1,
        'circle-opacity': ['case', ['==', ['get', 'x'], 1], .95, .6] } });
    map.addLayer({ id: 'hs-name', type: 'symbol', source: 'hs', minzoom: 14, layout: { visibility: MAPC.hs ? 'visible' : 'none',
      'text-field': ['get', 'n'], 'text-font': ['Noto Sans Regular'], 'text-size': 12, 'text-offset': [0, .9], 'text-anchor': 'top', 'text-max-width': 9, 'text-optional': true },
      paint: { 'text-color': '#6b4a1e', 'text-halo-color': 'rgba(241,226,187,.9)', 'text-halo-width': 1.2 } });
    map.on('click', 'hs', e => {
      const f = e.features[0], s = MAPC.spots.find(x => x.id === f.properties.id); if (!s) return;
      new MAPC.ml.Popup({ closeButton: true, maxWidth: '260px', className: 'hs-pop' }).setLngLat(s.c).setHTML(
        `<b>${esc(S.lang === 'en' ? s.ne : s.n)}</b><br><span class="hs-pop__k">${t().hsNote}${s.x ? '' : ' · ' + t().geoStatus.approx}</span><br>` +
        `<a href="${esc(s.u)}" target="_blank" rel="noopener">${t().hsOpen}</a> · ${extLinks(s.c[1], s.c[0])}`).addTo(map);
    });
    map.on('mouseenter', 'hs', () => { map.getCanvas().style.cursor = 'pointer'; });
    map.on('mouseleave', 'hs', () => { map.getCanvas().style.cursor = ''; });
  }
  const extLinks = (lat, lon) => `<a href="https://www.google.com/maps/search/?api=1&query=${lat},${lon}" target="_blank" rel="noopener">Google</a> · ` +
    `<a href="https://yandex.ru/maps/?pt=${lon},${lat}&z=16&l=map" target="_blank" rel="noopener">${S.lang === 'en' ? 'Yandex' : 'Яндекс'}</a>`;
  function lilaCount(tag) {
    const P = S.places, p = P[tag];
    return (p.lilas || []).length + Object.values(P).filter(v => v.parent === tag && v.lat == null).reduce((n, v) => n + (v.lilas || []).length, 0);
  }
  function drawPlaces() {
    if (!MAPC.ready) return;
    const ml = MAPC.ml, map = MAPC.map, P = S.places, focus = MAPC.focus;
    Object.values(MAPC.markers).forEach(m => m.remove()); MAPC.markers = {};
    Object.entries(P).forEach(([tag, p]) => {
      if (p.lat == null || !(p.type === 'point' || p.type === 'site')) return;
      const n = lilaCount(tag);
      if (!n) return;
      const on = !focus || focus.places.includes(tag) || (p.parent && focus.places.includes(p.parent));
      const el = document.createElement('button');
      el.type = 'button';
      el.className = `pm pm--${p.type} pm--${p.status || 'unverified'}` + (on ? '' : ' is-dim') + (S.reader && S.reader.mode === 'place' && S.reader.tag === tag ? ' is-cur' : '');
      el.dataset.r = n >= 30 ? 1 : n >= 8 ? 2 : 3; el.dataset.n = n;
      el.setAttribute('aria-label', L(p, 'name'));
      if (p.type === 'site') {
        el.innerHTML = `<span class="pm__pin">${kindSvg(siteKind(p))}</span><span class="pm__l">${esc(L(p, 'name'))}</span>`;
      } else {
        el.style.setProperty('--s', Math.round(9 + Math.sqrt(n) * 1.7) + 'px');
        el.innerHTML = `<span class="pm__dot"></span><span class="pm__l">${esc(L(p, 'name'))} <i>${n}</i></span>`;
      }
      el.addEventListener('click', ev => { ev.stopPropagation(); openPlace(tag); });
      MAPC.markers[tag] = new ml.Marker({ element: el, anchor: p.type === 'site' ? 'bottom' : 'center', offset: p.type === 'site' ? [0, -2] : [0, 0] })
        .setLngLat([p.lon, p.lat]).addTo(map);
    });
    // линия пути — только для явных маршрутов (focus.route); места спутника из разных лет линией не соединяем
    const coords = focus && focus.route && focus.places.length > 1 ? focus.places.map(t => [P[t].lon, P[t].lat]) : [];
    map.getSource('path').setData({ type: 'FeatureCollection', features: coords.length ? [{ type: 'Feature', geometry: { type: 'LineString', coordinates: coords } }] : [] });
    layoutLabels();
  }
  function layoutLabels() {   // подписи мест: сначала самые «населённые» лилами, без наложений друг на друга
    if (!MAPC.ready) return;
    const map = MAPC.map, z = map.getZoom(), placed = [], W = map.getContainer().clientWidth, H = map.getContainer().clientHeight;
    const hit = r => placed.some(q => r.x < q.x + q.w && q.x < r.x + r.w && r.y < q.y + q.h && q.y < r.y + r.h);
    const items = Object.entries(MAPC.markers).map(([tag, m]) => ({ tag, m, el: m.getElement(), p: S.places[tag] }))
      .sort((a, b) => (a.el.classList.contains('is-dim') - b.el.classList.contains('is-dim')) || b.el.dataset.n - a.el.dataset.n);
    for (const it of items) {   // сначала занимаем места самих точек
      const pt = map.project([it.p.lon, it.p.lat]), s = it.p.type === 'site' ? 26 : parseFloat(it.el.style.getPropertyValue('--s')) || 12;
      it.pt = pt; it.s = s;
      if (it.p.type !== 'site' || z >= 11) placed.push({ x: pt.x - s / 2, y: pt.y - (it.p.type === 'site' ? s + 2 : s / 2), w: s, h: s });
    }
    for (const it of items) {
      const r = +it.el.dataset.r, site = it.p.type === 'site', dim = it.el.classList.contains('is-dim');
      const want = !dim && (site ? z >= 13.5 : r === 1 || (r === 2 && z >= 6.3) || z >= 8.5);
      let ok = false;
      if (want && it.pt.x > -50 && it.pt.x < W + 50 && it.pt.y > -20 && it.pt.y < H + 20) {
        const w = L(it.p, 'name').length * 7.4 + (site ? 14 : 30), h = 21;
        const rect = { x: it.pt.x + it.s / 2 + 3, y: (site ? it.pt.y - it.s * .7 : it.pt.y) - h / 2, w, h };
        if (!hit(rect)) { placed.push(rect); ok = true; }
      }
      it.el.classList.toggle('show-l', ok);
    }
  }
  function flyToPlace(tag) {
    const p = S.places[tag]; if (!MAPC.map || !p || p.lat == null) return;
    const z = p.type === 'site' ? 15.5 : p.status === 'exact' || p.status === 'tradition' ? Math.max(MAPC.map.getZoom(), 12.5) : Math.max(MAPC.map.getZoom(), 9.5);
    MAPC.map.flyTo({ center: [p.lon, p.lat], zoom: z, speed: reduced() ? 3 : 1.1, curve: 1.5, padding: { right: document.body.classList.contains('is-reading') ? 0 : 0 } });
  }
  function buildMapUi() {
    const tt = t();
    $('map-regions').innerHTML = Object.keys(REGIONS).map(k => `<button type="button" data-region="${k}">${tt.regions[k]}</button>`).join('');
    $('map-base').innerHTML = `<button type="button" data-base="paper" aria-pressed="${!MAPC.sat}">${tt.basePaper}</button><button type="button" data-base="sat" aria-pressed="${MAPC.sat}">${tt.baseSat}</button>`;
    const opts = Object.entries(S.places).filter(([, p]) => p.lat != null && (p.lilas || []).length).map(([k, p]) => `<option value="${esc(L(p, 'name'))}"></option>`);
    $('map-places').innerHTML = opts.join('');
    $('map-q').placeholder = tt.mapSearch;
    $('hs-toggle').checked = MAPC.hs;
    if (!MAPC.uiDone) { MAPC.uiDone = true; $('map-layers').open = window.innerWidth > 700; }
  }
  window.addEventListener('hashchange', () => { if (/^#map\/./.test(location.hash)) { if (S.tab !== 'map') showTab('map', false); if (MAPC.ready) routeMap(); } });
  function routeMap() {   // #map/<место>
    const m = location.hash.match(/^#map\/(.+)$/);
    if (m && S.places['#' + decodeURIComponent(m[1])]) { const tag = '#' + decodeURIComponent(m[1]); openPlace(tag); }
  }
  $('map-regions').addEventListener('click', e => {
    const b = e.target.closest('[data-region]'); if (!b || !MAPC.map) return;
    MAPC.map.fitBounds(REGIONS[b.dataset.region], { padding: 30, duration: reduced() ? 0 : 1200 });
  });
  $('map-base').addEventListener('click', e => {
    const b = e.target.closest('[data-base]'); if (!b) return;
    MAPC.sat = b.dataset.base === 'sat'; satPaint();
  });
  $('map-q').addEventListener('change', e => {
    const q = e.target.value.trim().toLowerCase(); if (!q) return;
    const hit = Object.entries(S.places || {}).find(([, p]) => p.lat != null && (L(p, 'name').toLowerCase() === q || p.name.toLowerCase() === q || p.name_en.toLowerCase() === q))
      || Object.entries(S.places || {}).find(([, p]) => p.lat != null && (p.lilas || []).length && (p.name + ' ' + p.name_en).toLowerCase().includes(q));
    if (hit) { openPlace(hit[0]); e.target.value = ''; e.target.blur(); }
  });
  $('hs-toggle').addEventListener('change', e => {
    MAPC.hs = e.target.checked;
    if (MAPC.ready) ['hs', 'hs-name'].forEach(id => MAPC.map.setLayoutProperty(id, 'visibility', MAPC.hs ? 'visible' : 'none'));
  });
  $('ams-toggle').addEventListener('change', e => {
    MAPC.ams = e.target.checked;
    if (!MAPC.ready) return;
    MAPC.map.setLayoutProperty('ams', 'visibility', MAPC.ams ? 'visible' : 'none');
    if (MAPC.ams) MAPC.map.fitBounds([[87, 23], [88.5, 24]], { padding: 20, duration: reduced() ? 0 : 900 });
  });
  function mapRelang() {
    if (!MAPC.map) return;
    buildMapUi(); focusBox();
    if (!MAPC.ready) return;
    ['hamlet', 'village', 'suburb', 'town', 'city', 'river-name', 'water-name'].forEach(id => MAPC.map.setLayoutProperty(id, 'text-field', labelField()));
    const src = MAPC.map.getSource('hs');
    if (src) src.setData({ type: 'FeatureCollection', features: (MAPC.spots || []).filter(s => !s.t).map(s => ({ type: 'Feature', geometry: { type: 'Point', coordinates: s.c }, properties: { id: s.id, n: S.lang === 'en' ? s.ne : s.n, x: s.x } })) });
    drawPlaces();
  }
  function focusPerson(tag) {
    const places = placesOfEvents(lilasOfPerson(tag));   // все места лил спутника
    MAPC.focus = { tag, places };
    focusBox();
    drawPlaces();
    if (places.length) {
      const b = new MAPC.ml.LngLatBounds();
      places.forEach(p => b.extend([S.places[p].lon, S.places[p].lat]));
      MAPC.map.fitBounds(b, { padding: 70, maxZoom: 10, duration: reduced() ? 0 : 1000 });
    }
  }
  function focusBox() {
    const box = $('map-focus'), f = MAPC.focus;
    if (!f) { box.hidden = true; return; }
    const tag = f.tag;
    box.hidden = false;
    box.innerHTML = `<span>${esc(t().focus(pname(tag)))}</span><button type="button" class="link-btn" id="map-clear">${t().clear}</button>`;
    $('map-clear').onclick = () => { MAPC.focus = null; box.hidden = true; drawPlaces(); };
  }
  $('layers').addEventListener('click', e => {
    const jb = e.target.closest('[data-act="goto-lilas"], [data-act="goto-bio"]');
    if (jb) {
      const el = $(jb.dataset.act === 'goto-lilas' ? 'p-lilas' : 'p-bio'), body = $('r-body');
      if (el) body.scrollTo({ top: body.scrollTop + el.getBoundingClientRect().top - body.getBoundingClientRect().top - 8, behavior: reduced() ? 'auto' : 'smooth' });
      return;
    }
    const pf = e.target.closest('[data-act="place-fly"]');
    if (pf) { if (S.tab !== 'map') { showTab('map'); const go = () => MAPC.ready ? flyToPlace(S.reader.tag) : setTimeout(go, 120); go(); } else flyToPlace(S.reader.tag); return; }
    if (e.target.closest('[data-act="goto-portrait"]')) { const s = S.wlinks.people[S.reader.tag]; closeReader(); showTab('world', false); GLWorld.go('portraits/' + s, true); return; }
    const b = e.target.closest('[data-act="person-map"]');
    if (!b) return;
    const tag = S.reader.tag;
    showTab('map');
    const go = () => (MAPC.ready && S.places) ? focusPerson(tag) : setTimeout(go, 120);
    go();
  });

  /* ——— читалка: все наши переводы целиком ——— */
  const LIB = { index: null, book: null, ch: null, cache: {}, toc: false };
  fetch('data/library/index.json?v=6755159a3-1798883289').then(r => r.json()).then(ix => { LIB.index = ix; renderReader(); if (S.tab === 'lib') renderLib(); }).catch(() => {});
  const libBook = id => LIB.index && LIB.index.books.find(b => b.id === id);
  function libLang(b) { return S.lang === 'en' && b.en && b.en.length ? 'en' : 'ru'; }
  function libHash() { history.replaceState(null, '', '#lib' + (LIB.book ? '/' + LIB.book + (LIB.ch != null ? '/' + (LIB.ch + 1) : '') : '')); }
  function openLib(bookId, idx, from, lang) {
    LIB.book = bookId; LIB.ch = idx; LIB.anchor = from || null; LIB.toc = false;
    if (lang === 'en' && S.lang !== 'en') { /* ссылка из английской версии */ }
    renderLib(); libHash();
  }
  function renderLib() {
    if (!LIB.index) { $('lib-read').innerHTML = `<p class="scroll__msg">${t().loading}</p>`; return; }
    const tt = t(), side = $('lib-side');
    const b = LIB.book && libBook(LIB.book);
    $('view-lib').classList.toggle('is-reading-book', !!(b && LIB.ch != null) && !LIB.toc);
    if (!b) {
      side.innerHTML = `<h2 class="lib-h">${tt.libTitle}</h2>` + LIB.index.groups.map(g => {
        const books = LIB.index.books.filter(x => x.group === g.id);
        return books.length ? `<h3 class="lib-group">${esc(L(g, 'title'))}</h3>` + books.map(x =>
          `<button type="button" class="book lib-book" data-book="${x.id}"><span class="book__t">${esc(L(x, 'title'))}</span>` +
          `<span class="book__author">${esc(L(x, 'author'))}${x.author ? ' · ' : ''}${tt.libChapters(x.ru.length)}${S.lang === 'en' && !x.en.length ? ' · ' + tt.libNoEn : ''}</span></button>`).join('') : '';
      }).join('');
      $('lib-bar').hidden = true;
      $('lib-read').innerHTML = `<div class="lib-cover"><h2>${tt.libTitle}</h2><p>${tt.libIntro}</p>${ORN}</div>`;
      return;
    }
    const lang = libLang(b), chs = b[lang];
    if (LIB.ch != null) LIB.ch = Math.max(0, Math.min(chs.length - 1, LIB.ch));
    side.innerHTML = `<button type="button" class="link-btn lib-back" data-book="">${tt.libAll}</button>` +
      `<h2 class="lib-h">${esc(L(b, 'title'))}</h2><p class="lib-author">${esc(L(b, 'author'))}</p>` +
      (L(b, 'note') ? `<p class="person__draft">${esc(L(b, 'note'))}</p>` : '') +
      (S.lang === 'en' && lang === 'ru' ? `<p class="passage__noen">${tt.libRuOnly}</p>` : '') +
      (b.en_ext ? `<p class="passage__noen"><a href="${esc((LIB.ch != null && b.en_ext.ch[LIB.ch]) || b.en_ext.book)}" target="_blank" rel="noopener">${tt.enExt}</a></p>` : '') +
      (b.info ? `<p class="lib-about-link"><button type="button" class="link-btn${LIB.ch == null ? ' is-cur' : ''}" data-about="1">${tt.libAbout}</button></p>` : '') +
      `<ol class="lib-toc">` + chs.map((c, i) => `<li><button type="button" class="link-btn${i === LIB.ch ? ' is-cur' : ''}" data-ch="${i}">${esc(c.t)}</button></li>`).join('') + '</ol>';
    const cur = side.querySelector('.is-cur'); if (cur) cur.scrollIntoView({ block: 'center' });
    if (LIB.ch == null) {
      $('lib-bar').hidden = true;
      const inf = b.info, en = S.lang === 'en';
      const facts = inf ? (en ? inf.facts_en : inf.facts_ru) : [], about = inf ? (en ? inf.about_en : inf.about_ru) : [];
      const fact = f => { const i = f.indexOf(': '); return i > 0 && i < 40 ? `<li><b>${f.slice(0, i)}.</b> ${f.slice(i + 2)}</li>` : `<li>${f}</li>`; };
      $('lib-read').innerHTML = `<div class="lib-cover lib-cover--book"><h2>${esc(L(b, 'title'))}</h2><p class="lib-author">${esc(L(b, 'author'))}</p>` +
        `${ORN}<p>${tt.libChapters(chs.length)}</p><button type="button" class="people-btn lib-start" data-ch="0">${tt.libStart}</button></div>` +
        (inf ? `<article class="lib-text lib-about"><h3>${tt.libAbout}</h3>${about.map(x => `<p>${x}</p>`).join('')}` +
          `<h4>${tt.libFacts}</h4><ul class="lib-facts">${facts.map(fact).join('')}</ul></article>` : '');
      $('lib-read').scrollTop = 0;
      return;
    }
    $('lib-bar').hidden = false;
    const c = chs[LIB.ch];
    $('lib-layers').innerHTML = LAYERS.map(k => {
      const has = k === 'text' || (c.layers || []).includes(k);
      return `<button type="button" data-layer="${k}" aria-pressed="${has && S.layers[k]}" ${has ? '' : 'disabled'}>${tt.layers[k]}</button>`;
    }).join('');
    $('lib-prev').disabled = LIB.ch <= 0; $('lib-next').disabled = LIB.ch >= chs.length - 1;
    applyLibLayers();
    const key = `${b.id}/${lang}-${String(LIB.ch + 1).padStart(3, '0')}`, want = key, anchor = LIB.anchor;
    $('lib-read').innerHTML = `<p class="scroll__msg">${tt.loading}</p>`;
    if (!LIB.cache[key]) LIB.cache[key] = fetch(`data/library/${key}.json?v=6755159a3-1798883289`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .catch(err => { delete LIB.cache[key]; throw err; });
    LIB.cache[key].then(d => {
      const now = libBook(LIB.book); if (!now || `${now.id}/${libLang(now)}-${String(LIB.ch + 1).padStart(3, '0')}` !== want) return;
      $('lib-read').innerHTML = `<article class="lib-text"><p class="lib-kicker">${esc(L(b, 'title'))}</p><h2 class="lib-ch">${esc(d.title)}</h2>${d.html}` +
        `<p class="lib-end">${LIB.ch < chs.length - 1 ? `<button type="button" class="people-btn" data-ch="${LIB.ch + 1}">${esc(chs[LIB.ch + 1].t)} →</button>` : ''}</p></article>`;
      $('lib-read').scrollTop = 0;
      if (anchor) {
        LIB.anchor = null;
        const el = $('lib-read').querySelector('#v-' + CSS.escape(String(anchor).replace(/^\D+/, '').split(/[^0-9.a-z]/)[0]));
        if (el) { el.scrollIntoView({ block: 'start' }); $('lib-read').scrollTop -= 60; el.classList.add('is-hl'); }
      }
    }).catch(() => { $('lib-read').innerHTML = `<p class="scroll__msg">${tt.failed}</p>`; });
  }
  function applyLibLayers() {
    const box = $('lib-read');
    LAYERS.forEach(k => box.classList.toggle('hide-' + k, !S.layers[k]));
    if (!LAYERS.some(k => S.layers[k])) box.classList.remove('hide-text');
  }
  $('lib-side').addEventListener('click', e => {
    const bk = e.target.closest('[data-book]');
    if (bk) { LIB.book = bk.dataset.book || null; LIB.ch = null; renderLib(); libHash(); return; }
    if (e.target.closest('[data-about]')) { LIB.ch = null; LIB.toc = false; renderLib(); libHash(); $('view-lib').classList.add('is-reading-book'); return; }
    const ch = e.target.closest('[data-ch]');
    if (ch) { LIB.ch = +ch.dataset.ch; LIB.toc = false; renderLib(); libHash(); }
  });
  $('lib-read').addEventListener('click', e => {
    const ch = e.target.closest('[data-ch]');
    if (ch) { LIB.ch = +ch.dataset.ch; renderLib(); libHash(); return; }
    const fa = e.target.closest('sup.fn a');
    if (fa) { e.preventDefault(); const el = $('lib-read').querySelector('#fn-' + fa.dataset.fn); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
  });
  $('lib-layers').addEventListener('click', e => {
    const b = e.target.closest('button[data-layer]');
    if (!b || b.disabled) return;
    S.layers[b.dataset.layer] = !S.layers[b.dataset.layer];
    savePrefs();
    $('lib-layers').querySelectorAll('button[data-layer]').forEach(x => { if (!x.disabled) x.setAttribute('aria-pressed', S.layers[x.dataset.layer]); });
    applyLibLayers();
  });
  $('lib-prev').addEventListener('click', () => { LIB.ch--; renderLib(); libHash(); });
  $('lib-next').addEventListener('click', () => { LIB.ch++; renderLib(); libHash(); });
  $('lib-toc-btn').addEventListener('click', () => { LIB.toc = !LIB.toc; $('view-lib').classList.toggle('is-reading-book', !LIB.toc); });

  /* ——— язык ——— */
  function applyLang() {
    document.documentElement.lang = S.lang;
    document.querySelectorAll('[data-i18n]').forEach(el => { const v = t()[el.dataset.i18n]; if (typeof v === 'string') el.textContent = v; });
    document.querySelectorAll('.lang button').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === S.lang));
    musicLabel();
    document.querySelectorAll('[data-share]').forEach(b => { b.setAttribute('aria-label', t().share); b.title = t().share; });
    $('prev').setAttribute('aria-label', t().prev); $('next').setAttribute('aria-label', t().next); $('r-close').setAttribute('aria-label', t().close);
    const c = document.querySelector('.is-center');
    keepPlace(c ? c.id.slice(5) : '', renderRibbon);
    updateCenter();
    renderReader();
    if (S.tab) showTab(S.tab, false);
    mapRelang();
    if (S.tab === 'lib') renderLib();
  }
  document.querySelectorAll('.lang button').forEach(b => b.addEventListener('click', () => { S.lang = b.dataset.lang; savePrefs(); applyLang(); }));

  /* ——— фоновая музыка: «Prema Dhama», 8 частей по 10 мин, по кругу. Звук браузер разрешает только после
     действия пользователя, поэтому при включённой музыке она начинается с первого нажатия на странице. ——— */
  const MUSIC = Array.from({ length: 8 }, (_, i) => `assets/audio/prema-dhama-${i + 1}.mp3`);
  // Без сохранённого выбора музыка выключена — включается кнопкой ♪, а не первым касанием где угодно; выключили однажды —
  // сама больше не заиграет (владелец, 18.11.2026; отдельная отметка gl-music-off, её снимает только кнопка ♪).
  const M = { on: false, part: 0, time: 0, el: null, next: null, started: false, fade: 0 };
  try {
    const m = JSON.parse(localStorage.getItem('gl-music') || 'null');
    if (m) { M.on = m.on === true; M.part = (m.part | 0) % MUSIC.length; M.time = +m.time || 0; }
    if (localStorage.getItem('gl-music-off') === '1') M.on = false;
  } catch (e) { /* ничего */ }
  const musicBtn = $('music');
  function musicSave() { try { localStorage.setItem('gl-music', JSON.stringify({ on: M.on, part: M.part, time: M.el ? M.el.currentTime : M.time })); } catch (e) { /* ничего */ } }
  function musicLabel() {
    musicBtn.setAttribute('aria-pressed', M.on);
    musicBtn.setAttribute('aria-label', S.lang === 'en' ? (M.on ? 'Turn music off' : 'Turn music on') : (M.on ? 'Выключить музыку' : 'Включить музыку'));
    musicBtn.title = musicBtn.getAttribute('aria-label');
  }
  // Громкость — через Web Audio (GainNode): на iPhone громкость <audio> из кода не меняется, и без этого музыка
  // включалась сразу на полную. Нарастание медленное (≈ 8 с, по мягкой кривой), затухание при выключении — 0,6 с.
  let AC = null;
  function ac() {
    if (!AC) { const C = window.AudioContext || window.webkitAudioContext; if (C) { try { AC = new C(); } catch (e) { AC = null; } } }
    if (AC && AC.state === 'suspended') AC.resume().catch(() => {});
    return AC;
  }
  function gainOf(a) {
    if (a._g !== undefined) return a._g;
    a._g = null;
    const c = ac();
    if (c) { try { const src = c.createMediaElementSource(a), g = c.createGain(); g.gain.value = 0; src.connect(g); g.connect(c.destination); a.volume = 1; a._g = g; } catch (e) { a._g = null; } }
    return a._g;
  }
  function audioFor(i) { const a = new Audio(MUSIC[i]); a.preload = 'auto'; a.volume = 0; return a; }
  function fadeTo(a, v, ms, done) {
    clearInterval(M.fade); clearTimeout(M.fadeT);
    const g = gainOf(a);
    if (g) {
      const now = AC.currentTime, p = g.gain;
      p.cancelScheduledValues(now); p.setValueAtTime(p.value, now);
      if (v > p.value) p.setTargetAtTime(v, now, ms / 1000 / 3);  // нарастание — плавная кривая, без рывка в начале
      else p.linearRampToValueAtTime(v, now + ms / 1000);
      if (done) M.fadeT = setTimeout(done, ms);
      return;
    }
    const from = a.volume, t0 = performance.now();
    M.fade = setInterval(() => {
      const k = Math.min(1, (performance.now() - t0) / ms);
      a.volume = from + (v - from) * k;
      if (k === 1) { clearInterval(M.fade); if (done) done(); }
    }, 50);
  }
  const VOL = 0.35;
  function musicPlay() {
    if (!M.el) {
      M.el = audioFor(M.part);
      gainOf(M.el);  // звук — сразу через регулятор, иначе первые мгновения прозвучат громко
      M.el.currentTime = M.time;
      M.el.addEventListener('ended', musicNext);
      M.el.addEventListener('timeupdate', () => {
        if (!M.next && M.el.duration && M.el.duration - M.el.currentTime < 20) M.next = audioFor((M.part + 1) % MUSIC.length);
      });
    }
    ac();
    M.el.play().then(() => { M.started = true; fadeTo(M.el, VOL, 8000); }).catch(() => { M.started = false; });
  }
  function musicNext() {
    M.part = (M.part + 1) % MUSIC.length;
    const n = M.next || audioFor(M.part);
    M.next = null; M.el = null; M.time = 0;
    M.el = n;
    { const g = gainOf(n); if (g) g.gain.value = VOL; else n.volume = VOL; }
    n.addEventListener('ended', musicNext);
    n.addEventListener('timeupdate', () => {
      if (!M.next && n.duration && n.duration - n.currentTime < 20) M.next = audioFor((M.part + 1) % MUSIC.length);
    });
    n.play().catch(() => { /* ничего */ });
    musicSave();
  }
  function musicPause() { if (M.el) fadeTo(M.el, 0, 600, () => M.el && M.el.pause()); musicSave(); }
  musicBtn.addEventListener('click', e => {
    e.stopPropagation();
    if (M.on && !M.started) { musicPlay(); return; } // была включена, но браузер ждал нажатия
    M.on = !M.on; musicLabel(); musicSave();
    try { if (M.on) localStorage.removeItem('gl-music-off'); else localStorage.setItem('gl-music-off', '1'); } catch (e) { /* ничего */ }
    if (M.on) musicPlay(); else musicPause();
  });
  function firstGesture() {
    if (AC && AC.state === 'suspended') AC.resume().catch(() => {});  // звук через Web Audio iOS пускает только после касания
    if (M.on && !M.started) musicPlay();
  }
  ['pointerdown', 'keydown'].forEach(ev => document.addEventListener(ev, firstGesture, { capture: true }));
  setInterval(() => { if (M.el && !M.el.paused) musicSave(); }, 5000);
  window.addEventListener('pagehide', musicSave);
  musicLabel();
  if (M.on) musicPlay(); // если браузер разрешит — сразу, иначе с первого нажатия

  /* ——— раздел «Мир» ——— */
  GLWorld.init({
    lang: () => S.lang, esc, S, lilaList,
    goLila: id => { history.pushState({}, '', '#' + id); showTab('lilas'); openLila(id, true, true); },
    openPerson, openPlace: tag => { if ((S.places || {})[tag]) openPlace(tag); },
  });
  GLWorld.links().then(k => { S.wlinks = k; if (S.data && S.open && !S.reader) { const [, ev] = findEv(S.open); document.querySelectorAll('.card.is-open .books').forEach(b => { b.innerHTML = booksHtml(ev); }); if (lp && lp.ctl.open) lpFill(ev); } }).catch(() => {});
  window.addEventListener('popstate', () => {
    if (!S.data) return;
    const h = location.hash.slice(1);
    if (h === 'world' || h.startsWith('world/')) {
      const path = h.slice(6);
      if (S.tab !== 'world') { GLWorld.W.path = path; showTab('world', false); }
      else if (path !== GLWorld.W.path) GLWorld.show(path);
    } else if (S.tab === 'world' && !S.reader) showTab(TABS.includes(h) ? h : 'lilas', false);
  });

  /* ——— запуск: по умолчанию раскрыт эпизод «Явление Господа» и лила рождения ——— */
  const personsReady = fetch('data/persons.json?v=6755159a3-1798883289').then(r => r.json()).then(p => { S.persons = p; renderReader(); if (S.tab === 'people') renderPeopleList(); }).catch(() => { S.persons = {}; });
  fetch('data/places.json?v=6755159a3-1798883289').then(r => r.json()).then(p => { if (!S.places) S.places = p; }).catch(() => {});
  fetch('data/timeline.json?v=6755159a3-1798883289').then(r => r.json()).then(d => {
    S.data = d;
    const h = location.hash.slice(1);
    if (findEp(h)) S.ep = h;
    else {
      // телефон, новое поведение: без адреса лилы ничего не раскрываем — лист с писаниями выезжает, когда человек сам выберет лилу
      const def = 'ev-gaura-appearance', want = findEv(h)[0] ? h : null;
      S.open = want || (sheetMode() ? null : def); S.ep = findEv(want || def)[0].id;
    }
    S.tab = TABS.includes(h) ? h : h.startsWith('lib/') ? 'lib' : h.startsWith('map/') ? 'map' : h.startsWith('world/') ? 'world' : h.startsWith('people/') ? 'people' : 'lilas';
    if (h.startsWith('world/')) GLWorld.W.path = h.slice(6);
    if (h.startsWith('lib/')) { const [, b, n] = h.split('/'); LIB.book = b || null; LIB.ch = n ? +n - 1 : null; }
    applyLang();
    requestAnimationFrame(() => { centerOn(S.open || S.ep, false); updateCenter(); });
    if (h.startsWith('people/')) { const tag = '@' + h.slice(7); personsReady.then(() => { if ((S.persons || {})[tag]) openPerson(tag); }); }  // #people/<спутник>
  });

  /* ——— адрес открытого места и «Поделиться» ———
     Ссылка всегда ведёт на портал: harekrishna.info/apps/gaura-lila/#… . Там сайт стоит в рамке: портал передаёт раздел в адрес
     рамки, а мы сообщаем ему, что открыто сейчас, чтобы его адресная строка показывала то же (public/apps/frame-link.js портала). */
  const PORTAL = 'https://harekrishna.info';
  function placeHash() {
    const r = S.reader;
    if (r && r.mode === 'person') return '#people/' + r.tag.slice(1);
    if (r && r.mode === 'place') return '#map/' + r.tag.slice(1);
    if (r && r.mode === 'people' && r.person) return '#people/' + r.person.slice(1);
    if (r && r.mode === 'around') { const w = r.stack[r.stack.length - 1]; return w ? '#world/' + (typeof w === 'string' ? w : w.path) : '#' + r.id; }
    if (r && r.ev) return '#' + r.ev;
    if (S.tab === 'lilas') return '#' + (S.open || S.ep || '');
    if (S.tab === 'world') return GLWorld.hash();
    return /^#(lib|map)\//.test(location.hash) && location.hash.startsWith('#' + S.tab) ? location.hash : '#' + S.tab;
  }
  const shareUrl = () => PORTAL + (S.lang === 'en' ? '/en' : '') + '/apps/gaura-lila/' + placeHash();
  let shTimer = 0;
  function shareSay(text) {
    const el = $('share-note'); el.textContent = text; el.hidden = false;
    clearTimeout(shTimer); shTimer = setTimeout(() => { el.hidden = true; }, 3500);
  }
  async function share() {
    const url = shareUrl();
    // телефон — меню «Поделиться»; в рамке портала оно закрыто, поэтому там и на компьютере ссылка копируется
    if (navigator.share && window.self === window.top && matchMedia('(pointer: coarse)').matches) {
      try { await navigator.share({ title: t().title, url }); return; } catch (e) { if (e.name === 'AbortError') return; }
    }
    try { await navigator.clipboard.writeText(url); shareSay(t().shared); } catch (e) { window.prompt(t().share, url); }
  }
  document.addEventListener('click', e => { if (e.target.closest('[data-share]')) share(); });
  if (window.self !== window.top) {
    let last = '';
    setInterval(() => { if (!S.data) return; const h = placeHash(); if (h !== last) { last = h; window.parent.postMessage({ type: 'hk-frame-place', hash: h }, '*'); } }, 400);
    // человек вставил на портале другую ссылку в ту же вкладку
    window.addEventListener('message', e => {
      if (e.source !== window.parent || !e.data || e.data.type !== 'hk-frame-go' || !/^#[\w\/.%-]{1,200}$/.test(e.data.hash) || e.data.hash === last) return;
      history.replaceState(null, '', e.data.hash); location.reload();
    });
  }
})();
