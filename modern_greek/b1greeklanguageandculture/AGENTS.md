# B1 Greek Language and Culture — Agent Reference

1. Read `../../AGENTS.md` (repo root) first — it covers policy shared by
   every course.
2. This file: what's specific to this umbrella and its 3 sub-courses.

Covers all sub-courses under this umbrella: `kapodistrias/`, `zorba/`, and `kavafis_ithaki/`.
**`kavafis_ithaki/` uses a different notebook architecture than the other two** — see
"Kavafis Ithaki: a second notebook architecture" below before touching it.

## Directory layout

```
b1greeklanguageandculture/
  kapodistrias/
    index.tsv          # trilingual lesson index (url, icon, greek, label_{ru,el,en}, title_{ru,el,en}, desc_{ru,el,en}, index_url)
    notebook.py           # index/parent notebook
    26_05_01/ 26_05_08/ 26_05_15/ 26_05_22/   # one dir per lesson (YY_MM_DD)
  zorba/
    index.tsv          # same trilingual schema
    notebook.py           # index/parent notebook
    26_06_26/ 26_07_10/ 26_07_17/   # one dir per lesson (YY_MM_DD)
  kavafis_ithaki/
    index.tsv          # same trilingual schema
    notebook.py           # index/parent notebook
    1/                     # one dir per lesson, numbered (not dated) -- matches the source material's own numbering
```

Each lesson directory:

```
notebook.<YY_MM_DD>.py     ← the real notebook (imported/served)
slide-N.jpg                ← one JPG per source-presentation slide, 1-indexed
verbs.tsv, nouns.tsv, adjectives.tsv   ← vocabulary (Word\tTranslation, 2-col)
```

**Both courses moved here from `created_with_eee/kapodistrias/` on 2026-07-15** — they share the same B1-level lecture series (`~/work/greek/lectures/B1greeklanguageandculture/`), so they're grouped under one umbrella instead of living as unrelated top-level course dirs. `zorba/` was built fresh under the new layout; nothing in the wider repo referenced the old `kapodistrias/` path, so the move only required updating each notebook's own `ConfigStore.from_url(...)` calls (6 in kapodistrias, mechanical `sed` substitution — verify with `grep -rn "b1greeklanguageandculture" **/*.py` after any further restructuring).

---

## Source discipline — CRITICAL

See the root `AGENTS.md`'s "Source discipline" for the policy (materials-only,
ask before researching further). This course's materials live in
`~/work/greek/lectures/B1greeklanguageandculture/<Course>/<lesson>/`: the
presentation (`.pptx`), and for the vocabulary specifically, the master
notes file described below. Everything in these notebooks should trace back
to a slide, a quote, or a dated vocabulary entry — never an invented date or
biographical fact.

### Extracting PPTX content

`.pptx` files aren't directly readable — convert first:
```bash
soffice --headless --convert-to pdf "<file>.pptx"      # → readable PDF (Read tool handles it)
pdftoppm -jpeg -r 100 "<file>.pdf" slide                # → slide-1.jpg, slide-2.jpg, ... for the notebook's own _img() cells
```

### The master vocabulary/notes file — has a landmine

`~/work/greek/lectures/B1greeklanguageandculture/Α2-Β1_ Ιστορία και Πολιτισμός της Ελλάδας .md` is a single running log of **every** class session across **every** topic unit in this lecture series (El Greco, Kapodistrias, Zorz Sari, Zorba, ...), organized under `# DD/MM/YYYY [topic name]` headers, most recent at the bottom. This is the authoritative source for per-lesson vocabulary — cross-reference the lesson's date against the header to find its list.

**It is a 3MB file with only ~500 lines** — a handful of lines (screenshots someone pasted into the notes) are each 100,000+ characters of embedded base64 image data. A plain `Read` on the whole file, or even an unfiltered `offset`/`limit` slice through one of those lines, blows the token budget instantly. Always filter first:
```bash
awk 'length($0) < 2000' "<file>.md"     # drops the embedded-image lines, keeps all real text
```
Identify which dated section(s) belong to the lesson you're building (a session's date may not exactly match the lesson directory's own date — e.g. Zorba's two lesson notebooks pull vocabulary from three dated sessions: 26/06 for Lesson 1, and 3/7 + 10/7 combined for the merged Lesson 2-3), then hand-curate the noun/verb/adjective TSVs from that section only — the file's own POS grouping (Ουσιαστικά/Ρήματα/Επίθετα) usually maps directly to the three TSVs. Skip multi-word phrases (e.g. "δεν τα παρατάω") from the verb TSV — the conjugation drill expects a single lemma; keep such phrases as inline vocabulary notes in the content cell instead.

---

## Notebook structure

The existing Kapodistrias and Zorba lesson notebooks use the OLD machinery. Each is one large trilingual (ru/el/en) file combining:

1. **A content cell** — `_lang`-branched `mo.vstack([...])`, interspersing `mo.md(...)` prose (title, biography/discussion text, closing vocabulary summary) with `_img(n)` calls for each relevant slide. This is the only cell that's genuinely lesson-specific.
2. **Noun/verb/adjective drill machinery** — identical across every lesson in both courses (confirmed: two arbitrary lessons diff at ~320 of ~1130-1213 lines, i.e. ~75% shared). Reads `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` from the lesson's own directory, builds a `mo.ui.table` selector, then a skip/clear/submit drill loop per part of speech via `gu.create_noun_test_ui` / `gu.create_verb_test_ui` / `gu.create_adjective_test_ui` and `gu.check_*_test`.
3. **A trilingual `UI_STRINGS` dict + `t_ui()` helper** — all drill labels, not just content, are translated.
4. **A `language_selector` dropdown** in the picker row under the top bar (`language_picker`) and shared `eee_footer`.

The link to the Google Slides copy of a presentation (Kapodistrias) is not in the intro sentence of the content cell: the sentence names the presentation as plain text, and a closing cell right before
`eee_footer` shows the label `lesson_materials_label` and the link (root `AGENTS.md`, "The page order of a lesson"). The per-language files `notebook_<language>.<date>.py` of Kapodistrias are old variants
without a language selector or a footer; they were not changed.

**Never hand-write this machinery, and do not copy an old Kapodistrias or Zorba lesson as the template of a new one.** The old machinery uses the retired drill calls (the `gu.create_*_test_ui` and `gu.check_*_test` family) and a `UI_STRINGS` dict. Every new lesson uses the current eee-project API only (the Kavafis lessons were built that way). To add a new lesson, use the `eee` skill of `greek-eee-skills`, profile `slides-lesson.md`: it clones the canonical chapter `ellinika_b/chapter_09` with `clone_lesson.py --course-dir ... --titles-json ... --drop-phrases`. You replace only:
- the content cells (each has a `ru`, an `el` and an `en` branch),
- the three vocabulary TSVs and their `_ru` twins,
- the `slide-N.jpg` files.

Leave the machinery of the existing lessons untouched. `check_lesson.py` of the skill fails a lesson that still calls a retired function; moving the old lessons to the current API is a separate task and needs the maintainer's word.

On 2026-11-27 the maintainer asked for three fixes in the old machinery. Keep them when you edit an old lesson:
- Every `gu.create_*_test_ui` and `gu.check_*_test` call passes `lang=`. Without it, the field names and notes are Russian in every interface language.
- A word table is built in a cell that reads no language; a second cell shows the heading and the table. A new language then keeps the ticks. Each drill state cell reads `language_selector`, so the round starts again from the ticked words, with empty fields and no old note.
- The `kept` cell holds the adjective mode and the tense. A new tense brings back the words that pass or "Skip" took out of the verb round, unless the ticks were changed by hand after that (`kept.take_out`, and `kept.rows_for_new_tense` in the cell after the tense selector; both are methods of `eee_project.KeptChoices`).

On 2026-11-30 the maintainer asked for the language picker row in these lessons too (the fixed box covered text). The picker cell, `language_picker(mo, language_selector, lang_bridge)`, stands directly under the top bar; keep it there (root `AGENTS.md`, "The page order of a lesson").

## Index notebook + index.tsv

Each course's `index.tsv` uses the trilingual schema (see Directory layout
above) — the shared `ConfigStore`/`eee_card_list` index-notebook pattern
(see the root `AGENTS.md`'s "Publishing a lesson/chapter to Pages") applies
here too; don't hand-roll the card CSS/loop again. A row with an empty `url`
renders as a disabled "coming soon"/"σύντομα"/"скоро" card — the correct
state for a lesson that's built but not yet exported/published. `url` is
the lesson's own relative directory name (hub keys here: `kapodistrias`,
`zorba`, `kavafis_ithaki`).

### Course-index header + topbar: own name vs. grouping context

On a course's own index page (Kapodistrias, Zorba), `eee_index_header`'s large title is **this course's own name** with no "Lesson series —"/"Σειρά μαθημάτων —" prefix (e.g. "Αλέξης Ζορμπάς", not "Σειρά μαθημάτων — Αλέξης Ζορμπάς") — the small subtitle carries the grouping context instead (e.g. "B1: Ελληνική Γλώσσα και Πολιτισμός"). This is the opposite of what you'd get by copying B1's own index header cell (where the large title *is* "B1: ...", correctly, since that page is describing itself).

`eee_topbar`'s `style="index"` call needs `parent_titles=` set to that same B1 name dict whenever `back_url` comes from `parent_back_url()` — without it, the up-link falls back to `titles` (this course's own name) and mislabels itself, e.g. showing "● Αλέξης Ζορμπάς" (or, post-fix, "◀ Αλέξης Ζορμπάς") as the clickable link to B1 instead of "◀ B1: Ελληνική Γλώσσα και Πολιτισμός". See both current index notebooks' topbar cell for the pattern.

---

## Kavafis Ithaki: a second notebook architecture

`kavafis_ithaki/` deliberately does **not** follow "Never hand-write this machinery" /
`gu.create_noun_test_ui` above — that convention is kapodistrias/zorba-specific, not a
whole-umbrella rule. `kavafis_ithaki/1/notebook.1.py` was built to match `ellinika_b`
chapter 1's newer architecture instead (user-confirmed decision, 2026-07-25):

- **One `gu2 = GreekUtils(mg_backend, mo, pd, eee_module=eee, config=MODERN_GREEK)`
  instance for everything** — noun/verb/adjective drills use the newer
  `gu2.make_paradigm_drill_state` / `gu2.paradigm_drill_widgets` /
  `gu2.noun_paradigm_drill_form` / `gu2.verb_paradigm_drill_form` /
  `gu2.adjective_paradigm_drill_form` family (copied verbatim from
  `ellinika_b/chapter_01/chapter_01_notebook.py`), not kapodistrias's older
  `gu.create_noun_test_ui`/`check_noun_test`. `gu2.get_words`/`gu2.load_data` cover table
  loading too — **no `modern_greek_eee`/`modern_greek_inflexion_eee` dependency at all**
  (ellinika_b still imports those for an old `gu` it uses only for `get_words`/`load_data`;
  those are already methods on `eee_project.GreekUtils` itself, so this notebook's header
  only needs `eee-project` + `modern-greek-backend-eee` + `marimo` + `pandas`).
- **All UI chrome text goes through `t_ui = gu2.ui_label`** (TSV-backed,
  `eee_project/data/labels/ui-{lang}.tsv`) — never a hand-rolled `UI_STRINGS` dict like
  kapodistrias/zorba use. Added new keys for this lesson (`poem_section_heading`,
  `vocabulary_heading`, plus the `test_label`/`*_test_topic` set described below) to
  the 3 `ui-{lang}.tsv` files in `eee-project` itself; if a future lesson needs another
  chrome string, add it the same way rather than starting a local dict.
- **The poem cell lists every comment on the poem's mixed poetic language under the text and translation; selecting one highlights its words** (2026-10-06, the user's request in two
  rounds: first the words of the text were clickable and revealed a comment; then "write all the comments below the txt/tr-n and highlight the corresp. fragments in text when we select
  the comment. Don't hide the explanation!"). Both supersede the 2026-07-25 decision that the stanza is plain text ("in stanza we don't need any links or highlighting on words -- it's
  just a common text"), made when clicking opened an Odyssey-style paradigm-table gloss panel. `language_notes.tsv` (columns `fragments`, `ru`, `el`, `en`) has one row per comment;
  `fragments` are runs of the poem's own words separated by ` | ` (cut from `greek.md`; every occurrence in the lesson's text is highlighted); the card shows them in bold joined by
  ` · `, then the note in the UI language. `eee.mixed_language_notes` (eee-project 1.22.0, 2026-10-06: the matching, layout, CSS and their tests live there, not in the notebooks, which hold only a loader cell,
  `gu2.load_language_notes`, and a one-call cell) builds it all as plain HTML/CSS: hidden radio inputs and sibling selectors, no widget and no server round
  trip, so the highlight is instant, works with the arrow keys, and the selection stays when another translation or language is chosen (marimo redraws the text, not the inputs;
  `check_mix_select.py` in `plans/superpowers/plans/2026-10-06-kavafis-lesson-4/tools/` asserts it, with the highlighted words computed from `greek.md`). `make check-kavafis-english` guards the fragments by calling eee-project's
  `language_notes_problems` -- the matcher the page itself uses (every fragment found in `greek.md`, none overlapping another), not a copy of the rule. Commented fragments carry a
  faint dotted underline all the time. No paradigm-table/gloss panel, no `eee.interactive_text`, no `CLICKABLE_FORMS`: don't make text words clickable again, or hide the notes behind
  a click, without checking with the user. The comments condense greek-knowledge-eee's `culture/cavafy.md`, section "A mixed poetic language" (English); the Russian and Greek notes
  are drafts for cross-checking. The heading and hint are the `mixed_language_heading` and `mixed_language_hint` rows of eee-project's `ui-{lang}.tsv` (the repo's translation rule), passed by each lesson as
  `heading=gu2.ui_label(...)`, `hint=gu2.ui_label(...)` (the function's own defaults are the generic `language_notes_heading`/`language_notes_hint` rows, for a lesson on another poem);
  not literals in the notebooks. `POEM_WORDS_RAW` (from `poem_vocab_ru.tsv`, or `poem_vocab_en.tsv` in English and Greek modes) is still only the
  translation-presence exercise's word pool.
- **Parallel translations**: a `trans_selector` dropdown (подстрочник + literary
  translations) reading `greek.md` + `translations_ru.md` via the same shared
  `eee.parse_stanza_text`/`eee.parse_stanza_translations` functions Odyssey uses
  (see `ancient_greek/odyssey/AGENTS.md`) — this lesson just passes the default
  `ref_prefix="### "` instead of Odyssey's `"### Odyss. "`, since the stanza-ref
  heading text differs per course. These used to be per-notebook local
  `_parse_greek`/`_parse_trans` functions (an 8th near-identical copy across Odyssey's
  7 lessons + this one); extracted into `eee_project/notebook_utils.py` and all 8
  call sites migrated, 2026-07-25. **Both the
  dropdown's option order and `translations_ru.md`'s section order must match the order
  the translations are listed in the lecture's own `notes.md`** (Шмаков/Бродский →
  Ильинская → Левитов, подстрочник always first since it's this notebook's own
  addition, not from `notes.md`) — don't alphabetize or reorder for any other reason.
  **English (added 2026-10-06, spec `plans/superpowers/specs/2026-09-30-kavafis-english-design.md`):**
  English mode (and, since 2026-10-07, Greek mode) lists `literal` (a course-authored literal rendering) and
  `Valassopoulo` (1924, public domain in the US), read from each lesson's `translations_en.md` and
  merged into the same `STANZAS` as the Russian translators; the dropdown is filtered by
  translation language (English for `en` and `el`, Russian for `ru`; Greek mode keeps its Greek UI text, prose and comments). **Keeley/Sherrard (1975/1992, Princeton UP) was tried and removed
  2026-07-31 and stays excluded** — it is in copyright; a description-only
  `## Keeley/Sherrard` section only points to where to read it — since 2026-10-06 the Poetry Foundation page, which reprints it "with permission of
  Princeton University Press" (the user's call, made when asked whether to reproduce it; before that the pointer went to OrnaVerum, whose copy carries
  no stated permission; OrnaVerum is now only Valassopoulo's "text via" link). Don't reproduce it, and
  don't add another English literary translation without checking with the user first.
- **New exercise type — translation-presence ("слово в переводе")** — added to the
  common-words tests as **Test 1** (not the last test — user-requested reordering,
  2026-07-25: it's poem-specific, so it comes right after the poem section, before the
  general nouns/verbs/adjectives drills, which shift to Tests 2/3/4), using the *same*
  `gu2.sync_translation_presence_tsv` / `gu2.build_translation_presence_items` /
  `gu2.balance_presence_items` / `gu2.translation_presence_widgets` /
  `gu2.translation_presence_form` machinery Odyssey uses, fed by `poem_vocab_ru.tsv`
  (Odyssey's `form\tlemma\tpos\tcontext\tmeaning` schema — a *different* vocab file
  from `nouns_ru.tsv`/`verbs_ru.tsv`/`adjectives_ru.tsv`, holding only the ~9 words that actually
  occur inflected in the 3 poem lines) and a hand-judged `translation_presence.tsv`
  (4 literary translators × the words each stanza actually contains; подстрочник
  excluded, matching Odyssey's own convention that подстрочник is definitionally 100%
  faithful). `translation_presence_widgets`/`_form` already take a `lang=` kwarg backed
  by `_YES_NO`/`_PRESENCE_EMPTY` (ru/en/el all present) — no extra chrome work needed
  there. Fixed one real (not just cosmetic) bug found while wiring this: the exercise's
  source/translation toggle switch caption hardcoded "(Ancient Greek)"/"(др.-греч.)"/
  "(αρχ. ελλ.)" — wrong for a Modern Greek poem; genericized to just "the original" in
  `eee_project`'s `_PRESENCE_SWITCH_LBL`, a pure wording fix with no signature change,
  safe for Odyssey's existing 7 lessons too (the passage's own attribution, shown via the
  already-generic `_PRESENCE_SOURCE_LBL`, was correct already).
  **English (2026-10-06; Greek mode too since 2026-10-07):** the same exercise with `Valassopoulo` as the only translator (the notebook's `LITERARY_TRANSLATORS` is per language;
  `literal` is the crib, like подстрочник), words from `poem_vocab_en.tsv`, answer-key rows in the same `translation_presence.tsv`. A faithful
  translation reflects almost every word, so a lesson shows the English exercise only where the key has a reviewed `no` row for Valassopoulo
  (`PRESENCE_SHOWN`): lessons 2 (3 rows) and 4 (5 rows), not 1 and 3. `balance_presence_items` keeps the session at equal `no`/`yes`: 3+3 in lesson 2, 5+5 in lesson 4.
  **Answer-key standard (2026-10-06, after the user found two wrong answers in lesson 2):** a row is `yes` only if the translator's passage for that stanza contains the word given as the
  item's meaning (`poem_vocab*.tsv`) in some form of the same word, or a plain synonym from the explicit list in `audit_key.py`; a different word, even a related one («помыслы» for «мысль»,
  «встанут» for «найдёшь»), is `no`; borderline rows stay blank. `plans/superpowers/plans/2026-10-06-kavafis-lesson-4/tools/audit_key.py` holds one regex list per meaning and fails when
  the key disagrees with it (it is part of `final_gate.sh`): add the pattern for a new meaning there, run it after any key edit, and do not judge rows by eye.
  **Session size (2026-10-06, the user: "in all nbs this test must show only 10 balanced questions -- do it by the same way in all nbs"):** every notebook with this test -- the eight Odyssey
  lessons and the four Kavafis lessons -- has one `SESSION_SIZE = 10` cell and calls `balance_presence_items(..., n=SESSION_SIZE, by_translator=True)` (the session is split evenly between the translators): 10 items, half `yes` and half `no` where the key has enough
  `no` rows (English lesson 2 has 3, so a session of 6). There is no question-count dropdown: the 10 / 20 / All one that lessons 3-4 had since August (its «All» asked the whole pool, up to 95)
  was removed, and the `presence_count_label` UI string is unused. `plans/superpowers/plans/2026-10-06-kavafis-lesson-4/tools/check_presence_count.py <lesson>` reads the counter in a browser.
- **Numbered test headings don't reuse ellinika_b's `test1_heading`/`test2_heading`/
  `test3_heading` keys** — those bake a fixed topic into a fixed number ("## Тест 1:
  Существительные") and ellinika_b's own lessons already depend on that exact
  noun=1/verb=2/adj=3 mapping. Since this lesson's own order is
  presence=1/noun=2/verb=3/adj=4, the heading cells compose two smaller, reusable
  `ui_label` keys instead: `test_label` (bare "Тест"/"Test"/"Τεστ") + a topic key
  (`presence_test_topic`/`noun_test_topic`/`verb_test_topic`/`adj_test_topic`), e.g.
  `f"## {t_ui('test_label', lang)} 1: {t_ui('presence_test_topic', lang)}"` — the
  number itself is a plain digit, not translated. Reuse this composable pair for any
  future lesson that needs its own test ordering, rather than adding another
  `testN_heading`-style monolithic key.
- **Two vocab TSVs coexist, don't confuse them**: `nouns_ru.tsv`/`verbs_ru.tsv`/`adjectives_ru.tsv`
  (lemma-based, `Word\tTranslation`, the full 26/15/10-word curated class vocabulary from
  the dated master-notes section — feeds the common-words paradigm-drill tests) vs.
  `poem_vocab_ru.tsv` (form-based, only the poem's own inflected words — feeds the
  translation-presence pool only, see above). `vocabulary_ru.tsv` (3-col,
  `Word\tTranslation\tType`) is a third, non-drilled reference table for multi-word
  phrases/literary terms that don't fit a single-lemma drill — same pattern
  kapodistrias's own `vocabulary.tsv` already uses.
- Tested end-to-end via marimo-pair after the initial build, the plain-text/reorder
  revision, an `/simplify` cleanup pass, and the `_parse_greek`/`_parse_trans` extraction
  (0 errors across 52 cells throughout; verified real rendered content, not just
  "no error": noun drill with a real word, translation-presence items, all 4 heading
  numbers, the dropdown's translation order, and the plain-text poem markup). The
  parser extraction was also verified against `ancient_greek/odyssey/2026_07_20`
  (temporarily pointed at the local `eee-project` checkout) — identical `STANZAS`/
  `RHYTHM_HTML`/`QUIZ_WORDS_RAW`/`CLICKABLE_FORMS` shape before and after.
- **English mode (2026-10-06)**: each lesson has `translations_en.md` (`literal`,
  `Valassopoulo`, and a description-only `Keeley/Sherrard`) and `*_en.tsv` twins of
  `vocabulary`/`nouns`/`verbs`/`adjectives` (key columns identical to the Russian files).
  `poem_vocab_en.tsv` (English `meaning`, same key columns) is the English presence exercise's word pool; the exercise is shown only where
  the answer key has a reviewed `no` row for Valassopoulo (`PRESENCE_SHOWN`: lessons 2 and 4) and `TEST_NUM` renumbers the remaining tests 1-3
  where it is hidden. The vocabulary file is picked by the `vocab_name` cell. The texts'
  source of truth is greek-knowledge-eee's `texts/kavafis_ithaki/translations_en.md`;
  `make check-kavafis-english ARGS="--kb <that file>"` guards the data.
  The language switcher lists English, Русский, Ελληνικά (the eee-project default and the order of the deployed hubs, Odyssey and Palaestra);
  the default selection stays Greek.
- **File names (2026-11-30)**: every translation file of a Kavafis lesson names its language. The Russian files are `translations_ru.md` and `vocabulary_ru.tsv`, `nouns_ru.tsv`,
  `verbs_ru.tsv`, `adjectives_ru.tsv`, `poem_vocab_ru.tsv`; there is no `X.tsv` or `translations.md` without a label, and `make check-kavafis-english` fails on one.
  greek-knowledge-eee reads `X_ru.tsv` as the course vocabulary when `X.tsv` is not there (0.11.4). The Kapodistrias and Zorba layout above is different: there the file without a
  label is the English one.

## Known gap: bare local-file reads break on a raw pre-publish molab upload

**Kavafis Ithaki lesson 2's `vocabulary.tsv` 404'd (`FileNotFoundError: /marimo/vocabulary.tsv`)
when the user raw-uploaded the not-yet-published `notebook.2.py` to molab for preview** — see the
root `AGENTS.md`'s "Known gap" for the general mechanism. Fixed in lesson 2 by routing all 7 of its own local
reads (`vocabulary.tsv`/`nouns.tsv`/`verbs.tsv`/`adjectives.tsv`/`poem_vocab.tsv`/
`translation_presence.tsv`/`greek.md`/`translations.md`) through `gu2.ensure_file(filename,
nb_dir=notebook_dir, remote_base=RAW_BASE)` instead of a bare `pd.read_csv(os.path.join(...))`/
`open(...)` — the same mechanism `img()` already used successfully for slide images.

**Kavafis Ithaki lesson 1 fixed the same day (2026-07-31), same 8-cell pattern as lesson 2**
(`vocabulary.tsv`/`nouns.tsv`/`verbs.tsv`/`adjectives.tsv`/`poem_vocab.tsv`/
`translation_presence.tsv`/`greek.md`/`translations.md`, plus exporting `RAW_BASE` from the
`img()` cell so the other cells can reach it) — verified live: real dataframe row counts, real
`STANZAS`/`TP_ITEMS` content, 0 cell errors. Its `translation_presence.tsv` needed no data fix
(unlike lesson 2's — see that course's own build history) — the sync found nothing to correct,
confirming its lemma/form columns were already ordered correctly.

**Kavafis Ithaki lesson 3 (`3/`, renamed from `3-4/` on 2026-10-06; built 2026-08-28) built fresh with `ensure_file` from the start** —
no retrofit needed. Source material was a single pptx (`Kavafis_Ithaki/3-4/`, no `notes.md`),
covering στ. 13–23 (the stanza continuing directly after lesson 2's στ. 4–12). Vocabulary was
hand-curated from the stanza + the pptx's own thematic slides rather than the master dated-notes
file — that file's only Kavafis-dated session (24/7/2026) turned out to already be fully consumed
by lesson 1 (verified via direct diff against lesson 1's `nouns.tsv`/`verbs.tsv`/`adjectives.tsv`,
exact match). **Левитов was dropped from this lesson when it was built (2026-08-28)**: his stihi.ru source
(`stihi.ru/2021/02/15/6272`) then showed "Автор закрыл свою страницу" — a deliberate takedown — and the
user decided not to substitute a reconstructed or mirrored text. **He reopened the page and was added back
on 2026-10-06** (user's call; the live text was checked identical to the lecture folder's `levitov.txt` and to
his sections in lessons 1-2), so `LITERARY_TRANSLATORS`/`trans_selector` list Шмаков/Бродский + Ильинская +
Левитов. **Same day, text fixes, each checked against a source:** the Ильинская section had dropped a
published line and altered another and is restored to the published text (the archive copy the KB cites
in `translations_ru.md`, whose line breaks all lessons follow); 7 подстрочник lines still had the older
wording that greek-knowledge-eee corrected on 2026-09-22 (e.g. «за Итаку» → «на Итаку») and now equal the
KB; lesson 1's first Greek line now reads «Σα βγεις» as in the KB's `text.md`. `vocabulary.tsv` omitted entirely (and its notebook cells skipped) — no genuine
multi-word phrase in this stanza's material, unlike lesson 2's one entry. подстрочник is this
notebook's own corrected literal gloss: the source pptx's own RU caption mistranslated
`σεντέφια` (mother-of-pearl) as "шёлк" (silk) — fixed rather than propagated, since подстрочник
is explicitly this notebook's own addition, not a source-traced quote. Tested via
`marimo run --no-sandbox` + Playwright (not `marimo edit` + code_mode — no active session without
a real browser tab attached): 0 console errors, 0 error-indicator text anywhere in the rendered
body across all `_lang` branches' cells. `mo.ui.table` content is invisible to `inner_text`
(confirmed again this session) — verified all 3 vocab tables via locator `.count()` instead.
Every one of the 15 nouns/2 verbs/4 adjectives independently verified against the real backend
(`noun_drill_meta`/`verb_drill_meta`/`adjective_drill_meta`, not just whichever one word the
random sampler picked on a given page load) — all succeed, no lookup failures. Stanza/translation
parsing and the translation-presence sync verified directly against the pipeline functions:
3 translators × 11 lines parsed correctly, 23/23 `poem_vocab.tsv` rows are content-POS, sync
found nothing to add/correct against the hand-authored 46-row `translation_presence.tsv` (23
words × 2 translators, matching lesson 1's own "sync found nothing to correct" precedent),
18 balanced quiz items built.

**Kavafis Ithaki lesson 4 (`4/`, 2026-10-06) — no source lecture.** Covers στ. 24–36, the poem's last three
stanzas (the Greek is greek-knowledge-eee's `texts/kavafis_ithaki/text.md`, from the Ministry textbook), and is
lesson 3's notebook with only the lesson cells replaced: title, recap, a discussion warm-up without slides, and an
analysis cell (the poem's closing turn, why «Ithakas» is plural, how the poem is built, seven readings
aloud and a piece of music, all linked from the KB's `culture/cavafy.md`, which the builder reads). The poem text, translation grid and mixed-language comment cells are lesson 3's own (they loop over `STANZAS`: one stanza in
lessons 1-3, three here; 5 comments in `language_notes.tsv`) and there are no
`slide-N.jpg`/`img()`. Translators: подстрочник (KB `interlinear_ru`), Шмаков/Бродский, Ильинская (the published
page's line breaks, so her last stanza has 4 lines), Левитов; English as in lessons 1-3. `translation_presence.tsv`
(136 rows: 102 for the Russian translators, 34 for Valassopoulo) was drafted with an evidence word per row and is to be cross-checked; the 7 borderline Russian rows are left
blank, which the exercise skips. The drills hold only words not already drilled in lessons 1-3 (7 nouns, 12 verbs,
4 adjectives); `έχω` is left out of the verb drill (the backend has no aorist forms, so a field would have no
correct answer). The data files were sliced from their sources by scripts (`plans/superpowers/plans/2026-10-06-kavafis-lesson-4/tools/`),
not typed.

**Still not fixed: the other two courses under this umbrella (Kapodistrias, all 16 files;
Zorba, all 3 files) still read their own local TSVs bare, zero `ensure_file` usage.** A
repo-wide grep (2026-07-31) confirms Odyssey and Palaestra already use `ensure_file`
throughout, and Kavafis Ithaki now does too (both lessons); Kapodistrias/Zorba and `ellinika_b`
(see its own `AGENTS.md`) don't. Since both are already published/merged, their real molab
deployments were presumably created by importing from the published Codeberg URL (not a raw
upload) — the working theory is that path *does* bundle same-directory siblings, so these may
not be live-broken today. But it's a real latent pattern that would hit the identical crash on
any future raw-upload re-preview. Tracked in `~/work/greek/EEE/plans/TODO.md`'s Backlog — not
fixed here, scope (2 different, older notebook architectures, 19 files) needs its own pass.
