/* Раздел «Мир» — эпоха Гауранги: статьи, быт, история, год за годом, кухня (site/README.md, «Мир»).
   Данные — data/world/*.json, собирает site/tools/build_world.py. Адреса: #world, #world/articles/<slug>, #world/portraits/<slug>, #world/lilas/<slug>, #world/things/<id>,
   #world/history/<id>, #world/years/<год>, #world/kitchen/<id>, #world/texts/<id>.
   Каждая страница — функция путь → {k, t, html}; её показывают и вкладка «Мир», и свиток поверх лилы («Что вокруг»). */
window.GLWorld = (function () {
  'use strict';
  const T = {
    ru: {
      title: 'Мир Гауранги', lead: 'Дома и дворы Навадвипы, дорога в Пури, рынок и кухня, цари и праздники — всё, что окружало лилы Господа. По житиям и свидетельствам эпохи.',
      articles: 'Статьи', articlesP: 'Прогулки по эпохе: дом Мишры, дорога в Пури, южные храмы', lilas: 'Лила целиком', lilasP: 'Один вечер со всех сторон: где, когда, кто рядом, что в руках и что в стране', openLila: 'К самой лиле', portraits: 'Портреты', portraitsP: 'Люди рядом с Господом: как жили, что говорили, чего мы о них не знаем', portrait: 'Портрет', things: 'Как это было', thingsP: 'Предметы, обычаи, ремёсла, природа — карточки по темам',
      years: 'Год за годом', yearsP: 'Где был Господь, кто правил, когда были праздники и затмения', kitchen: 'Кухня Махапрабху', kitchenP: 'Блюда из житий и как их готовить',
      history: 'Лица и события', historyP: 'История вокруг лил и сам фон эпохи', texts: 'Голоса эпохи', textsP: 'Наши переводы бенгальских поэм о жизни того времени', measures: 'Меры и деньги', measuresP: 'Каури, пана, тола, крош — в привычных величинах',
      did: 'Знаете ли вы?', another: 'Ещё одно', all: 'Все', find: 'Найти: лодка, пан, зонт…', nothing: 'Ничего не нашлось.', found: n => `Найдено: ${n}`,
      lv: { hagiography: 'по житиям', epoch: 'свидетельство эпохи', 'later-reconstruction': 'реконструкция по поздним данным' },
      how: 'Откуда мы это знаем', refs: 'В житиях', src: 'Источники', see: 'Рядом', inArts: 'В статьях', inLilas: 'В каких лилах', recipe: 'Рецепт',
      layerLila: 'История в лилах', layerCtx: 'Фон эпохи', faces: 'Лица', lilaP: 'События и люди, которых жития выводят рядом с Господом и Его спутниками.', ctxP: 'Правители, войны, корабли и строители времени — то, что происходило вокруг. В самих лилах эти люди не действуют.',
      facesLila: 'Встречаются в лилах', disp: 'Другие версии', who: 'Лица', where: 'Места', when: 'Когда', events: 'События',
      thatYear: 'Этот год целиком', at: 'Где Господь', ruled: 'Кто правил', feasts: 'Праздники', ecl: 'Затмения', happened: 'Что происходило', lilasY: 'Лилы этого года', noEv: 'В нашей хронике событий на этот год нет.',
      newR: 'в этот год сменился', eclK: { lunar: 'лунное', solar: 'солнечное' }, seen: (a, b) => `видно с ${a} до ${b}`, maxAt: 'середина в', adhika: 'Дополнительный месяц', hera: 'По юлианскому календарю. Даты рассчитаны нами по титхи; у альманахов того времени могли расходиться на день.',
      yearsLead: 'Выберите год — и увидите, чем он был для Навадвипы, Пури и всей Индии.', rulersT: 'Таблица правителей', rulersNote: 'Золотом отмечены годы, когда правитель сменился. Годы правления в источниках спорны в пределах года-двух.', yr: 'Год', ages: a => a < 0 ? '' : a === 0 ? 'год явления Господа' : `Господу ${a} ${a % 10 === 1 && a !== 11 ? 'год' : a % 10 > 1 && a % 10 < 5 && (a < 10 || a > 20) ? 'года' : 'лет'}`,
      served: 'Где подают', ing: 'Что нужно', cook: 'Как готовить', offer: 'Предложение Господу', notes: 'Заметки', msrc: 'Откуда способ', ours: 'Способ наш — ещё не проверен', card: 'О самом блюде',
      ourTr: 'Наш перевод', about: 'О поэме', cmA: '«Чанди-мангал» Мукундарама Чакраварти, около 1590 года. Поэт кланяется Шри Чайтанье в начале книги, но сама поэма не вайшнавская: она о богине Чанди, о купцах и охотниках. Мы читаем её не как писание, а как лучшее описание бенгальской жизни того века — вместе с рыбным рынком, свадьбами и плаванием к морю.', spA: '«Шунья-пурана» — старинная книга культа Дхармы, не вайшнавская. Из неё взята только глава о рисе: год земледельца, плуг, жатва и названия сортов.',
      cm: 'Мукундарам, «Чанди-мангал»', sp: '«Шунья-пурана»', mFrom: 'Сколько', mUnit: 'Мера', mEq: 'Это', money: 'Деньги', weight: 'Вес', volume: 'Объём', length: 'Длина', time: 'Время', mNote: 'Меры в разных краях и книгах расходились; мы берём бенгальские и орисские значения. Пересчёт приблизительный.',
      around: 'Что вокруг', aroundT: 'Что вокруг этой лилы', aThings: 'Быт и обычаи', aHist: 'История рядом', aPts: 'Кто здесь', aArts: 'Почитать', aYear: y => `${y} год: кто правил, праздники, небо`, more: n => `Ещё ${n}`, back: '‹ Назад', toWorld: 'Мир', min: n => `${n} мин`, loading: 'Загружаю…', failed: 'Не удалось загрузить. Проверьте интернет и попробуйте ещё раз.', gone: 'Такой страницы нет.',
      credits: 'Чьи это изображения и звуки', creditsP: 'Картины и гравюры — в общественном достоянии или под свободными лицензиями; многие сделаны позже эпохи Господа и даны, чтобы представить облик вещей.', listen: 'Послушать', book: 'Вся книга в PDF ↗', kinds: { political: 'власть', war: 'война', religious: 'вера', building: 'строительство', cultural: 'книги и искусство', foreign: 'чужеземцы', natural: 'природа', economic: 'хозяйство' },
    },
    en: {
      title: 'The World of Gauranga', lead: 'The houses and courtyards of Navadvipa, the road to Puri, market and kitchen, kings and festivals — all that surrounded the Lord’s pastimes. From the biographies and the evidence of the age.',
      articles: 'Articles', articlesP: 'Walks through the age: the Mishra house, the road to Puri, the southern temples', lilas: 'A pastime in full', lilasP: 'One evening from every side: where, when, who was there, what they carried, what went on in the land', openLila: 'To the pastime itself', portraits: 'Portraits', portraitsP: 'The people beside the Lord: how they lived, what they said, what we do not know of them', portrait: 'Portrait', things: 'How it was', thingsP: 'Objects, customs, crafts, nature — cards by theme',
      years: 'Year by year', yearsP: 'Where the Lord was, who ruled, when the festivals and eclipses fell', kitchen: 'Mahaprabhu’s Kitchen', kitchenP: 'Dishes from the biographies and how to cook them',
      history: 'People and events', historyP: 'History around the pastimes, and the backdrop of the age', texts: 'Voices of the age', textsP: 'Our translations of Bengali poems about life in those times', measures: 'Measures and money', measuresP: 'Kauri, pana, tola, krosha — in familiar units',
      did: 'Did you know?', another: 'Another one', all: 'All', find: 'Find: boat, betel, umbrella…', nothing: 'Nothing found.', found: n => `Found: ${n}`,
      lv: { hagiography: 'from the biographies', epoch: 'evidence of the period', 'later-reconstruction': 'reconstructed from later data' },
      how: 'How we know this', refs: 'In the biographies', src: 'Sources', see: 'Nearby', inArts: 'In the articles', inLilas: 'In these pastimes', recipe: 'Recipe',
      layerLila: 'History in the pastimes', layerCtx: 'Backdrop of the age', faces: 'People', lilaP: 'Events and people whom the biographies show beside the Lord and His associates.', ctxP: 'Rulers, wars, ships and builders of the time — what was happening around. These people do not act in the pastimes themselves.',
      facesLila: 'Appear in the pastimes', disp: 'Other versions', who: 'People', where: 'Places', when: 'When', events: 'Events',
      thatYear: 'The whole of this year', at: 'Where the Lord was', ruled: 'Who ruled', feasts: 'Festivals', ecl: 'Eclipses', happened: 'What happened', lilasY: 'Pastimes of this year', noEv: 'Our chronicle has no events for this year.',
      newR: 'changed this year', eclK: { lunar: 'lunar', solar: 'solar' }, seen: (a, b) => `visible from ${a} to ${b}`, maxAt: 'middle at', adhika: 'Extra month', hera: 'Julian calendar. We calculated the dates from the tithis; almanacs of the time may have differed by a day.',
      yearsLead: 'Choose a year to see what it was for Navadvipa, Puri and all of India.', rulersT: 'Table of rulers', rulersNote: 'Gold marks the years when the ruler changed. Regnal years are disputed in the sources by a year or two.', yr: 'Year', ages: a => a < 0 ? '' : a === 0 ? 'the year of the Lord’s advent' : `the Lord is ${a}`,
      served: 'Where it is served', ing: 'You need', cook: 'How to cook', offer: 'Offering to the Lord', notes: 'Notes', msrc: 'Source of the method', ours: 'The method is ours — not tested yet', card: 'About the dish itself',
      ourTr: 'Our translation', about: 'About the poem', cmA: 'The Chandi-mangal of Mukundarama Chakravarti, c. 1590. The poet bows to Sri Chaitanya at the opening, but the poem itself is not Vaishnava: it is about the goddess Chandi, merchants and hunters. We read it not as scripture but as the best description of Bengali life in that century — fish market, weddings, the voyage to the sea and all.', spA: 'The Shunya Purana is an old book of the Dharma cult, not a Vaishnava one. Only its chapter on rice is taken here: the farmer’s year, the plough, the harvest and the names of the varieties.',
      cm: 'Mukundarama, Chandi-mangal', sp: 'Shunya Purana', mFrom: 'How many', mUnit: 'Unit', mEq: 'That is', money: 'Money', weight: 'Weight', volume: 'Volume', length: 'Length', time: 'Time', mNote: 'Measures differed from region to region and book to book; we use Bengali and Orissan values. The conversion is approximate.',
      around: 'Around it', aroundT: 'Around this pastime', aThings: 'Daily life and customs', aHist: 'History nearby', aPts: 'Who is here', aArts: 'To read', aYear: y => `${y}: who ruled, festivals, the sky`, more: n => `${n} more`, back: '‹ Back', toWorld: 'World', min: n => `${n} min`, loading: 'Loading…', failed: 'Could not load. Check the connection and try again.', gone: 'There is no such page.',
      credits: 'Whose images and sounds these are', creditsP: 'The paintings and prints are in the public domain or freely licensed; many were made after the Lord’s time and are shown to give an idea of how things looked.', listen: 'Listen', book: 'The whole book as a PDF ↗', kinds: { political: 'power', war: 'war', religious: 'faith', building: 'building', cultural: 'books and arts', foreign: 'foreigners', natural: 'nature', economic: 'economy' },
    },
  };
  let A = null;            // то, что даёт app.js: lang(), esc, lilaList, goLila, openPerson, openPlace, S
  const t = () => T[A.lang()];
  const cache = {};
  const W = { path: '', q: '', did: 0, note: null };

  function get(name) {
    if (!cache[name]) {
      cache[name] = fetch(`data/world/${name}.json?v=6755159a3-1798883289`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(e => { delete cache[name]; throw e; });
    }
    return cache[name];
  }
  const L = name => get(`${name}.${A.lang()}`);
  const esc = s => A.esc(s == null ? '' : s);
  const a = (path, html, cls) => `<a href="#world${path ? '/' + path : ''}" data-w="${path}"${cls ? ` class="${cls}"` : ''}>${html}</a>`;
  const sec = (title, body, cls) => body ? `<section class="w-sec${cls ? ' ' + cls : ''}"><h3>${title}</h3>${body}</section>` : '';
  const more = (title, body) => body ? `<details class="w-more"><summary>${title}</summary><div>${body}</div></details>` : '';
  const list = arr => arr && arr.length ? `<ul class="w-refs">${arr.map(x => `<li>${x}</li>`).join('')}</ul>` : '';
  const credit = m => { const w = esc((A.lang() === 'en' && m.author_en) || m.author), l = esc(m.license); return `${w}${w && l ? ' · ' : ''}${m.url ? `<a href="${esc(m.url)}" target="_blank" rel="noopener">${l || '↗'}</a>` : l}`; };
  const figure = (m, big) => `<figure class="w-fig${big ? ' w-fig--big' : ''}"><img src="${m.src}" width="${m.w}" height="${m.h}" alt="" loading="lazy" decoding="async"><figcaption>${credit(m)}</figcaption></figure>`;

  function thingTile(x) {
    return a('things/' + x.id, `${x.i ? `<img src="${x.i}" alt="" loading="lazy" decoding="async">` : ''}<span class="w-tile__t">${esc(x.t)}</span><span class="w-tile__p">${esc(x.p)}</span>`, 'w-tile' + (x.i ? ' has-img' : ''));
  }
  function linkRows(rows) { return `<ul class="w-rows">${rows.map(([p, title, sub]) => `<li>${a(p, `<b>${title}</b>${sub ? `<span>${sub}</span>` : ''}`)}</li>`).join('')}</ul>`; }
  async function thingRows(ids) { const I = await L('index'), m = I.map || (I.map = new Map(I.things.map(x => [x.id, x]))); return ids.map(i => m.get(i)).filter(Boolean); }
  const inlineThings = xs => xs.length ? `<p class="w-chips">${xs.map(x => a('things/' + x.id, esc(x.t))).join('')}</p>` : '';

  /* ——— страницы ——— */
  async function home() {
    const I = await L('index'), tt = t(), n = I.n;
    const did = I.things.filter(x => x.h), d = did[W.did % did.length], full = (await L('things-' + d.r))[d.id];
    const door = (p, title, sub, count, img) => a(p, `${img ? `<img src="${img}" alt="" loading="lazy" decoding="async">` : ''}<span class="w-door__b"><b>${title}${count ? ` <i>${count}</i>` : ''}</b><span>${sub}</span></span>`, 'w-door' + (img ? ' has-img' : ''));
    const pic = s => (I.articles.find(x => x.s === s) || {}).i, thing = id => (I.things.find(x => x.id === id) || {}).i;
    return { k: '', t: tt.title, home: 1, html: `<p class="w-lead">${tt.lead}</p>
      <div class="w-doors">
        ${door('articles', tt.articles, tt.articlesP, n.articles, pic('day-in-navadvipa') || pic('mishra-house'))}
        ${door('history', tt.history, tt.historyP, n.lila + n.context, thing('mc-sultan-gauda'))}
        ${door('years', tt.years, tt.yearsP, '1486–1534', pic('puri-prataparudra'))}
        ${door('things', tt.things, tt.thingsP, n.things, pic('crafts-trades') || thing('mc-monsoon'))}
        ${door('portraits', tt.portraits, tt.portraitsP, n.portraits)}
        ${I.lilas.length ? door('lilas', tt.lilas, tt.lilasP) : ''}
        ${door('kitchen', tt.kitchen, tt.kitchenP, n.kitchen)}
        ${door('texts', tt.texts, tt.textsP)}
        ${door('measures', tt.measures, tt.measuresP)}
      </div>
      <section class="w-did"><h3>${tt.did}</h3><h4>${a('things/' + d.id, esc(d.t))}</h4>${full.html}<p><button type="button" class="w-btn" data-wa="did">${tt.another}</button></p></section>
      <p class="w-foot">${a('credits', tt.credits)}</p>` };
  }
  async function articles(slug) {
    const I = await L('index'), tt = t();
    if (!slug) return { k: tt.title, t: tt.articles, html: `<div class="w-arts">${I.articles.map(x => a('articles/' + x.s, `${x.i ? `<img src="${x.i}" alt="" loading="lazy" decoding="async">` : ''}<span><b>${esc(x.t)}</b><span>${esc(x.p)}</span><i>${tt.min(x.n)}</i></span>`, 'w-art' + (x.i ? ' has-img' : ''))).join('')}</div>` };
    const i = I.articles.findIndex(x => x.s === slug);
    if (i < 0) return null;
    const d = await L('article-' + slug), nx = I.articles[(i + 1) % I.articles.length];
    const figs = d.img || [];
    let h = d.html;
    // первая картинка — под вступлением, остальные — перед следующими разделами
    figs.slice(1).forEach((m, k) => { let c = 0; h = h.replace(/<h3>/g, s => (++c === 2 + k * 2 ? figure(m) + s : s)); });
    return { k: a('articles', tt.articles), t: d.t, html: `<div class="w-text article">${figs[0] ? figure(figs[0], 1) : ''}${h}</div>` +
      sec(tt.see, inlineThings(await thingRows(d.things))) + `<p class="w-next">${a('articles/' + nx.s, esc(nx.t) + ' →')}</p>` };
  }
  const ptRow = x => ['portraits/' + x.s, esc(x.t), esc(x.p)];
  // портреты и разборы лил устроены одинаково
  const story = (sect, file) => async slug => {
    const I = await L('index'), tt = t(), xs = I[sect];
    if (!slug) return { k: tt.title, t: tt[sect], html: `<p class="w-lead">${tt[sect + 'P']}.</p>` + linkRows(xs.map(x => [sect + '/' + x.s, esc(x.t), esc(x.p)])) };
    const i = xs.findIndex(x => x.s === slug);
    if (i < 0) return null;
    const d = await L(file + slug), H = await L('history'), nx = xs.length > 1 && xs[(i + 1) % xs.length];
    return { k: a(sect, tt[sect]), t: d.t, html: `<div class="w-text article">${d.html}</div>` + (d.ev ? sec(tt.openLila, A.lilaList([d.ev])) : '') +
      (d.tags.length ? sec(tt.who, `<p class="w-chips">${d.tags.map(([n, tag]) => `<button type="button" data-w-person="${tag}">${esc(n)}</button>`).join('')}</p>`) : '') +
      (d.hist.length ? sec(tt.aHist, linkRows(d.hist.map(k => H.events[k] ? evRow([k, H.events[k]]) : ['history/' + k, esc(H.persons[k].t), esc(H.persons[k].role)]))) : '') +
      sec(tt.see, inlineThings(await thingRows(d.things))) + (nx ? `<p class="w-next">${a(sect + '/' + nx.s, esc(nx.t) + ' →')}</p>` : '') };
  };
  const portraits = story('portraits', 'portrait-'), lilas = story('lilas', 'lila-');
  const norm = s => s.toLowerCase().replace(/ё/g, 'е');
  function thingGrid(I) {
    const q = norm(W.q.trim()), r = W.rub || '', xs = I.things.filter(x => (q ? norm(x.t + ' ' + x.p).includes(q) : !r || x.r === r));
    const groups = q || r ? [[q ? t().found(xs.length) : '', xs]] : I.rubrics.map(([k, n]) => [n, xs.filter(x => x.r === k).sort((x, y) => (y.i ? 1 : 0) - (x.i ? 1 : 0)).slice(0, 6), k, xs.filter(x => x.r === k).length]);
    return xs.length ? groups.map(([n, l, k, c]) => (n ? `<h3 class="w-gh">${esc(n)}</h3>` : '') + `<div class="w-tiles">${l.map(thingTile).join('')}</div>` + (k ? `<p class="w-all">${a('things/in/' + k, `${t().all} · ${c} →`)}</p>` : '')).join('') : `<p class="scroll__msg">${t().nothing}</p>`;
  }
  async function things(id, rub) {
    const I = await L('index'), tt = t();
    if (!id || id === 'in') {
      W.rub = id === 'in' ? rub : '';
      const chips = [['', tt.all]].concat(I.rubrics).map(([k, n]) => a(k ? 'things/in/' + k : 'things', esc(n), W.rub === k ? 'is-on' : '')).join('');
      return { k: tt.title, t: tt.things, html: `<div class="w-tools"><input type="search" class="w-q" id="w-q" autocomplete="off" placeholder="${tt.find}" aria-label="${tt.find}" value="${esc(W.q)}"><p class="w-chips">${chips}</p></div><div id="w-grid">${thingGrid(I)}</div>` };
    }
    const x = I.things.find(y => y.id === id);
    if (!x) return null;
    const d = (await L('things-' + x.r))[id], rn = (I.rubrics.find(r => r[0] === x.r) || [])[1];
    const arts = d.arts.map(s => I.articles.find(y => y.s === s)).filter(Boolean);
    return { k: a('things', tt.things) + ' · ' + a('things/in/' + x.r, esc(rn)), t: d.t, html:
      `<div class="w-text">${d.img[0] ? figure(d.img[0], 1) : ''}${d.html}${d.aud.map(m => `<figure class="w-aud"><figcaption>${tt.listen} · ${credit(m)}</figcaption><audio controls preload="none" src="${m.src}"></audio></figure>`).join('')}${d.img.slice(1).map(m => figure(m)).join('')}</div>` +
      (d.rec.length ? `<p>${d.rec.map(r => a('kitchen/' + r, tt.recipe + ' →', 'w-btn')).join(' ')}</p>` : '') +
      (d.lilas.length ? sec(tt.inLilas, A.lilaList(d.lilas)) : '') +
      more(`${tt.how} · <i>${tt.lv[d.ev]}</i>`, (d.note ? `<p>${d.note}</p>` : '') + (d.refs.length ? `<h4>${tt.refs}</h4>${list(d.refs)}` : '') + (d.src.length ? `<h4>${tt.src}</h4>${list(d.src)}` : '')) +
      sec(tt.see, inlineThings(await thingRows(d.see))) + (arts.length ? sec(tt.inArts, linkRows(arts.map(y => ['articles/' + y.s, esc(y.t)]))) : '') };
  }
  const evRow = ([id, e]) => ['history/' + id, esc(e.t), `${esc(e.d)} · ${t().kinds[e.k]}`];
  async function history(id) {
    const H = await L('history'), tt = t();
    const tabs = cur => `<p class="w-chips">${[['history', tt.layerLila], ['history/context', tt.layerCtx], ['history/people', tt.faces]].map(([p, n]) => a(p, n, p === cur ? 'is-on' : '')).join('')}</p>`;
    if (!id || id === 'context') {
      const lay = id ? 'context' : 'lila', evs = Object.entries(H.events).filter(([, e]) => e.l === lay).sort((x, y) => x[1].y - y[1].y);
      return { k: tt.title, t: tt.history, html: tabs(id ? 'history/context' : 'history') + `<p class="w-lead">${id ? tt.ctxP : tt.lilaP}</p>` + linkRows(evs.map(evRow)) };
    }
    if (id === 'people') {
      const g = lay => Object.entries(H.persons).filter(([, p]) => p.l === lay).map(([i, p]) => ['history/' + i, esc(p.t.split(' (')[0]), esc([p.role, p.life].filter(Boolean).join(' · '))]);
      return { k: tt.title, t: tt.history, html: tabs('history/people') + sec(tt.facesLila, linkRows(g('lila'))) + sec(tt.layerCtx, linkRows(g('context'))) };
    }
    const e = H.events[id], p = H.persons[id];
    if (e) {
      const yr = e.y >= 1486 && e.y <= 1534 ? `<p>${a('years/' + e.y, tt.thatYear + ' →', 'w-btn')}</p>` : '';
      return { k: a(e.l === 'lila' ? 'history' : 'history/context', e.l === 'lila' ? tt.layerLila : tt.layerCtx), t: e.t, sub: e.d, html: `<div class="w-text">${e.html}</div>${yr}` +
        (e.who.length ? sec(tt.who, `<p class="w-chips">${e.who.map(([n, to]) => !to ? `<span>${esc(n)}</span>` : to[0] === '@' ? `<button type="button" data-w-person="${to}">${esc(n)}</button>` : a(to, esc(n))).join('')}</p>`) : '') +
        (e.where.length ? sec(tt.where, `<p class="w-chips">${e.where.map(([n, tag]) => `<button type="button" data-w-place="${tag}">${esc(n)}</button>`).join('')}</p>`) : '') +
        (e.lilas.length ? sec(tt.inLilas, A.lilaList(e.lilas)) : '') + sec(tt.see, inlineThings(await thingRows(e.see))) +
        more(tt.how, (e.disp ? `<h4>${tt.disp}</h4><p>${e.disp}</p>` : '') + (e.refs.length ? `<h4>${tt.refs}</h4>${list(e.refs)}` : '') + `<h4>${tt.src}</h4>${list(e.src)}`) };
    }
    if (p) return { k: a('history/people', tt.faces), t: p.t, sub: [p.role, p.life].filter(Boolean).join(' · '), html: `<div class="w-text">${p.html}</div>` + (p.pt ? `<p>${a('portraits/' + p.pt, tt.portrait + ' →', 'w-btn')}</p>` : '') + (p.tag ? `<p><button type="button" class="w-btn" data-w-person="${p.tag}">${tt.inLilas} →</button></p>` : '') +
      sec(tt.events, linkRows(p.ev.map(i => evRow([i, H.events[i]])))) + more(tt.src, list(p.src)) };
    return null;
  }
  async function years(id) {
    const Y = await L('years'), tt = t(), ys = Object.keys(Y.years);
    if (!id) return { k: tt.title, t: tt.years, html: `<p class="w-lead">${tt.yearsLead}</p><div class="w-years">${ys.map(y => a('years/' + y, `<b>${y}</b><span>${esc(Y.years[y].at)}</span>`)).join('')}</div><p class="w-all">${a('years/rulers', tt.rulersT + ' →')}</p>` };
    if (id === 'rulers') return { k: a('years', tt.years), t: tt.rulersT, html: `<p class="w-lead">${tt.rulersNote}</p><div class="tbl w-rulers"><table><tr><th>${tt.yr}</th><th>${tt.at}</th>${Y.powers.map(p => `<th>${esc(p)}</th>`).join('')}</tr>${ys.map(y => `<tr><th>${a('years/' + y, y)}</th><td>${esc(Y.years[y].at)}</td>${Y.years[y].r.map(([n, c]) => `<td${c ? ' class="is-new"' : ''}>${esc(n)}</td>`).join('')}</tr>`).join('')}</table></div>` };
    const d = Y.years[id];
    if (!d) return null;
    const y = +id, H = await L('history');
    const evs = Object.entries(H.events).filter(([, e]) => e.y <= y && (e.to || e.y) >= y && (e.to || e.y) - e.y <= 12).sort((p, q) => (p[1].l === 'lila' ? 0 : 1) - (q[1].l === 'lila' ? 0 : 1) || p[1].y - q[1].y);
    const lilas = A.S.data.episodes.flatMap(ep => ep.events).filter(e => e.years && e.years[0] <= y && e.years[1] >= y && e.years[1] - e.years[0] <= 2).map(e => e.id);
    const ecl = d.e.map(e => `<li>${e.d} — ${e.t} ${tt.eclK[e.k]}${e.max ? `, ${tt.maxAt} ${e.max}` : ''}${e.seen ? `; ${tt.seen(e.seen[0], e.seen[1])}` : ''}${e.hv ? ` · ${a('history/' + e.hv, '→')}` : ''}</li>`).join('');
    return { k: a('years', tt.years), t: id, sub: tt.ages(y - 1486), html:
      `<nav class="w-ynav">${y > 1486 ? a('years/' + (y - 1), '← ' + (y - 1)) : '<span></span>'}${y < 1534 ? a('years/' + (y + 1), (y + 1) + ' →') : '<span></span>'}</nav>
      <p class="w-at"><span>${tt.at}</span><b>${esc(d.at)}</b></p>` +
      sec(tt.happened, evs.length ? linkRows(evs.map(evRow)) : `<p>${tt.noEv}</p>`) +
      sec(tt.ruled, `<dl class="w-rule">${Y.powers.map((p, i) => d.r[i][0] === '—' ? '' : `<div${d.r[i][1] ? ' class="is-new"' : ''}><dt>${esc(p)}</dt><dd>${esc(d.r[i][0])}${d.r[i][1] ? `<i>${tt.newR}</i>` : ''}</dd></div>`).join('')}</dl><p class="w-all">${a('years/rulers', tt.rulersT + ' →')}</p>`) +
      sec(tt.feasts, `<ul class="w-feasts">${d.f.map(f => `<li><b>${f[3]}</b><span>${esc(f[2])}<i>${f[4]}</i></span></li>`).join('')}</ul>${d.m.length ? `<p>${tt.adhika}: ${esc(d.m.join(', '))}</p>` : ''}<p class="w-small">${tt.hera}</p>`) +
      (ecl ? sec(tt.ecl, `<ul class="w-refs">${ecl}</ul>`) : '') +
      (lilas.length ? more(`${tt.lilasY} · ${lilas.length}`, A.lilaList(lilas)) : '') };
  }
  async function kitchen(id) {
    const K = await L('kitchen'), tt = t();
    if (!id) return { k: tt.title, t: tt.kitchen, html: `<p class="w-lead">${tt.kitchenP}.</p>` + linkRows(Object.entries(K).map(([i, r]) => ['kitchen/' + i, esc(r.t), r.served.map(s => esc(s[0])).slice(0, 3).join(' · ')])) };
    const r = K[id];
    if (!r) return null;
    return { k: a('kitchen', tt.kitchen), t: r.t, html: `<div class="w-text">${r.i ? figure(r.i, 1) : ''}${r.from ? `<p>${r.from}</p>` : ''}</div>` +
      (r.ours ? `<div class="w-warn"><b>${tt.ours}</b><p>${r.ours}</p></div>` : '') +
      sec(tt.ing, `<ul class="w-ing">${r.ing.map(([n, q]) => `<li><span>${n}</span>${q ? `<b>${esc(q)}</b>` : ''}</li>`).join('')}</ul>`) +
      sec(tt.cook, `<ol class="w-how">${r.how.map(s => `<li>${s}</li>`).join('')}</ol>`) + (r.offer ? sec(tt.offer, `<p>${r.offer}</p>`) : '') +
      sec(tt.served, `<ul class="w-refs">${r.served.map(([p, s]) => `<li><b>${esc(p)}</b> — ${s}</li>`).join('')}</ul>`) +
      more(tt.notes, (r.notes ? `<p>${r.notes}</p>` : '') + (r.src ? `<h4>${tt.msrc}</h4><p>${r.src}</p>` : '')) + (r.card ? `<p>${a('things/' + r.card, tt.card + ' →', 'w-btn')}</p>` : '') };
  }
  async function texts(id) {
    const I = await L('index'), tt = t(), of = b => linkRows(I.texts.filter(x => x.b === b).map(x => ['texts/' + x.s, esc(x.t)]));
    if (!id) return { k: tt.title, t: tt.texts, html: sec(tt.cm, `<p>${tt.cmA}</p>${of('chandi-mangal')}`) + sec(tt.sp, `<p>${tt.spA}</p>${of('shunya-purana')}`) };
    const i = I.texts.findIndex(x => x.s === id);
    if (i < 0) return null;
    const d = await L('text-' + id), nx = I.texts[i + 1], cm = d.b === 'chandi-mangal';
    return { k: a('texts', tt.texts), t: d.t, sub: `${cm ? tt.cm : tt.sp} · ${tt.ourTr}`, html: more(tt.about, `<p>${cm ? tt.cmA : tt.spA}</p>`) + `<div class="w-text w-poem">${d.html}</div>` + (nx ? `<p class="w-next">${a('texts/' + nx.s, esc(nx.t) + ' →')}</p>` : '') };
  }
  const num = v => (v >= 100 ? Math.round(v) : v >= 1 ? Math.round(v * 100) / 100 : +v.toPrecision(2)).toLocaleString(A.lang() === 'ru' ? 'ru-RU' : 'en-GB');
  async function measures() {
    const U = await get('units'), tt = t(), ks = ['money', 'weight', 'volume', 'length', 'time'].filter(k => U[k] && U[k].units);
    W.mk = W.mk && ks.includes(W.mk) ? W.mk : ks[0];
    const g = U[W.mk]; W.mu = g.units.some(u => u.id === W.mu) ? W.mu : g.units[Math.min(1, g.units.length - 1)].id;
    return { k: tt.title, t: tt.measures, html: `<p class="w-chips">${ks.map(k => `<button type="button" data-wa="mk:${k}"${k === W.mk ? ' class="is-on"' : ''}>${tt[k]}</button>`).join('')}</p>
      <p class="w-calc"><label>${tt.mFrom}<input type="number" id="w-mn" min="0" step="any" inputmode="decimal" value="${W.mn || 1}"></label><label>${tt.mUnit}<select id="w-mu">${g.units.map(u => `<option value="${u.id}"${u.id === W.mu ? ' selected' : ''}>${esc(u[A.lang()])}</option>`).join('')}</select></label></p><div id="w-mout">${calc(U)}</div><p class="w-small">${tt.mNote}</p>` };
  }
  function calc(U) {
    const g = U[W.mk], u = g.units.find(x => x.id === W.mu), base = (W.mn || 1) * u.base, en = A.lang() === 'en';
    const rows = g.units.filter(x => x !== u).map(x => [x.card ? a('things/' + x.card, esc(x[A.lang()])) : esc(x[A.lang()]), num(base / x.base)]);
    if (W.mk === 'weight') rows.push([en ? 'grams' : 'граммы', num(base)], [en ? 'kilograms' : 'килограммы', num(base / 1000)]);
    if (W.mk === 'length' && g.base === 'm') rows.push([en ? 'metres' : 'метры', num(base)], [en ? 'kilometres' : 'километры', num(base / 1000)]);
    if (W.mk === 'money') (g.anchors || []).forEach(x => { const q = base / x.kauri; if (q >= 0.2) rows.push([esc(x[A.lang()]), '≈ ' + num(q)]); });
    return `<dl class="w-rule">${rows.map(([n, v]) => `<div><dt>${n}</dt><dd>${v}</dd></div>`).join('')}</dl>`;
  }
  async function credits() {
    const I = await L('index'), tt = t(), seen = new Set(), rows = [];
    for (const [r] of I.rubrics) for (const x of Object.values(await L('things-' + r))) for (const m of x.img.concat(x.aud)) if (!seen.has(m.src)) { seen.add(m.src); rows.push(`<li>${m.s ? `<img src="${m.s}" alt="" loading="lazy">` : ''}<span>${esc(x.t)}<br>${credit(m)}</span></li>`); }
    return { k: tt.title, t: tt.credits, html: `<p class="w-lead">${tt.creditsP}</p><ul class="w-credits">${rows.join('')}</ul>` };
  }
  const PAGES = { articles, portraits, lilas, things, history, years, kitchen, texts, measures, credits };
  function page(path) {
    const [s, x, y] = path.split('/');
    return !s ? home() : Object.prototype.hasOwnProperty.call(PAGES, s) ? PAGES[s](x, y) : Promise.resolve(null);
  }

  /* ——— вкладка «Мир» ——— */
  const box = () => document.getElementById('w-body');
  let tok = 0;
  async function render(keep) {
    const my = ++tok, path = W.path, el = box(), top = keep ? el.scrollTop : 0;
    if (!keep) el.innerHTML = `<p class="scroll__msg">${t().loading}</p>`;
    let p, err = false;
    try { p = await page(path); } catch (e) { err = true; }
    if (my !== tok) return;
    if (!p) { el.innerHTML = `<p class="scroll__msg">${err ? t().failed : t().gone}</p><p class="w-all">${a('', t().title)}</p>`; return; }
    el.innerHTML = `<div class="w-page${p.home ? ' w-page--home' : ''}"><header class="w-head">${path ? `<p class="w-crumb">${a('', t().toWorld)}${p.k && p.k !== t().title ? ' · ' + p.k : ''}</p>` : ''}<h2>${esc(p.t)}</h2>${p.sub ? `<p class="w-sub">${esc(p.sub)}</p>` : ''}</header>${p.html}</div>`;
    el.scrollTop = top;
  }
  function go(path, push) {
    const same = path === W.path;
    if (!same) { const st = history_().state || {}; if (push) { history_().replaceState(Object.assign({}, st, { glWTop: box().scrollTop }), '', location.href); history_().pushState({}, '', '#world' + (path ? '/' + path : '')); } }
    W.path = path;
    if (!path.startsWith('things') || path.split('/')[1]) W.q = '';
    return render();
  }
  const history_ = () => window.history;
  function show(path) { // вкладка открыта: из адреса или с последнего места
    if (path != null) W.path = path;
    return render();
  }
  function hash() { return '#world' + (W.path ? '/' + W.path : ''); }

  function click(e, open) { // общие для вкладки и свитка
    const w = e.target.closest('[data-w]');
    if (w) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); open(w.dataset.w); return; }
    const p = e.target.closest('[data-w-person]'); if (p) { A.openPerson(p.dataset.wPerson); return; }
    const pl = e.target.closest('[data-w-place]'); if (pl) { A.openPlace(pl.dataset.wPlace); return; }
    const fn = e.target.closest('sup.fn a'); if (fn) { e.preventDefault(); const el = e.currentTarget.querySelector('#fn-' + fn.dataset.fn); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
  }
  function init(api) {
    A = api;
    W.did = Math.floor(Date.now() / 864e5); // каждый день — другая
    const el = box();
    el.addEventListener('click', e => {
      const g = e.target.closest('[data-goto-lila]'); if (g) { A.goLila(g.dataset.gotoLila); return; }
      const b = e.target.closest('[data-wa]');
      if (b) { const v = b.dataset.wa; if (v === 'did') W.did += 7; if (v.startsWith('mk:')) W.mk = v.slice(3); render(true); return; }
      click(e, p => go(p, true));
    });
    let tm = 0;
    el.addEventListener('input', e => {
      if (e.target.id === 'w-q') { W.q = e.target.value; clearTimeout(tm); tm = setTimeout(() => L('index').then(I => { const g = document.getElementById('w-grid'); if (g) g.innerHTML = thingGrid(I); }), 120); }
      if (e.target.id === 'w-mn' || e.target.id === 'w-mu') { W.mn = parseFloat(document.getElementById('w-mn').value) || 0; W.mu = document.getElementById('w-mu').value; get('units').then(U => { document.getElementById('w-mout').innerHTML = calc(U); }); }
    });
  }

  /* ——— «Что вокруг» — в свитке поверх лилы ——— */
  const links = () => get('links');
  function count(K, ev) { return K ? (K.things[ev] || []).length + (K.history[ev] || []).length + (K.portraits[ev] || []).length : 0; }
  async function around(ev) {
    const K = await links(), I = await L('index'), H = await L('history'), tt = t();
    const xs = await thingRows(K.things[ev.id] || []), y = ev.years && ev.years[0] >= 1486 && ev.years[1] <= 1534 && ev.years[1] - ev.years[0] <= 2 ? ev.years[0] : 0;
    const arts = (K.articles[ev.id] || []).map(s => I.articles.find(x => x.s === s)).filter(Boolean), first = xs.slice(0, 8), rest = xs.slice(8);
    const full = I.lilas.find(x => x.s === K.full[ev.id]);
    return (full ? sec(tt.lilas, linkRows([['lilas/' + full.s, esc(full.t), esc(full.p)]])) : '') +
      ((K.portraits[ev.id] || []).length ? sec(tt.aPts, linkRows(K.portraits[ev.id].map(s => I.portraits.find(x => x.s === s)).filter(Boolean).map(ptRow))) : '') +
      (first.length ? sec(tt.aThings, `<div class="w-tiles">${first.map(thingTile).join('')}</div>` + (rest.length ? more(tt.more(rest.length), `<div class="w-tiles">${rest.map(thingTile).join('')}</div>`) : '')) : '') +
      ((K.history[ev.id] || []).length ? sec(tt.aHist, linkRows(K.history[ev.id].map(i => evRow([i, H.events[i]])))) : '') +
      (y ? `<p>${a('years/' + y, tt.aYear(y) + ' →', 'w-btn')}</p>` : '') +
      (arts.length ? sec(tt.aArts, linkRows(arts.map(x => ['articles/' + x.s, esc(x.t)]))) : '');
  }
  return { init, show, go, hash, page, click, links, count, around, W, T: () => t() };
})();
