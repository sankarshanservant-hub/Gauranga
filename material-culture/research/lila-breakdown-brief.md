# Brief: a great lila "from every side"

Repo /home/user/Gauranga, branch claude/determined-shannon-vbm76p. Read in full first: CLAUDE.md, .claude/skills/zhivoy-tekst/SKILL.md
(the user's writing guide with a sample of the accepted voice), material-culture/lila-context/README.md (format and checklist), and the
accepted pages in material-culture/lila-context (Russian ones in full, one English). Skim the portraits and articles on the same people
and places (material-culture/portraits, material-culture/articles/PLAN.md): do not repeat their wording or facts at length, refer by slug in backticks.

Write material-culture/lila-context/<english-slug>.ru.md and .en.md in the pattern's format (one event in the header; say in the README if
the page tells several). The page should let a devotee live through that lila, and be exact enough that somebody could stage it (never say so in the text).

Sources to read whole for the lila: Chaitanya-bhagavata, Chaitanya-charitamrita with Amrita-pravaha-bhashya and Anubhashya, Gaudiya-bhashya,
Murari, Karnapura (play and mahakavya), Lochana, Jayananda, Bhakti-ratnakara, Prema-vilasa, padas of contemporaries, as far as each tells it;
`python3 lila-db/query.py`, lila-db/export; cards in material-culture/items, history in material-culture/history. Original where the Russian looks doubtful.

Content, about 1800-2600 words without footnotes in Russian, English close to that: the events in order with places, separating what each
source says (a short "who tells what" table); dates and times only as attested or calculable; the place and what can be shown of it today;
who was present and what each does; what was in the hands, on the bodies, on the plates and around; what was going on in the country,
without forced links; key exchanges verbatim; how the acharyas understand it (Srila Bhaktivinoda, Srila Bhaktisiddhanta, Srila B. R. Sridhar
Maharaj if in the repo), verbatim with references; what is disputed; "Чего мы не знаем" / "What we do not know". Vary the opening, structure
and title from the existing pages.

Rules: nothing invented, inference named as inference; quotations verbatim from our translations, checked by grep; English CB quotes from our
Russian edition marked so in a footnote as in material-culture/articles/day-in-navadvipa.en.md; discrepancies of our translation go to
material-culture/research/translation-flags.md. Gaudiya-Vaishnava viewpoint, authority Srila Bhaktisiddhanta Sarasvati: the Lord is never
under maya, the Deity is never a "statue", love for Krishna is never worldly passion; capital pronouns for the Lord and Nityananda Prabhu; no
cartoon villains. English written as English. After drafting reread whole and rewrite what a person would not say to another. No repo paths,
series or game in visible text.

Update the queue in lila-context/README.md. Save in portions, commit and push as you go, adding only material-culture/lila-context and
material-culture/research/translation-flags.md:
git add <those> && git commit -q -m "<Russian message>" && for i in 1 2 3 4; do git pull -q --rebase --autostash origin claude/determined-shannon-vbm76p && git push -q -u origin claude/determined-shannon-vbm76p && break; sleep 3; done
Never push to gh-pages or other branches; do not touch site/ or material-culture/tools.

Final check: python3 material-culture/lila-context/check_lila_context.py. Report concisely in Russian: main finds, where sources disagree,
corrections that portraits or articles need (file and wording), doubts, what was not checked.
