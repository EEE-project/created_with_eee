# Ελληνικά Β — Agent Reference

1. Read `../../AGENTS.md` (repo root) first — it covers policy shared by
   every course.
2. This file: what's specific to Ελληνικά Β.

Chaptered to match the "Ελληνικά Β" (B1) textbook. 10 chapters currently built: `chapter_01`–`chapter_04`, `chapter_06`–`chapter_09`, `chapter_11`, `chapter_12`. Chapters 05 and 10 are deliberately skipped — they're pure repetition of prior material with no new content to teach or quiz, per the course's own structure (confirmed by the user, 2026-07-18).

**Content-verification status**: ALL chapters (1-4, 6-9, 11, 12) have been fully verified against the source textbook (see "Verifying..." below) and their notebook cells rebuilt to match. Chapter 3's first extraction (NotebookLM) had the same failure modes as 1-2 plus a fabricated grammar pronoun ("ο καθένας", never in the book) and a mis-swapped Indefinite/Demonstrative categorization for ο ίδιος — corrected 2026-07-23, along with its `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` (several bled/ungrounded entries removed, real chapter words added) and a genuine gap where the notebook's noun/adjective label cells were never wired with `lang=` at all (unlike chapters 1-2). **A second, separate gap surfaced the same day**: after the `.md` was corrected, only 2 of what should have been 5 grammar cells (plus a missing Pronunciation cell) were actually rebuilt in the live notebook — fixing the *wrong* content in the existing cells isn't the same as porting over everything the corrected `.md` documents. Chapter 3's notebook now has 5 grammar cells (Indefinite I/II/III split to match the book's own 3 non-adjacent boxes at pp. 45/53/54, Demonstrative at p. 52, a small παίρνω-vs-περνάω usage note) plus a Pronunciation cell for the Φωνή-γραφή glide-formation rules (pp. 58-59) that was missing outright — 46 cells total, up from 42. **When "fixing the .md" is followed by "fixing the notebook cells," explicitly diff the two for completeness, not just correctness** — a notebook cell can stop being *wrong* without becoming *complete*.

Chapter 4 (2026-07-23) had the same "thin generic extraction" problem, worse: the original `.md` had only 7 generic phrases and one throwaway "Synizesis" note, while the real book (pp. 62-77) has **three full dialogue phrase-boxes** (A17 shoe shopping p. 63, A18 "Φωτιά και λαύρα" p. 70, A20 phone-return p. 72), a substantial price/opinion "Για δες" box spanning pp. 64-65, a word-family cloud + 5 examples + a tongue-twister for the -ύς/-ιά/-ύ grammar pattern (p. 66), a 7-word color-family + invariance note (καφετής=καφετί) for the -ής/-ιά/-ί pattern (p. 67), and the real Φωνή-γραφή listening exercises (p. 76) — none of which existed anywhere in the `.md` OR the live notebook. The live notebook's own gap was structural too: there was **no separate Phrases or Pronunciation cell at all** — 6 generic/wrong phrases and a fake 4-word "Synizesis" note were embedded inside the Grammar cell (`vblA`) instead, both replaced by real content in two new cells. Chapter 4's tense-selector also reproduced the exact "Будущее длительное" mistranslation just fixed in chapter 9 the same session, plus a redundant-echo bug ("Ενεστώτας (Ενεστώτας)") for every Greek-locale tense option — fixed as a chapter-local stopgap per the note below (chapter 4 isn't on `gu2` yet, so `tense_dropdown_options` isn't reachable). **A structural limit found but deliberately NOT patched**: the old `gu.create_noun_test_ui`'s Def./Ind. field labels are hardcoded English-only inside the `modern-greek-eee` package itself — the function signature has no `lang` parameter at all, unlike chapters 1-3's `gu2` equivalents — so this isn't a notebook-local wiring gap to fix in place; it only goes away once chapter 4 gets the full Enter-key/`gu2` migration described below.

Chapter 6 (2026-07-23) was overall better-built than chapter 4 (it already had separate Grammar/Grammar/Phrases cells, no missing-Phrases-cell structural gap), but still had real content bugs: the noun-plurals-in-δες grammar cell included two fabricated example words never printed anywhere in pp. 84-103 (ο ανανάς "pineapple" as a -άς example, ο μπουφετζής as a -ής example — neither is in the book's own word lists on p. 88), and the Phrases cell mixed real dialogue lines with several invented/paraphrased ones once cross-checked against the actual A25 dialogue text (p. 85): "Τι θα θέλατε;" should be "Τι θα πάρετε;", and "Φέρτε μας τον κατάλογο, παρακαλώ.", "Μια παραγγελία θα ήθελα να κάνω.", "Μια μερίδα γέμιστα, παρακαλώ.", "Καλή σας όρεξη!", "Τι να σας κεράσουμε;" never appear in that dialogue at all — likely bled in from a generic restaurant-phrases bank. **A chapter can pass a first skim (cells exist, tables render, content looks plausible) and still contain fabricated examples inside otherwise-solid cells — verify individual example words/phrases against the source page, not just structural completeness.** Also found: the pre-existing `nouns.tsv` (69 words) already carried the SAME class of fabricated/bled words as an uncorrected `.md` would (αγκινάρα, ανανάς, μέλι, μπρόκολο, πεπόνι, πορτοκάλι, σκόρδο, τσάι, ψωμί — none appear anywhere in pp. 84-103) — the TSVs and the `.md`/notebook can each drift independently, check all three. Chapter 6 has an unusually large real vocabulary (135 TEST WORDS nouns, 74 verbs) because its own grammar page legitimately illustrates the aorist with ~70 common general-purpose verbs and a large "Όλα για το φαγητό!" categorized vocabulary box (p. 97) — don't assume a chapter's word count should match chapters 1-4's ~25-30 range; let the real page content set the size. **`_ru.tsv` gap, a new variant of the known per-chapter liveness issue**: chapter 6 had NO `nouns_ru.tsv`/`verbs_ru.tsv`/`adjectives_ru.tsv` files at all (unlike chapters 1-2, which have them, live or dead) — created them and wired the same `language_selector.value == 'ru'` switch chapter 2 already uses in its "Load noun/verb/adj data" cells, so Russian-interface users now actually see Russian translations in the word-selection tables instead of silently falling back to English.

Chapter 7 (2026-07-23) was a different case: instead of one `chapter_07_extracted_content.md`, it had three incomplete per-page files (`page_106.md`/`page_107.md`/`page_111.md`, covering only 3 of the chapter's real ~16 pages) — consolidated into a proper `chapter_NN_extracted_content.md` matching every other chapter's convention, the 3 old files deleted. Unusually, this chapter's **notebook cells were already the best-quality found so far** — `vblA`/`bkHC`/`PKri` matched the real book pages essentially verbatim with no fabrications, and a `lEQa` cell already covered the pp. 114 imperfect+imperfect/imperfect+aorist combination rules the `.md` was initially missing. Only small, surgical fixes were needed: 2 of `lEQa`'s 4 worked examples were paraphrased/invented rather than the book's own (real book examples are literally the chapter's own title-page bullets — worth checking those first, since NotebookLM extractions sometimes substitute a plausible invented example even when a verbatim one is sitting right there), and one accent typo in `PKri` (`σου 'στέλνε` → `σου 'στελνε`). Also had no `_ru.tsv` files — created and wired them the same way as chapter 6. **Lesson: verification effort doesn't scale uniformly with chapter size — always still do the full page-by-page pass, since you can't tell from the file listing alone whether a chapter is chapter-4-bad or chapter-7-clean.**

Chapter 8 (2026-07-23) had yet another different file layout: a `chapter_08_extracted_content.md` (thin, old-style, no page citations) COEXISTING with a separate `content.md` + `notes.md` + 4 `page_NNN.md` files that had already partially consolidated richer, page-cited content — but `notes.md` itself flagged real gaps (p.130's content marked "not in notebooklm sources... only structure confirmed from table of contents", p.127 Φωνή-γραφή never captured at all) and missed an entire page (p.123's large weather-expression box, p.132's four-seasons/months vocabulary). All consolidated into one proper `chapter_08_extracted_content.md`, old files deleted. The live notebook was again high quality (6 well-built content cells matching chapters 1-7's best), but had the exact same tense-selector EL redundant-echo bug as chapter 4 (`Απλός Μέλλοντας (Απλός Μέλλοντας)`) and the same paraphrased-not-verbatim conditional-sentence examples pattern found in chapters 6-7 (fixed using the book's real p.130 examples). `verbs.tsv` already had ~70 general-purpose verbs from the Simple Future formation page (same pattern as chapter 6's aorist page) — expanded the `.md`'s TEST WORDS to match rather than narrowing the TSV. Also had no `_ru.tsv` files — created and wired, same as chapters 6-7.

Chapter 9 (2026-07-23) had the best-quality notebook found in the whole course — 6 well-built content cells, all verbatim-accurate against the real pp. 140-155 with zero fabricated examples found (a first, after chapters 4/6/7/8 all had at least one). Its `.md` still needed the standard treatment (page-cited rebuild, `notes.md` consolidated and deleted) and its TEST WORDS lists were merged rather than replaced — the pre-existing `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` had several words (οικονομικός, πράσινος, νερό, φως, μαγειρεύω, etc.) that hadn't been independently re-derived from the specific pages sampled but also weren't provably fabricated, and several were re-confirmed as genuinely attested once checked — merged rather than dropped, per "never remove existing words without specific evidence against them." The tense-selector's RU term was already correct (fixed earlier this same session as part of the chapter-9-specific ZBYS/tense-selector work), but it had the SAME EL redundant-echo bug as chapters 4 and 8 (across all 5 tenses this time) — fixed the same way. No `_ru.tsv` files — created and wired. Also found a whole real Φωνή-γραφή sub-topic (Επιτονισμός — sentence intonation and contrastive stress, including a genuine σας/σάς weak-vs-strong minimal pair) on p. 150 that wasn't captured anywhere — folded into the existing elision cell.

Chapter 11 (2026-07-23) had NO `chapter_11_extracted_content.md` at all — built one from scratch, covering pp. 164-185 (22 pages, the largest chapter's real content span in the course: three grammar topics — Simple Subjunctive formation pp. 168-170, refined Conditional Type 1 p. 179, and Concessive clauses p. 180). The pre-existing `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` (no `.md` had ever documented them) turned out to already closely match an independent fresh derivation from the real pages — good validation that they'd been curated accurately even without a supporting `.md`. Notebook quality matched chapters 7/9's high bar — all 7 content cells verbatim-accurate, zero fabrications — but the tense-selector had the exact same "Длительное будущее" mistranslation chapter 9 had (confirming this specific error was copy-pasted across at least two chapters, not a one-off) plus the familiar EL redundant-echo bug, this time with a twist: the `future` tense option legitimately doubles as the Simple Subjunctive display, so the fix keeps a real clarifying parenthetical (Απλή Υποτακτική) while still dropping the self-referential echo. No `_ru.tsv` — created and wired. Missing a Pronunciation cell for p. 184's subjunctive minimal-pairs listening exercise — added.

Chapter 12 (2026-07-23, the last chapter — see below) had the most striking finding of the whole pass: its standalone `chapter_12_extracted_content.md` had a COMPLETELY FABRICATED grammar section ("Simple/Continuous Imperative, Προστακτική") that doesn't appear anywhere in the real pp. 186-203 — every real grammar page was checked directly (188, 189, 190, 192, 194, plus the previously-uncaptured p. 193) and the chapter's actual and only grammar topic is Verbs of Fear (Ενδοιαστικές προτάσεις, the 3-way φοβάμαι ότι/μήπως/να contrast) → λέει να vs. λέει ότι → Simple vs. Continuous Subjunctive. The old `adjectives.tsv` independently confirmed the same contamination pattern from a different angle: 6 of its 8 words (ακριβός, άσχημος, νέος, γλυκός, γκρινιάρης, φαρδύς) don't appear anywhere in the real chapter — and γκρινιάρης and φαρδύς are literally chapters 8 and 4's own *signature* words, unambiguous cross-chapter bleed. **Crucially, the live notebook itself was NOT affected — all 7 of its Grammar/Vocabulary/Phrases cells were already correctly built around the real Verbs-of-Fear/Subjunctive content, verbatim-accurate.** The fabrication was confined entirely to the standalone `.md` (and partially the TSV), which had apparently never been cross-checked against either the source PDF or the notebook that actually reached students. **Lesson: a chapter's `.md` and its live notebook can diverge in either direction — for chapters 1/3/6 the notebook lagged behind a corrected `.md`; for chapter 12 the `.md` invented content the notebook never had. Never assume the `.md` is the more reliable of the two; check both independently against the source.** Also had the same tense-selector bugs as chapters 4/8/9/11 (EL redundant echoes on 2 of 4 tense options) plus a RU terminology inconsistency ("Длительное сослагательное" → "Продолженное сослагательное," matching the "продолженное" convention established fixing chapter 9's "Длительное будущее"). No `_ru.tsv` — created and wired.

**This is the final chapter — all of chapters 1-4, 6-9, 11, 12 are now fully verified** (`.md` rebuilt with page citations, TSVs corrected, notebook cells checked and fixed, `_ru.tsv` created+wired where missing). One incidental discovery worth flagging: the physical textbook continues past chapter 12 with a **Chapter 13, "Περιμένετε μισό λεπτό, παρακαλώ"** (p. 204 onward) that was never brought into this digitized course at all — not a gap in this verification pass, just a chapter nobody has built yet.

**Test-widget status**: Chapters 1, 2, and 3's noun/verb/adjective drills are converted (2026-07-22) from the old no-Enter-key widgets to `eee_project`'s Enter-enabled `paradigm_drill_widgets`/`*_paradigm_drill_form`, built via `gu2.make_paradigm_drill_state(initial_words)` (added to `eee_project` v0.7.0 the same day) rather than the hand-copied `mo.state()` blocks chapter_01's own first conversion used — see "Converting a chapter's test forms" below before touching another chapter's drills. All three also carry the noun section's indefinite-article toggle (`indefinite_toggle_n`, alongside the existing `mode_selector_n` simple/article toggle, shown only when article mode is selected) — see "Design calls already made" below for the current, corrected design (chapter_01/chapter_02's *first* version showed the toggle unconditionally and used longer mode-selector labels; both were corrected the same day once the actual UX problem was pointed out — this file described the interim state briefly, now superseded). Chapters 4-12 still use the fully-old mechanism. Next candidate: chapter_04.

**Never hardcode a per-language `{lang: "..."}` label dict in a chapter notebook** (e.g. a tense-selector's option text, or any new UI string that varies by `language_selector.value`) — this has been done and reverted twice in one session already. Use `eee-project`'s TSV-backed machinery instead (`noun_slot_labels`/`adjective_slot_labels`/`tense_dropdown_options`, all taking `lang=`); see `~/work/greek/EEE/CLAUDE.md`'s "Translation rule" and `eee-project/CLAUDE.md`'s matching entry for the full pattern. Chapters still on the old `modern_greek_eee.greek_utils` mechanism (4-12) can't reach this machinery until migrated to `gu2`/`eee_project.GreekUtils` — a direct, chapter-local text fix is the acceptable stopgap there, same as chapter 9's tense-selector fix (2026-07-23), not a precedent for adding new hardcoded dicts elsewhere.

## Directory layout

```
ellinika_b/
  index.tsv              # trilingual chapter index (url, icon, greek, label_{ru,el,en}, title_{ru,el,en}, desc_{ru,el,en}, index_url)
  notebook.py               # course index — reads index.tsv, one card per chapter
  chapter_NN/
    chapter_NN_notebook.py         # the real, deployed notebook — multi-language (ru/el/en) in one file via language_selector, same pattern as every other course here. This is what gets exported to Pages (confirmed: index.tsv has exactly one url per chapter, a relative directory name, not a molab link — see "Index notebook + index.tsv" below).
    chapter_NN_notebook_el.py      # single-language source variant — NOT directly deployed (index.tsv has no id for these; chapter_NN_notebook.py is what's served to students), but these ARE the source files that content gets authored/merged into the multilang notebook from. Keep them in sync with any repo-wide fix — do not skip them as dead.
    chapter_NN_notebook_en.py      # same
    chapter_NN_notebook_ru.py      # same
    nouns.tsv / verbs.tsv / adjectives.tsv / phrases.tsv   # Word\tTranslation, shared across all language variants
    chapter_NN_extracted_content.md   # full extraction from the textbook (source material, not read by the notebook at runtime)
    SUMMARY.md / README.md            # per-chapter quick-reference docs (grammar summary, vocab table, run instructions) — chapter-specific content lives here, not in this file
```

## Architecture — mixed backend, and it now varies by chapter

**Ellinika Β's noun/verb/adjective drill machinery historically ran on the older, separate `modern-greek-eee` + `modern-greek-inflexion-eee` packages (GitHub), not `eee_project` (Codeberg).** Confirmed by reading `chapter_08_notebook.py` directly:

```python
# dependency header:
#     "modern-greek-eee @ git+https://github.com/EEE-project/modern-greek-eee.git",
#     "modern-greek-inflexion-eee @ git+https://github.com/EEE-project/modern-greek-inflexion-eee.git",

# gu comes from a plain module import, not an instantiated class:
from modern_greek_eee import greek_utils as gu
```

Compare to every other course in this repo (Kapodistrias, Zorba, Odyssey, Palaestra, B1 grouping), where `gu` is an **instance** built from `eee_project`:
```python
from eee_project import GreekUtils
gu = GreekUtils(mg, mo, pd, eee_module=eee)
```

**As of 2026-07-23, ALL 10 verified chapters (1-4, 6-9, 11, 12) used this pattern — the old `gu`-only free-function API no longer existed anywhere in this course, but a second `gu` (the old module import) still sat alongside `gu2` for vocab-table plumbing (`get_words`, `load_data`, `TENSE_LABELS`).**

**As of 2026-07-28, `gu`/`modern_greek_eee` is gone entirely from all 10 base chapters — `gu2` alone now drives vocab-table plumbing too.** This directly supersedes "What to keep, what to replace" below, which documented why `load_data` in particular was kept on `gu`. Re-checked rather than assumed: every real call site guards `gu(2).load_data(...)` with `if file_upload_X.value:` first, so the one genuine behavioral difference (`GreekUtils.load_data` returns `None` on no-upload where the old module returned a default `DataFrame`) is provably unreachable here — the fallback branch never executes at any of the 30 call sites (3 per chapter × 10). `get_words`'s only difference (drops blank-`Word` rows) is a strict improvement, not a regression. Also fixed a real latent bug found along the way: `gu2`'s constructor was missing the `pd_module` argument in all 10 chapters — silently broken (would `AttributeError` on `self._pd`) the moment anything routed through it needed `self._pd`, which nothing did until this migration. Verified via full test suite + live interactive sessions (dropdown rendering, table selection) on multiple chapters, not just "0 errors" — see [[project_ellinika_b_gu2_migration]] in Claude's memory for the fuller investigation if picking this back up.

**Every chapter's cell IDs are their own thing, unrelated to any other chapter's** — confirmed repeatedly across the whole rollout (e.g. `tZnO`/`CLip`/`YECM` each mean a *different* cell in every one of chapters 6/7/8/9/11/12) — never assume an ID's meaning carries across chapters, even ones migrated back to back; always re-read each cell's actual content before touching it. See "Converting a chapter's test forms" below for the full worked history if a *new* chapter is ever added to the course.

The **index/topbar infrastructure is unified** — Ellinika Β's own `chapter_NN_notebook.py` and course `notebook.py` both use the normal `eee_project` `ConfigStore`/`eee_topbar` for navigation, same as everywhere else. It's specifically the drill machinery (noun/verb/adjective testing) that varies by chapter. Don't assume either API applies without checking the specific chapter's actual imports first.

## EEE test functions

**All 10 chapters** now use `eee_project`'s `GreekUtils` (`gu2`), real Enter-key navigation:

| Test | Widget | Drill (check + display + nav) |
|------|--------|-------------------------------|
| NOUNS | `gu2.paradigm_drill_widgets(labels=gu2.noun_slot_labels(active_cases), ...)` | `gu2.noun_paradigm_drill_form(...)` |
| VERBS | `gu2.paradigm_drill_widgets(labels=gu2.verb_slot_labels(active_slots), ...)` | `gu2.verb_paradigm_drill_form(..., verb_meta=verb_meta, tense=tense_selector.value)` |
| ADJECTIVES | `gu2.paradigm_drill_widgets(labels=gu2.adjective_slot_labels(mode, active_slots=...), ...)` | `gu2.adjective_paradigm_drill_form(..., adj_meta=adj_meta, mode=mode_selector.value)` |
| PRONOUNS | `gu2.paradigm_drill_widgets(labels=gu2.pronoun_slot_labels(mode, active_slots=...), ...)` | `gu2.pronoun_paradigm_drill_form(..., pron_meta=pron_meta, mode=mode_selector.value)` |

**2026-08-14: `adj_meta`/`pron_meta` are required keyword-only args as of `eee-project` 1.7.0/1.7.1** — `adjective_drill_meta(word, mode)`/`pronoun_drill_meta(word, mode)` compute them per-word, and `active_slots=getattr(meta, "active_slots", None)` feeds into the matching `*_slot_labels()` call so a word missing a form (e.g. κανένας has no plural) shows fewer fields instead of an uninformative "?" — see `eee-project/docs/api-patterns.md`. Chapter_03 is the first (only, as of this date) chapter updated to this; chapters 1/2/4/6-9/11/12 still call `adjective_paradigm_drill_form`/`adjective_slot_labels` without these args, which will start raising `TypeError` once a newer `eee-project` is published to PyPI (their PEP-723 headers pin `eee-project>=1.1.0`, an open-ended constraint) — worth the same fix before that happens, not urgent today since PyPI still serves 1.6.0.

**Historical note (the old API, retired 2026-07-23):** every chapter previously used the free-function `gu` module — `gu.create_noun_test_ui(...)` / `gu.check_noun_test(word, answer, mode='simple'|'article')`, `gu.create_verb_test_ui(...)` / `gu.check_verb_test(word, answer, tense)`, `gu.create_adjective_test_ui(...)` / `gu.check_adjective_test(word, answer, mode=...)` — no Enter-key support, Submit/Skip/Clear buttons only. No chapter calls these anymore; kept here only in case an old commit needs cross-referencing. The `eee` skill of `greek-eee-skills` does not use them any more: its `references/CURRENT-API.md` lists them as retired.

TSV format: `Word\tTranslation`, English headers, hardcoded by the library — never translate the headers themselves, only the notebook's own UI strings.

## Notebook cell structure (canonical order) — verified 2026-07-25 across all 10 chapters

Cell **file order = visual page order** in marimo (same rule as the Odyssey course). Every chapter should follow chapter 1's layout exactly:

```
eee_topbar cell                              (topbar, always cell 1)
language picker cell                          (cell 2 — the row under the top bar, language_picker)
# Title                                       (cell 3 — course/chapter heading + molab badge)
[Grammar cell(s), in the chapter's own topic order]
# Useful phrases cell
# Pronunciation cell
# Test 1 heading  →  [Noun section cells]
# Test 2 heading  →  [Verb section cells]     (includes # Tense selector)
# Test 3 heading  →  [Adjective section cells]
# Test 4 heading  →  [Pronoun section cells]  (chapter_03 only, as of 2026-08-14 -- see the PRONOUNS row above)
── settings cluster, always at the very end, in this order ──
t_ui = gu2.ui_label
# Language selector
# Imports
# Modern Greek eee_project: imports
# Modern Greek eee_project: backend setup
```

**Chapter 2 violated this twice, both found by the user directly in the rendered page and fixed 2026-07-24/25 (bug-1385, bug-1391):** first the Tense-selector cell sat in a gap where "Test 2 heading" was missing entirely; separately, 4 settings-type cells (`Imports`, `t_ui`, `Language selector`, plus one Grammar cell) sat between the topbar and Title, pushing Title to position 6. Both fixed via `code_mode` `move_cell`/`create_cell`. **All 10 chapters were confirmed to put Title right after the top bar and to keep the full settings cluster at the end** (since 2026-11-30 the language picker cell stands between the two) — re-check with the disk-only script pattern in `check_top_order_all.py`-style regex extraction (no live session needed) before assuming a chapter is fine.

**Known cosmetic label-wording variants — not bugs, don't "fix" them into false uniformity:** chapters 6/7 have `# Language selector` positioned *before* `t_ui = gu2.ui_label` instead of after (both still correctly in the end cluster, just swapped with each other — harmless, no dependency between them); several chapters use `# Adj file upload`/`# Adj table` instead of `# Adjective file upload`/`# Adjective table`; 4 chapters use `# Mode selector — language-dependent` instead of plain `# Mode selector`. A structural check should normalize these wording differences before comparing chapters, the same way the Odyssey course's own landmark-sequence check does.

## Editing an existing chapter

Use the `marimo-pair` skill against `chapter_NN/chapter_NN_notebook.py` — never hand-edit the `.py` file directly while a session might have it open. From inside the chapter directory: `marimo edit chapter_NN_notebook.py --no-token --no-skew-protection --headless -p <port>`, then drive it via `code_mode` (`ctx.cells`, `ctx.edit_cell`, `ctx.run_cell`).

## Converting a chapter's test forms to the Enter-enabled widget

**Status: DONE for all 10 chapters (2026-07-22 to 2026-07-23) — this whole course has no chapter left on the old widget API.** The old `gu.create_noun_test_ui()`/`create_verb_test_ui()`/`create_adjective_test_ui()` widgets had no Enter-key support (Submit only worked via mouse click); `eee_project`'s `make_paradigm_form`/`paradigm_drill_widgets`/`*_paradigm_drill_form` (the same mechanism Ancient Greek's Palaestra course already uses) has real Enter-key navigation, per-slot labels, and Prev/Next/Restart. If this course ever gets a new chapter added, or another EEE course needs the same conversion, this section plus "What to keep, what to replace" and the code pattern under "Tense selector policy" below are the complete recipe — read both before starting.

Conversion order and per-chapter specifics (chapter_01 first, 2026-07-22, as the reference pattern; the rest 2026-07-23 in chapter order after user prompts of "go"/"go next" once the pattern was established):

| Chapter | `_default_tense` | Notable |
|---------|-------------------|---------|
| 1, 2, 3 | — (no verb-tense grammar focus) | chapter_01 built by hand first; ch2/ch3 built directly on `make_paradigm_drill_state` |
| 4 | `"present"` | User first noticed the gap by comparing ch4 against ch1-3 visually |
| 6 | `"aorist"` | First chapter where a tense-selector default was deliberately chosen, after the user rejected a *restricted* option-set approach (see "Tense selector policy") |
| 7 | `"imperfect"` | First chapter migrated by reading every cell's content before building the delete list (a bug-1344 near-miss on ch4 taught this) |
| 8 | `"future"` | 3 extra grammar cells ahead of Test 1 shift every downstream cell ID — first clean confirmation that cell IDs never carry across chapters |
| 9 | `"future_continuous"` | Cumulative-review chapter — old code already offered all 5 tenses |
| 11 | `"future"` | Old code's EL label had a "(Απλή Υποτακτική)" subjunctive-doubling note the new `gu2.tense_dropdown_options()` doesn't reproduce — deliberately not replicated, to keep one canonical tense-selector snippet across all chapters rather than per-chapter label variants; the fact itself is still taught in the chapter's own Grammar cells |
| 12 | `"future"` | Old code excluded `future_continuous` entirely (4 tenses only) — new selector correctly offers the full 5-tense set per the settled policy |

Every migration used the identical mechanical procedure: read every cell's actual content fresh (never trust cell IDs or names from a previous chapter), delete the obsolete Test 1/2/3 cells section by section, re-verify the remaining cell list before creating replacements, create the new cells from chapter_03's own live cells as the template, and verify live with a real table-row selection (not just "0 errors") before moving to the next section. Full blow-by-blow mechanics and bugs hit along the way: bug-1343/1344 (ch4), bug-1345/1346 (tense-selector policy reversal), bug-1347 (ch6), bug-1348 (ch7), bug-1349 (ch8) in `.wolf/buglog.json`; ch9/11/12 followed the same pattern without new incidents.

**What to keep, what to replace.** Per section (noun/verb/adjective), the file-upload cell, TSV auto-load, and the checkbox-selectable `mo.ui.table(..., selection="multi")` reference table are untouched — that vocab-picking UX has nothing to do with the Enter-key gap. Only the actual "current word → form → check → display → skip/clear handlers" cluster gets replaced, collapsing to 4 cells (state / form / check button / drill) from ~13-15 old cells per section. Seed the word queue with `random.sample(selected_words, len(selected_words))` once (in the state cell) rather than `random.choice()` on every render — the shared drill mechanism always takes the queue's first item as "current," so a one-time shuffle reproduces the old random-order feel without needing library changes.

**Superseded 2026-07-28 — `gu` is now gone entirely, see "Architecture" above.** This section originally said to add `eee_project` alongside the old `gu` module rather than replace it, since `gu.load_data`'s no-upload fallback genuinely differs from `gu2`'s. That difference turned out not to matter: every real call site checks `if file_upload_X.value:` before calling `load_data` at all, so the differing branch is dead code here specifically. Register `modern-greek` + `unimorph` backends and `set_chain` before constructing `gu2` (`GreekUtils(ModernGreekBackend(), mo, pd, eee_module=eee, config=MODERN_GREEK)` — note `pd` as the 3rd positional arg, missing in every chapter until 2026-07-28) still applies.

**Use `gu2.make_paradigm_drill_state(initial_words)` for the "words + state" cell, not a hand-copied `mo.state()` block.** Flagged during chapter_01's own `/simplify` pass (identical ~15-line block, only an `_n`/`_v`/`_a` suffix differing across the three POS sections) but deliberately not built there — it was new public library surface, better scoped as its own change. Built in `eee_project` v0.7.0 (2026-07-22) and used directly for all three of chapter_02's sections; chapter_01's original hand-copied blocks were also migrated to it the same day. Returns the same 10-pair, 20-value tuple `_pack_paradigm_state` already names as one unit — unpacks directly as the first 20 positional args to `verb_paradigm_drill_form`/`noun_paradigm_drill_form`/`adjective_paradigm_drill_form`, no repacking. Full signature and a worked example: `eee-project/docs/api-patterns.md`, "Paradigm drill (3-cell API)".

**Tense selector policy (settled 2026-07-23, after a same-day reversal — read this whole entry before touching any chapter's tense selector): always the FULL tense set as options, never a restricted subset — only the DEFAULT selection is chapter-specific.** `gu2.tense_dropdown_options(lang=lang)` (no filter param) returns *every* tense in `modern_greek`'s tense-labels TSV unconditionally — use it completely unfiltered. Pick the default via an explicit `_default_tense = "<key>"` lookup (fall back to `next(iter(...))` only if that key isn't present), not via list ordering or a filtered dict:

```python
_tense_options = gu2.tense_dropdown_options(lang=_lang)
_default_tense = "present"  # whichever tense this chapter's own lesson focuses on
_default_key = next((k for k, v in _tense_options.items() if v == _default_tense), next(iter(_tense_options)))
tense_selector = mo.ui.dropdown(
    options=_tense_options,
    value=kept_label(_tense_options, "tense", _default_key),  # the kept tense on a new language
    label=t_ui("tense_label", _lang),
    full_width=True,  # the label stands above the menu, which can shrink to the width of a phone
    on_change=keep("tense"),
)
mo.hstack([tense_selector], justify="start")  # the menu keeps its natural width on a wide page
```

Keep `full_width=True` and the `mo.hstack` when you copy this cell: without them the Russian row is 92 to 99 px wider than a 390 px screen (2026-12-02; the menu is in a shadow root, so a page style cannot fix it).

The verb state cell reads `tense_selector` (`_ = tense_selector.value`), so a new tense starts a new round and an answer is never graded by another tense.

**History, so the reasoning doesn't get lost:** chapter_04's migration first added a `_b1_tenses` allowlist (restoring the exact filter its own pre-migration code had, after the user asked for "subset of verb's forms, like in old form"). Investigating that request surfaced that chapters 6/7/8/9/11/12 each hardcoded a DIFFERENT pre-migration subset — chapter_06 aorist+present only, chapter_07 imperfect+present only, chapter_08 future+present only (each restricted to just the one new tense that chapter's grammar introduces), chapter_09/11 all 5 (cumulative review, but *defaulting* to their own focus tense — future_continuous and future respectively — via list order), chapter_12 4 tenses excluding future_continuous. On seeing this spread, the user reconsidered and explicitly rejected the "restrict the option set" approach in favor of "full set always, smart default only" — reasoning: a student should be able to review *any* known tense from the dropdown, not just the ones a restrictive per-chapter allowlist happens to permit. Chapter_04 was corrected the same day to drop `_b1_tenses` entirely (`_default_tense = "present"`, since chapter_04's own grammar focus is adjective morphology, not a tense) — **this is now the ONE canonical pattern used by all 10 chapters**, not a per-chapter judgment call: full unfiltered `gu2.tense_dropdown_options()`, only `_default_tense` varies (see the table in "Converting a chapter's test forms" above for each chapter's value). If a new chapter is ever added to this course, give it the full 5-tense dropdown too — never carry over a restricted option set from the old API, even if that chapter's own pre-migration code had one.

**Design calls already made for chapter_01/chapter_02/chapter_03** (apply the same defaults unless a chapter has a specific reason not to):
- Nouns: one `mode_selector_n` radio (options keyed `"simple"`/`"article"`, `article=mode_selector_n.value == "article"` passed to `noun_paradigm_drill_form`) replaces the old side-by-side simple+article pair — the new widget only supports one mode per instance, so a toggle instead of two forms. **Keep the option labels short — just the "no article"/"with article" state, not a restatement of the mode name**: `{"no article": "simple", "with article": "article"}` (en); `{"без артикля": "simple", "с артиклем": "article"}` (ru); `{"χωρίς άρθρο": "simple", "με άρθρο": "article"}` (el). The first version of this (chapter_01/chapter_02's initial pass) used longer labels like `"Declension (no article)"`/`"Article (with article)"` — corrected the same day once pointed out; don't reintroduce the longer form in a new chapter.
- A separate, independent `indefinite_toggle_n` (`mo.ui.switch`, default `False`, label `t_ui("indefinite_label", lang)`) tests indefinite articles — orthogonal to `mode_selector_n`, not a third mode. **Only show it once the definite article is already being tested** — it makes no pedagogical sense in `"simple"` (bare-noun) mode. This needs three things, not two:
  1. A creation-only cell (`indefinite_toggle_n = mo.ui.switch(...)`, no `mode_selector_n` dependency, nothing displayed) — a cell that both builds a `mo.ui.*` widget and reads other reactive state resets the widget to its construction-time default on every rerun of that cell (confirmed empirically), so keep this cell free of anything that changes when the mode toggle flips.
  2. A separate display-only cell: `indefinite_toggle_n if mode_selector_n.value == "article" else mo.md("")`.
  3. **A guard everywhere `indefinite_toggle_n.value` feeds the drill** (both the label-building cell and the drill cell itself): `_indef_n = indefinite_toggle_n.value and mode_selector_n.value == "article"`, then use `_indef_n`, never the bare toggle value. Reason: hiding cell 2's *display* doesn't reset the toggle's underlying value — a student can flip it on, switch back to simple mode (toggle now invisible but still `True` underneath, since cell 1 has no reason to rerun), and without this guard the drill would silently keep expecting indefinite-article slots that no field on screen asks for.
  Both creation cells run again on a language switch, since their labels depend on `language_selector`; each widget then starts from the kept choice (`value=` from the lesson's `kept` dict, `on_change` records it — root `AGENTS.md`, "The choices on a language change"). That is distinct from the mode-switch case above. See `eee-project/AGENTS.md`'s "Widget creation and conditional display belong in separate cells" for the general rule.
- No separate "Clear" button — the new mechanism's button row is Check/Prev/Next only (Prev is new: goes back to fix an earlier word, which the old test couldn't do at all).
- `meaning_label=`: pass `t_ui("translation_label", lang).rstrip(":")`, not the raw string — `_paradigm_drill_form` appends its own colon; passing a label that already ends in `:` renders "Translation::" (double colon — actually shipped once during chapter_01's conversion, caught by a live Playwright check, not by reading the code).
- Multi-branch display cells (e.g. verb's "no tense selected" / "no words" / "drill" three-way branch) need the `_output = ...` / bare-`_output` pattern, not `if/elif/else` with `mo.md(...)` calls directly in each branch — marimo only captures a cell's final *bare expression* as output, not an expression buried inside a statement branch. A single ternary (`A if cond else B`) is fine as-is (used for nouns' two-way branch); reach for `_output =` once there are three or more branches.

**Testing note**: `mo.ui.table`'s row/select-all checkboxes are NOT plain `<input type="checkbox">` — they're React Aria Components inside `<marimo-table>`'s shadow root, reachable via `[role="checkbox"]` (same shadow-DOM-piercing requirement as the paradigm-form widget itself). `mo.ui.radio` renders as its own separate `<marimo-radio>` custom element — clicking through its DOM wasn't successfully reproduced live; verify a mode/radio toggle's effect via `ctx.set_ui_value(radio_element, "<option key>")` instead (in one call), then check the result in a *separate* later call. A fresh Playwright page also connects in read-only "reader" mode if another session is already open — click the "Take over" button first or interactions silently no-op.

**If you add or remove a cell while converting a section (e.g. a mode-selector radio, like chapter_01's noun Simple/Article toggle), read `marimo-pair`'s own gotchas.md entry on `create_cell`/`delete_cell` repositioning other cells first** — this bit hard during chapter_01's own conversion: adding one new cell caused an unrelated `edit_cell` call (targeting an ID read earlier in the same batch) to silently create a duplicate cell in the wrong place, while a completely different, already-converted cell (verb state) went missing outright elsewhere in the same file, no error either time. Only caught via a full grep-the-saved-file sweep, not by trusting "no exception was raised."

## Adding a new chapter

**Don't hand-build one.** Use the `eee` skill in `greek-eee-skills` (installed as a Claude Code plugin skill, or as a personal skill in the container) — it clones the canonical chapter (`chapter_09`) with `clone_lesson.py`; you replace the content cells and the data files, and `check_lesson.py` checks the result. Its profile `references/profiles/ellinika-b-chapter.md` knows the Ελληνικά segment structure (`Λέξεις, λέξεις` / `Πώς το λένε;` / `Για δες` / `Φωνή-γραφή`) and the data-file rules. Read that skill's `SKILL.md` for the stages and checkpoints before starting.

## Verifying chapter_NN_extracted_content.md against the textbook

`chapter_NN_extracted_content.md` is a NotebookLM extraction — treat it as a draft, not ground truth. NotebookLM has bled content from adjacent chapters and invented ungrounded examples in this repo before (Chapter 1: 8 nouns + 3 verbs from Chapter 2 in the TEST WORDS section, an elision example that doesn't appear anywhere in Chapter 1, a Nom/Acc/Voc table that didn't match any grammar box in the chapter; Chapter 2: 7 of 26 vocabulary words and ~9 "room vocabulary" TEST WORDS that don't appear anywhere in the chapter, `nouns.tsv`'s first 8 entries were literally Chapter 1's grammar-paradigm words). The bleed goes in both directions — don't assume only "the current chapter minus one" is at risk. Before trusting an extraction, cross-check it page-by-page against `/home/sadov/work/greek/books/Ellininka/Ελληνικά Β - Επίπεδο Β1 - 2013.pdf`.

**Page numbering**: the PDF's internal page index is +1 off the printed page number in each page's own footer (PDF-internal N = printed page N-1). When a user cites "page N" for this book, don't assume which numbering they mean — check a page's own printed footer against what you'd expect.

**Transcribe verbatim, box by box — never merge, template, or genericize.** Each `Πώς το λένε;` / `Για δες` box is a separate, self-contained unit in the book; keep it that way in the extraction, one subsection per source page, phrases in the book's own order. Demonstrated failure modes:
- Merging near-duplicate phrases from different boxes into one invented composite row (e.g. collapsing "Παρακαλώ." / "Λέγετε;" / "Εμπρός;" / "Ορίστε;" — four separate greetings from three different boxes — into a single "/"-joined row).
- "Completing" a box's own phrasing with words the book didn't use (e.g. the book's own box says "Μπορώ να μιλήσω με την κυρία...;" — don't add "/τον κύριο" yourself just because it reads naturally).
- **Missing an entire second box on the same page.** A grammar page can carry more than one `Για δες` box side by side (e.g. Chapter 2 p. 28-29 has a definite/indefinite/no-article comparison table on p. 28 *and* p. 29 has its own separate definite-article box plus a much longer no-article list — it's easy to fully transcribe the first box, treat the page as done, and never notice the second one sitting right next to it). Scan the *whole* page image for every boxed unit before writing the section, not just the first one you recognize.
- **Flattening a paired weak/strong pronoun table into a generic summary.** The book prints personal-pronoun grammar (accusative in Ch. 1 p. 21, genitive in Ch. 2 p. 33) as **two parallel tables** — a weak-form table and a strong-form table — whose example sentences are literal continuations of each other, row by row (the strong-form sentence repeats the weak-form sentence and adds a contrastive tag or clarifying parenthetical). Collapsing this into one "Person | Weak | Strong" table plus a separate flat bullet list of examples loses the actual pairing relationship and is *not* what's on the page — reproduce it as the book's own two tables, "—" for any row the book itself leaves blank. This exact mistake happened independently in both Chapter 1 and Chapter 2 before being caught — treat any pronoun-paradigm box as a likely candidate for this, not just these two chapters.
- **Flattening a "Λέξεις, λέξεις" vocabulary box into a generic `Word | English | Russian | Type` table.** This box is not always a plain word list — the book routinely **bolds only part of an entry** to highlight the specific collocation being taught (e.g. p. 86: κρασί **χύμα** — "wine sold loose/on tap", not just "wine"; **παραγγέλνω** → παραγγελία, showing the verb→noun derivation with an arrow), and mixes in **multi-word phrases and idioms** that have no single-word form at all (δικής μας παραγωγής "of our own production"; μαθαίνω κάτι απ' έξω "to learn by heart"; φαγητό της ώρας "made-to-order food"; χάνω το χρώμα μου "to lose face"). Reducing every entry to a bare dictionary headword for a flat table drops the bold signal entirely and — worse — silently omits any entry that has no clean single-word form to put in the `Greek Word` column, since a table built by walking the *TSV candidates* rather than the *box itself* never has a row to put them in. Caught in chapter_06 (2026-07-23) — user spotted `κρασί χύμα`/`φαγητό της ώρας` missing from the `.md` entirely. **Fix: give each `Λέξεις, λέξεις` box its own per-page table** (same discipline as `Πώς το λένε;`/`Για δες` boxes), Greek column preserving the book's own bold inline (`κρασί **χύμα** (το)`), `Type` marking multi-word entries as `phrase`/`expression`/`idiom` (never `noun`/`verb`/`adjective` — those are reserved for genuinely single-word, TSV-drillable entries). Keep a separate "recurring vocabulary" table below the per-page ones for words that matter across the chapter but aren't from an explicit box — don't merge the two categories back together. Before adding any *new* single word surfaced this way to `nouns.tsv`/`verbs.tsv`/`adjectives.tsv`, confirm the backend actually has a paradigm for it (`gu2._paradigm(word, pos)` should return a non-empty dict) — chapter_06's own `μαγειρευτός` (from `μαγειρευτό φαγητό`) looked like a plausible standalone adjective but returned `{}`, i.e. not in the lexicon at all; it only exists in the `.md` as part of the phrase, not as a TSV row.

- **Assigning an unlabeled adjacent box to the wrong neighbor.** Not every box on a page carries its own icon+header — the book sometimes prints a second, visually plain panel right next to a labeled box, continuing that box's theme without repeating the label. Chapter_12 p. 191 has three panels at the bottom: a labeled green "Πώς το λένε;" box (4 lines), an unlabeled beige box of symptom/treatment collocations (βγάζω ακτινογραφία, έχω κάταγμα, ζαλίζομαι = νιώθω ζαλάδα, παίρνω παυσίπονα, βάζω πάγο), and a separate labeled "Λέξεις, λέξεις" notebook-icon box (6 bare headwords). The unlabeled middle panel is conversational-phrase content (verb collocations, "how you'd say it"), not vocabulary — it belongs with the green box, not the notebook-icon one. Caught 2026-07-23 when the user pointed at the beige box by name after the `.md` had folded it into the Vocabulary table instead: "'Πώς το λένε;' has more than 4 lines, look to this box." **Fix:** when a page has more than two boxes, don't default an unlabeled one to whichever named box is graphically closest or most similar in content-shape (word-list-shaped ≠ automatically "Λέξεις, λέξεις") — read the box's own *content register* (is it complete/near-complete utterances a speaker would say, or bare dictionary headwords?) and match it to the box it thematically continues. p. 187's "Πώς το λένε;" box on the same chapter, by contrast, really is just one labeled box with multiple internal sticky-note colors — not every multi-panel page has a hidden third box; check each one on its own terms.

Repetition across boxes (the same short phrase, e.g. "Εμπρός;", appearing in more than one box) is expected and correct — don't dedupe it away.

**Preserve bold-word highlighting in `Για δες` boxes**, and **check separately for color** — they are two different devices, not one. The book bolds the specific word (or case-ending, inside declension-table cells) that demonstrates the grammar point in each example sentence — real pedagogical signal, not typesetting decoration. Mark it with markdown `**bold**` when transcribing. Independently, the book also colors specific *letters* red inside some declension-table words, unrelated to the case-ending — confirmed on the word λέξη in **both** Chapter 1 (p. 17, Nom/Acc table) and Chapter 2 (p. 37, Genitive table): the letter **ξ** is red in every inflected form of λέξη, while the bold case-ending stays black. This looks like a spelling callout for that one letter (ξ = a single letter for /ks/, a common learner confusion with κσ) — not a grammar highlight, and not something to skip just because it isn't bold. Represent it in the `.md` file with inline HTML (`λ<span style="color:#c00">έξ</span>η`) — renders red on GitHub and in this repo's own notebooks, reads as plain text elsewhere — and carry the *same* real color into the notebook cell (see below), not just a text note. `Πώς το λένε;` phrase boxes are plain text with neither device — don't invent emphasis there.

**`Φωνή-γραφή` (pronunciation/spelling rules) is a real 4th segment type**, confirmed present in Chapter 1 (pp. 18, 20, 22 printed) and Chapter 2 (p. 38) but **documented in `greek-eee-skills`'s `ellinika-segments.md` (section 4)**, next to the three standard segments (`Λέξεις, λέξεις` / `Πώς το λένε;` / `Για δες`). Check for it in every chapter and give it its own section in the extraction when present — it doesn't fit cleanly under GRAMMAR. Its rules are chapter-specific (Ch. 1: σ/ς+π/τ/κ nasal assimilation, τ'/μ'/σ' elision; Ch. 2: σ/ς voicing before voiced consonants, μου/σου/του elision) — don't assume one chapter's rules apply to another.

## The deployed notebook's own cells need the same verification — not just the .md file

**Fixing `chapter_NN_extracted_content.md` is necessary but not sufficient** — the corrected reference `.md` is not what students actually see.

- Both Chapter 1 and Chapter 2's live `chapter_NN_notebook.py` had their own Grammar/Phrases `mo.md()` cells (all three languages), built from the *same uncorrected* NotebookLM extraction, carrying the identical fabricated content — one invented phrase ("Το ενοίκιο είναι λογικό.") appeared verbatim in both the `.md` file and the live notebook.
- After correcting the `.md`, always check the notebook's own cells for the matching content and rebuild those too.
- Cell naming/count varies per chapter — Chapter 1 uses one combined Grammar cell, Chapter 2 splits into four. Search cell first-lines for `# Grammar`, `# Useful phrases`, `# Pronunciation`, or just inspect the real structure with `marimo-pair` rather than assuming.

When rebuilding a notebook cell that needs real inline color (not just bold), `mo.md()` renders raw HTML inside markdown fine (only `<script>` tags are inert, `<style>`/`<span style=...>` work normally) — use an f-string cell body with a `_XI = "<span style=\\"color:#c00\\">έξ</span>"` -style variable interpolated into the table cells, rather than trying to fake color with markdown syntax (verified: renders as real `rgb(204,0,0)` in the browser, checked via Playwright computed-style inspection).

**Check whether a chapter's `_ru.tsv` files are actually live before treating a Russian-translation fix as pure housekeeping.** Chapter 1's `chapter_01_notebook.py` only reads plain `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` — `nouns_ru.tsv` etc. are used only by the dead `chapter_01_notebook_ru.py` legacy variant. Chapter 2's `chapter_02_notebook.py` actively switches to `nouns_ru.tsv`/`verbs_ru.tsv`/`adjectives_ru.tsv` when `language_selector.value == 'ru'` — a real, live code path. Grep the deployed notebook for `_ru.tsv` before assuming which case you're in; it varies per chapter. Also watch for plain data bugs while in the TSVs — Chapter 2's `verbs.tsv` had `επισκευάζω` listed twice.

## EL-branch Phrases cells can render Greek-only, with zero gloss — checked and fixed 2026-07-23

A chapter's live notebook Phrases cell should render a proper `| Ελληνικά | Αγγλικά |` two-column table for the `_lang == "el"` branch, same as the `ru`/`en` branches — but not every chapter did. Confirmed and fixed in chapter_07 (combined Vocabulary+Phrases cell, bulleted-list format rather than a table), chapter_09, chapter_11, chapter_12 (all three: single-column `| Φράση |` table, literally zero second column, zero gloss). Fix applied in every case: reuse the exact English strings already sitting in that same cell's own `else` (English) branch — never re-translate from scratch, and never guess at a translation the cell doesn't already have written down close by. Chapters 1, 2, 4, 6, 8 were checked directly and already had a real translation table — no fix needed there.

**Chapter 3 is a deliberate exception, not a leftover bug.** Its EL branch does have a second column, but it's headed "Εξήγηση" (Explanation) and holds a Greek-language paraphrase of the phrase, not a translation — translating Greek into Greek doesn't serve an EL-reading student, so a paraphrase serves as the gloss instead. Chapter 7's Vocabulary block (as opposed to its Phrases block, which *was* fixed) uses the same idea — Greek dash-definitions after each headword rather than an English gloss. Both were left alone by explicit user scoping ("Fix all four (7, 9, 11, 12)") — don't fold chapter_03's phrases or chapter_07's vocabulary into a future translation-gap sweep without checking first; this was a deliberate exclusion, not something that got missed.

Verifying this needs the actual rendered EL-branch HTML, not just "0 errors" — switch the notebook's `language_selector` with `ctx.set_ui_value(ls, ["Ελληνικά"])` (the dropdown takes the option **label** in a list, not the mapped value — `ctx.set_ui_value(ls, "el")` raises `AssertionError: Dropdowns only support a single value`), check `cell.output.data` in a separate later call, then reset the selector back to its own coded default (`value="English"` in every chapter's `language_selector` construction) before moving on. It's ephemeral session state, never saved to the file, but leaving it switched mid-session is a rough handoff if the user has the tab open live.

## Grammar/Pronunciation example sentences can be untranslated even when Phrases cells are fine — checked and fixed 2026-07-24

The Phrases-cell fix above (2026-07-23) only covered cells literally named/tagged as Phrases. User reported a second, broader gap the same way: "look at greek phrases -- they don't have translations!" — pointing at Grammar section headings like "Indirect Questions (Πλάγιες Ερωτηματικές)" first misread as just the EL/English-selector default (not a bug), then corrected: the real issue is that **Grammar and Pronunciation cells' own example sentences** (inside tables, bullet lists, inline examples) had zero translation in *any* language branch, not only the EL branch. Confirmed and fixed across every chapter (1, 2, 3, 4, 6, 7, 8, 9, 11, 12).

**Categorization used to scope the fix** (proportionality judgment call, applied consistently):
- **Full narrative example sentences demonstrating grammar in context** — need translation. This is what the user's report targets.
- **Pure conjugation/paradigm/word-form reference tables** (e.g. ch06/ch08's Aorist/Future conjugation tables, ch11's Formation/Irregular-verbs tables, pronunciation elision/glide word-lists with no sentence-level meaning) — do **not** need translation, same as an inflection table doesn't need glossing.
- **Dense prose lists of many short set-phrases/vocabulary items** (e.g. ch02's Articles "no-article set phrases" list, ch03's Indefinite-Pronouns-II usage table) — treated as reference/vocabulary content, not exhaustively translated, to keep the fix proportionate to a task covering dozens of cells. ch02's `BYtC` (Articles) is the clearest example: only the core 5-row comparison table got translated; two much longer prose-list sections were deliberately left alone.

**EL-branch policy matches the Phrases-cell precedent**: EL gets an **English** gloss, not a Greek paraphrase. Several cells had EL using a Greek-paraphrase-as-"translation" pattern (e.g. ch12 `PKri`, ch03 `PKri`, ch02 `lEQa` — "Δεν έχω ξανασυναντήσει τέτοιον άνθρωπο." offered as a "translation" of "Πρώτη φορά γνωρίζω τέτοιον άνθρωπο.") — upgraded to English glosses for consistency, not left as-is.

Fixed cells per chapter (Grammar/Pronunciation cells only; Phrases cells were already handled in the 2026-07-23 pass): ch01 `vblA` (weak/strong pronoun tables + noun-declension examples); ch02 `Kclp`, `lEQa`, `emfo`, `BYtC` (core table only), `RGSE`; ch03 `vblA`, `bkHC` (joke-example line only), `lEQa`, `PKri`, `Xref`, `BYtC` (tongue-twister line only); ch04 `vblA`, `lEQa` (one worked example only — word lists are a listening-discrimination drill, left alone); ch06 `vblA`, `PKri`; ch08 `SFPL`; ch09 `Xref`, `bkHC`, `lEQa`, `SFPL`; ch11 `Xref`, `SFPL`, `RGSE`; ch12 `bkHC`, `lEQa`, `PKri`, `Xref`, `SFPL`. Chapter 7 needed no fix at all — both its Grammar and Pronunciation cells already had full translations in every language branch. A few chapters had cells checked and confirmed already-correct or deliberately out of scope (pure tables) — see per-chapter session history if the exact list matters; the point is every chapter was checked, not skipped.

Same verification method as the Phrases fix: render the actual EL-branch HTML via `ctx.set_ui_value(ls, ["Ελληνικά"])` + read `cell.output.data` in a later call (not just "0 errors"), then reset the selector to `"English"` before moving on.

## Dead state cells and hardcoded UI_STRINGS — found via `/simplify` 2026-07-24, both fixed same day

Two findings from a 4-angle `/simplify` review, initially left unfixed pending user confirmation (cell deletion needs an explicit go-ahead per `marimo-pair`'s "deletions are destructive, ask first" rule; the `UI_STRINGS` fix needed a new shared TSV+method in `eee_project`, out of `/simplify`'s own scope) — user replied "fix unfixed" and both were resolved the same day:

- **Dead `tbl_sel_n`/`set_tbl_sel_n` and `session_total_n`/`set_session_total_n` `mo.state()` pairs, one per POS section, in every one of the 10 chapters.** `set_tbl_sel_n` was never called anywhere (`initial_selection=tbl_sel_n()` always evaluated to its initial `None`); `session_total_n` was read only by the same cell that set it. Leftover from before the `make_paradigm_drill_state` migration retired the old completion-message templates that used to consume it. **Fixed**: deleted the 3 state-init cells and stripped the bump-block from the other 2 affected cells per section (30 sections, 10 chapters) via one generic regex-driven `code_mode` script — `state_init_re` matched the whole 2-line `mo.state()` declaration cell for outright deletion, `bump_re` stripped just the 5-line `if/else` block from the words+state cell, and every `initial_selection=tbl_sel_n()` was replaced with `initial_selection=None`. Verified identical across all 10 chapters before applying (dry-run first). Chapters 1-3 had no live session at the time — see the marimo-pair note below for how a session was established without a browser.
- **`UI_STRINGS`/`t_ui(key, lang)`, defined identically (structurally) in all 10 chapter notebooks, was itself a hardcoded `{lang: "..."}` dict literal** — the exact shape the project's Translation rule (`~/work/greek/EEE/CLAUDE.md`) forbids, wrapped in a function call that mimicked the compliant `gu2.noun_slot_labels(..., lang=lang)` call shape closely enough to read as compliant at a glance. Confirmed pre-existing (predated every migration/verification pass this session — `git show HEAD` already had it). **Fixed**: added `eee_project`'s `data/labels/ui-{en,ru,el}.tsv` (27 keys, unscoped by Config since this is shared widget chrome, not course grammar) + a `GreekUtils.ui_label(key, lang)` method (`eee-project` v0.8.0), then in each of the 10 chapters replaced the local `UI_STRINGS` dict + `t_ui()` closure with one line: `t_ui = gu2.ui_label` — every existing `t_ui("key", lang)` call site (dozens per chapter) kept working unchanged, no need to touch them individually. **Wording had drifted between chapters** (44 of 81 (lang,key) pairs were already identical, but the other 37 split cleanly into two groups: chapters 1-4 kept older phrasing, e.g. "Select nouns to **test**"; chapters 6-12 had newer phrasing, e.g. "Select nouns to **practice**" — not per-chapter chaos, just a two-stage wording refinement that was never backported to 1-4). Unified on the majority/newer wording (6-12's, falling back to the 5-chapter majority for the 2 keys chapter_06 diverged on internally) — this is a visible, if minor, copy change for chapters 1-4's students, not a pure refactor.

## marimo-pair note

Hit `StaleCellError` on a freshly-opened `code_mode` context while editing these notebooks (even on the first `edit_cell` call) — this is a general marimo-pair gotcha, not specific to this course. Fix and full explanation: `marimo-pair`'s own `reference/gotchas.md`.

**Establishing a session on a `--headless` marimo server with no browser available** (e.g. Chrome extension not connected): `execute-code.sh`/`code_mode` both need an *active session* (`GET /api/sessions` non-empty) — a bare running server process isn't enough, and `--headless` never auto-opens one. Open a real WebSocket connection to `ws://127.0.0.1:{port}/ws?session_id={any-uuid}&file={absolute-path-to-notebook}` (Python's `websockets` library; `session_id`/`file` are marimo's own query-param contract, see `marimo/_server/api/endpoints/ws/ws_connection_validator.py`) and keep it open in a background process — this alone registers a real session, which `execute-code.sh --session {same-uuid}` (or `--port`, auto-selecting the sole session) can then drive normally. A session opened this way has **never auto-run its cells** the way a real browser page-load would — the first `code_mode` operation on it will `NameError` on names a normal session would already have (e.g. a TSV-loader's `df_noun` not existing yet when a downstream table cell runs) even though `full_scan.py`-style "0 errors" checks looked clean beforehand (nothing had run yet to error). Fix: `for cid in list(ctx.cells.keys()): ctx.run_cell(cid)` once, in file/dict order, before doing anything else — marimo's reactive graph resolves correctly cascading top-to-bottom on a freshly-parsed notebook.

**A source edit to `eee_project` (or any editable-installed dependency) never reaches an already-running kernel** — every live session imported the package once at startup; Python's `sys.modules` cache means new methods/functions you add afterward are invisible even though the venv's editable install *does* point at your edited files (`pip show eee-project` confirms `Editable project location`). `importlib.reload()` alone isn't enough either: it re-executes the module and rebinds the module's own `GreekUtils` name to a new class object, but an *already-constructed* `gu2 = GreekUtils(...)` instance's `type(gu2)` still points at the pre-reload class — reload doesn't retroactively re-parent existing instances. Fix, in one `code_mode` call, per live session that needs the new code: delete every `eee_project`/`eee_project.*` key from `sys.modules`, `import eee_project.notebook_utils as new_nu`, then `type(ctx.globals["gu2"]).ui_label = new_nu.GreekUtils.ui_label` (patch the specific new attribute onto the *live* class object, not just re-import) — confirmed this makes the new method immediately callable on the existing `gu2` with no kernel restart. Matches this project's own "reload+patch, don't restart" convention.

## Known gap: bare local-file reads break on a raw pre-publish molab upload

**Superseded 2026-08-01, re-verified 2026-08-27 — this note was just never
updated.** This originally reported (2026-07-31 grep) that all 10 chapters
read their vocab TSVs as bare `pd.read_csv(os.path.join(notebook_dir, ...))`
calls with zero `ensure_file()` protection. Per `~/work/greek/EEE/plans/
TODO.md`'s own DONE entry, this was fixed the very next day (2026-08-01,
commit `dd1d31d`, PR #25) by routing all local reads through
`gu2.ensure_file()` across all 17 affected files course-wide (10 ellinika_b
chapters + 4 Kapodistrias + 3 Zorba). Re-verified directly 2026-08-27: every
chapter's `nouns.tsv`/`verbs.tsv`/`adjectives.tsv`/`phrases.tsv` load now
goes through `gu2.load_vocab_table(filename, nb_dir=notebook_dir,
remote_base=RAW_BASE, ...)`, and `remote_base` being set means
`_resolve_tsv_path` calls `self.ensure_file(...)` internally — confirmed by
reading `eee_project/notebook_utils.py`'s `_resolve_tsv_path`, not just by
grepping for the literal string `ensure_file()` (which is likely why this
note was never updated: the call is indirect, inside a shared helper, not
spelled out in each chapter). The raw-pre-publish-upload gap this section
describes no longer
applies to these four TSVs. See the root `AGENTS.md`'s "Known gap" for the
general mechanism this pattern protects against.

## Vocabulary-table drift and the orphaned `vocabulary.tsv` (fixed 2026-08-27)

A cross-course `/simplify` audit (2026-08-26) found that most chapters keep
two independently-typed copies of the same vocabulary: a live table loaded
from a TSV for the quiz, and a hand-typed reference table (Useful Phrases /
Grammar examples) that nothing keeps in sync with it. Found and fixed
per-chapter drift in ch01 (a character's surname transliterated two ways —
picked one and normalized, no textbook signal either way), ch02 (a dropped
object pronoun), ch04 (word-order variant), ch06 (`phrases.tsv` was simply
missing the "Τι θα πάρετε;" row the 2026-07-23 fix already corrected in the
notebook — see the chapter_06 entry above), ch07 ("Enough already!" vs. the
extraction-verified "Good grief!"), and ch11 (a ferry-phrase wording and,
more substantively, "ο Δεκαπενταύγουστος" had three different translations
across the notebook/`nouns.tsv`/`vocabulary.tsv` — the notebook's fuller
"Feast of the Dormition (August 15th)" was right, matching the extraction's
own Russian gloss; `nouns.tsv`/`nouns_ru.tsv` corrected to match). Each
fix was individually checked against that chapter's own
`chapter_NN_extracted_content.md` or, where the extraction was silent,
resolved by internal consistency — never a blanket "TSV wins" rule (ch06 is
the standing counter-example: its `phrases.tsv` was the one still carrying
a pre-2026-07-23 wrong phrase).

**The orphaned `vocabulary.tsv`, present in all 10 chapters and loaded by
none of them, turned out to be ~100% redundant** with `nouns.tsv`/
`verbs.tsv`/`adjectives.tsv` — not the "distinct content nobody sees" the
initial audit pass suggested. That first read was wrong because
`vocabulary.tsv` writes fuller forms (`νόστιμος, -η, -ο`; `ο/η γείτονας`)
that don't substring-match the plainer forms already in the loaded TSVs
(`νόστιμος`; `ο γείτονας`) — same word, different string, false "unique"
hit. Verified chapter-by-chapter, by hand, after the first automated pass
also flagged chapter_03 entries that were actually already covered by a
`pronouns.tsv` the check didn't look at (`κανένας`/`ίδιος`/`κάποιος`/
`τέτοιος`/`τόσος`) — chapter_03's one remaining candidate, "ο καθένας", is
the pronoun **already documented as fabricated** earlier in this file, so
its absence from `nouns.tsv` was correct, not a gap.

Two genuine, extraction-verified gaps survived this check and were migrated
before deletion rather than silently dropped: ch11's noun "ευκαιρία"
(opportunity) → added to `nouns.tsv`/`nouns_ru.tsv`; and 11 multi-word
phrases in ch08 (3), ch09 (1), and ch11 (7) that exist nowhere else in the
deployed material (not even in those chapters' own `phrases.tsv`) →
migrated to each chapter's `phrases.tsv`/`phrases_ru.tsv`. ch12's 4
"unique" phrases turned out to already be in its `phrases.tsv` (case
difference only) — no migration needed there. All 10 `vocabulary.tsv` (+
ch03's `vocabulary_ru.tsv`) deleted after migration.

**Lesson for next time:** before trusting a "this content exists nowhere
else" claim about an orphaned file, check word-by-word for substring
matches against every plausible sibling TSV, not just the ones a script's
first pass happened to search — formatting differences (gender-ending
suffixes, `ο/η` common-gender markers, inline `=`/`≠` glosses) produce
false "unique" hits far more often than genuinely missing content.

## Idiom/naturalness translation review (2026-08-27) — external AI review checked against the real PDF

The user supplied an external ChatGPT review (`analisys/ellinika_b1/tr-s.md`)
of Russian-translation naturalness across every chapter. Its 6 highest-
confidence "❌ wrong" flags were each checked against the real book page
(`/home/sadov/work/greek/books/Ellininka/Ελληνικά Β - Επίπεδο Β1 -
2013.pdf`), not just accepted — 5 confirmed genuine, 1 (ch12's "προσέξεις τη
μηχανή" → "следить за мотоциклом") was actually **correct as written**:
ChatGPT's suggested "следить за дорогой" would have lost the point, since
page 187's dialogue is specifically about the driver missing *the other
party's motorcycle* (confirmed by "Είδα τη μηχανή την τελευταία στιγμή"
two lines earlier), not a generic road-safety remark.

**Same finding shape as the vocabulary-drift audit above, one file removed:**
for 4 of the 5 confirmed fixes (ch06 ×2, ch08, ch11), `chapter_NN_notebook.py`
— what students actually see — already had the correct translation. It was
specifically the standalone `phrases.tsv`/`phrases_ru.tsv` (and, for ch08,
the `_el`/`_en`/`_ru` source variants) still carrying the older, wrong
version. `tr-s.md`'s own Russian column matches the TSVs, not the notebook —
worth remembering if this review is revisited, since several of its flags
were already non-issues in the deployed material.

ch01's fix was the only one needing a real semantic correction rather than a
consistency sync: "Α, και πού 'σαι..." had been glossed everywhere (this
extraction, all 3 notebook language branches, both `phrases.tsv` files) as
the literal "Oh, and where are you...", but it's a Greek discourse idiom
("oh, and one more thing...") — confirmed via the real p. 10 dialogue, which
is an **answering-machine message** (Foivos leaving Niko a voicemail): a
literal "where are you" question addressed mid-monologue to someone who
isn't there to answer makes no sense, while "oh, and one more thing... tell
Pamplo and the others too" reads naturally. Left the grammar-note mentions
of "(= πού είσαι)" alone — that's a separate, correct point about the vowel
elision itself, not a claim about the idiom's meaning.

## Index notebook + index.tsv

The *published* hub (`modern_greek/ellinika_b/index.html` on the `pages`
branch) is static HTML generated from this course's `index.tsv` by
`tools/gen_hub.py ellinika_b` — see the root `AGENTS.md`'s "Publishing a
lesson/chapter to Pages" (hub key: `ellinika_b`) for how a new chapter
actually goes live. `index.tsv`'s `url` column is one relative directory name
per chapter (`chapter_NN/`, not per language variant —
`chapter_NN_notebook.py` is the file actually exported; the `_el`/`_en`/`_ru`
legacy variants are never referenced there), never a molab link.
