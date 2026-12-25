# Changelog

## 2026-12-25
- **Palaestra glosses: οὐκέτι and λέγω are corrected.** In the lessons of 23 and 26 June, οὐκέτι now reads “no longer” (Russian «уже не», Greek «πια δεν»), as in the lessons of 16 and 19 June; “not yet” is the sense of another word, οὔπω. The English gloss of λέγω is now “to say, to speak”, not only “to speak”. Affects the Palaestra lessons of 9, 16, 19, 23 and 26 June.
- **Palaestra input forms: the mark buttons are behind a «Diacritics buttons» switch.** With `eee-project` 1.32.0 the buttons are hidden until you press the switch, and your browser keeps the choice. The help sentence says so in English, Russian and Greek. Affects the Palaestra lessons of 9, 16, 19, 23 and 26 June and of 1, 3, 7 and 10 July.
- **Palaestra Greek lesson texts: two grammar terms and three handout labels are corrected.** In the lessons of 26 June and 3 July «το αντηγούμενο» is now «τον όρο στον οποίο αναφέρεται». In the lesson of 26 June «συντακτική διοίκηση» is now «συντακτική εξάρτηση». In the lessons of 16 and 19 June the alphabet handout label says «λίγα στοιχεία αλφαβήτου», and the finished copy ends in «τελικό», not «τέλος». In the lesson of 16 June the homework handout label says «εργασία για το σπίτι».
- **Palaestra Greek glosses: two more words are corrected.** The Greek word for κλῆρος is now «κλήρος γης» (a plot of land), not «κτήμα». The one for ἐλαύνω is now «διώχνω» (to drive away), not «σπρώχνω». Affects the Palaestra lessons of 16, 19, 23 and 26 June and 1 July 2026.

## 2026-12-22
- **Palaestra lessons in English and Greek, as well as Russian.** Each of the ten lessons has a language picker under the top bar, with Russian, English and Greek. A lesson opens in English unless you chose another language before, and the choice stays when you reload a lesson or open another lesson. A change of language starts the quizzes and drills of the lesson again. The browser tab shows the title in the chosen language. The published pages change at their next export. Affects the Palaestra lessons of 9 June to 10 July 2026.
- **Course titles in every language: the course name is the title, and the comment is written under the title.** Palaestra is titled "Ancient Greek, Beginner Level", with the comment "Palaestra · Summer 2026". Modern Greek language lessons are titled "Modern Greek language lessons", with the comment "Β1 — Interactive Notebooks". In Russian, the subjects are titled "Древнегреческий" and "Новогреческий", and the Modern Greek comment reads "Интерактивные конспекты курса современного греческого языка". In English and Greek, the Modern Greek comment reads "Interactive notebooks of the Modern Greek language course" and "Διαδραστικά τετράδια του μαθήματος σύγχρονης ελληνικής γλώσσας". The top level reads "EEE Demo". Each lesson's loading screen reads "EEE Demo" from its next export. Affects the Palaestra lessons of 9 June to 10 July 2026 and the Ελληνικά Β1 chapters.
- **Odyssey word tables: six cells change.** Five forms that the Odyssey does not use are removed, and four forms are added. The imperfect of 'to lie' gets the form that the Odyssey uses, and the plural of 'city' in the noun table is the form of the Odyssey text, not the regular one. Affects the Odyssey lessons of 1 June to 27 July 2026.
- **Ελληνικά Β1 word list, chapter 9: a fuller Russian meaning for one word.** `η γειτονιά` now reads «соседство, близость; квартал» in the word list. It had only «район». Affects the Ελληνικά Β1 chapter 9.
- **Palaestra Greek and English glosses: seven Greek words and terms are corrected.** The Greek word for the goad is now «βουκέντρα» (ox-goad), the contract verbs are called «συνηρημένο ρήμα σε -έω», and the prefix is called «πρόθημα». Several Greek rows also get back a sense that the Russian row has. Affects the Palaestra lessons of 9 June to 10 July 2026.

## 2026-12-11
- **Odyssey word tables: the regular form now appears beside the cut-off form.** In 16 cells of the verb and noun tables, the table showed only a cut-off or second-accent form. Each of these cells now shows the regular form first. A cut-off form stays last only where Homer has it for that cell. A cut-off form that does not fit is removed, and one form that Homer does not use is removed too. The 2nd singular aorist imperative of 'to fulfil' is added. Four verb cells also show the other generated forms of the same cell. Affects the Odyssey lessons of 1 June to 27 July 2026.
- **Slide pictures of the Kapodistrias and Zorba lessons load from Codeberg.** The lesson no longer downloads each slide before it can show the page, so a slow Codeberg no longer holds up the lesson. Affects Kapodistrias 26_05_01, 26_05_08, 26_05_15 and 26_05_22, and Zorba 26_06_26, 26_07_10 and 26_07_17.

## 2026-12-08
- **A lesson page that cannot start loads itself once more.** GitHub Pages sometimes answers HTTP 503 for one script file of a page, and the page then stays empty (4 of 104 page loads in a check on 2026-12-01). The loading screen now notices this and reloads the page, once. `make check-loader-retry` checks it in a browser, and `make check-loader` now reports a page exported before this change.
- **Ελληνικά Β: five words got a missing meaning in the word lists.** `μένω` «проживать / находиться / оставаться» (chapters 6, 8, 11), `ο καιρός` «время / погода» (8), `το γράμμα` «буква / письмо» (7), `η άδεια` «разрешение / отпуск» (11) and `κοντός` «низкий / короткий» (4); the English lists changed where English needs it. The published pages change at their next export.
- **A long link in a heading or a paragraph now wraps on a phone.** In the Palaestra lesson of 19 June, a file name in a heading link made the page 181 px wider than a 390 px screen. The published pages change at their next export.

## 2026-12-07
- **Odyssey word exercise: four Cypriot questions are gone** (`κίοι` in IX.39–42; `σῖτον` and `ἔδοντες` in IX.87–90; `κάμοιεν` in IX.125–129). A bracketed line borrowed from a neighbouring stanza now offers a tempting match for each of them, so a fair «yes» was marked wrong.
- **A wrong answer in a drill is written once, under its field** (Ελληνικά Β chapters 1-4, 6-9, 11 and 12, Kavafis «Ithaki» 1-4 and the Palaestra lessons of 23 June to 10 July). It stood under the field and again below the buttons; after «Check» it stood only below the buttons. This comes with `eee-project` 1.30.1 (the Ελληνικά Β and Kavafis lessons now ask for it), which also removes the double colon of the verb lines («[εγώ:]:»).
- **The tense menu fits a phone.** In the Modern Greek lessons (Ελληνικά Β chapters 1-4, 6-9, 11 and 12, Kapodistrias, Kavafis «Ithaki» 1-4 and Zorba) the menu row was 92 to 99 px wider than a 390 px screen in Russian, and the page scrolled sideways (in English the row was 10 px too wide in WebKit browsers). The label now stands above the menu, and the menu can be as narrow as the screen; on a wide page the menu keeps its width.
- **The video frame of Kapodistrias `26_05_01` and `26_05_22` fits a phone.** It was 560 px wide on every screen. It now takes the width of the page, up to 560 px, and keeps its 16:9 shape; on a wide page nothing changes.
- **Kavafis «Ithaki» 1-4: on a phone the translation of the poem stands under the Greek lines.** It stood in a column 8 to 81 px wide, and its words ran past the edge of the screen. These four lessons now ask for `eee-project` 1.30.1 or newer; on a wide page nothing changes.

## 2026-12-01
- **A lesson keeps your choices when you switch the language.** In the Modern Greek lessons (Ελληνικά Β chapters 1-4, 6-9, 11, 12 and Kavafis «Ithaki» 1-4) the ticked words, the quiz and drill modes, the indefinite-article switch and the tense stay. In the 8 Odyssey lessons the stanza, the two text switches, the direction of the stanza-match exercise, the clicked word and the picked period stay. Progress in drills and quizzes is not kept, and the translator menus start again, because each language has its own translators. In the 4 Kapodistrias and 3 Zorba lessons the ticked words, the adjective mode and the tense stay too; there a drill round goes on with the words that are left (the word on show can be another one), and the typed answer and its notes are cleared. These Modern Greek lessons take the code for this from `KeptChoices` of `eee-project`, so they need `eee-project` 1.30.0 or newer.
- **A new tense starts a new round in the Modern Greek verb drills.** In Ελληνικά Β and Kavafis «Ithaki» the round went on before, and "Check" graded the typed text by the new tense. In Kapodistrias and Zorba the round went on with the words that were left; now the words that a right answer or "Skip" took out come back, unless you changed the ticks by hand after that.
- **The aorist drill of `είμαι`, `έχω` and `ξέρω` can be passed** (Ελληνικά Β chapter 8, and `ξέρω` in chapter 7). The check accepted no answer for these verbs; with `eee-project` 1.30.0 it asks for their past forms (ήμουν, είχα, ήξερα).
- **The check messages of the Modern Greek paradigm drills are in the interface language.** In English and Greek they were Russian; in Kapodistrias and Zorba the names of the answer fields were Russian too.
- **Zorba `26_07_10`: `κοροϊδεύω` is written with the diaeresis.** The lesson wrote `κοροιδεύω`, and the verb drill accepted no answer for this verb.
- **`make export-notebooks` and `tools/sync-pages-export.py` refuse the notebook of a start page.** Both tools clear the folder of the notebook in the pages checkout, and a start-page folder holds every lesson below it. Build the start pages with `make gen-hub`. `make check-export-guard` checks the rule.
- **The Odyssey lessons need `eee-project` 1.29.0.** They draw the language picker with `language_picker`, and `make check-lesson-order` accepts that call. The grey image caption of `2026_07_06` and `2026_07_13` is readable on a light page.
- **The language picker of the Modern Greek lessons and of the start pages is a row under the top bar.** It floated at the top right, over the text. This covers Ελληνικά Β (chapters 1-4, 6-9, 11 and 12), Kapodistrias, Kavafis «Ithaki», Zorba and the ten start pages; the start pages need `eee-project` 1.28.0 or newer. The published pages change at their next export (the start pages with `make gen-hub`). `make check-lesson-order` now reads these lessons too.
- **The Russian files of the Kavafis «Ithaki» lessons end in `_ru`**, as the English ones end in `_en` (`translations_ru.md`, `nouns_ru.tsv`, `poem_vocab_ru.tsv` and the others): a link to an old file name stops working. `make check-kavafis-english` fails on a file without a language label and on a missing one; before, it skipped a lesson list with no Russian file. `greek-knowledge-eee` 0.11.4 reads the new names.
- **Chapter 1 of Ελληνικά Β: the answers to a phone call have different translations.** «Παρακαλώ.» and «Εμπρός;» were both “Hello? (answering)”, so a student could not know which one the phrase test wanted; each translation now names its word. «Παρακαλώ;» left the test list and stays in the grammar table.
- **Chapter 8 of Ελληνικά Β: `κοιτάζω` and `κοιτάω` have their own translations.** Both were “to look at”; each translation now names its form.
- **`2026_06_22`: the gloss of ἦμος is “when”** in the Russian, Greek and English vocabulary (it was “then”).
- **Fixes in the Odyssey lexicons.** The dative ῥηγμῖνι is feminine (it was listed as masculine); πόσις “husband” has no feminine accusative; the table of ἀγαθός shows ἀγαθούς and ἀγαθοί beside ἀρείους (a stored cell had hidden them); ἀχεύω no longer lists ἀκαχήμενοι as a present participle (it is a perfect participle); ἐνίσπω belongs to ἐνέπω, in the lexicon and in the vocabulary of `2026_06_15`.
- **Corrections and additions in the notes of six Odyssey lessons, in Russian, English and Greek.** `2026_06_15`: the name of Odysseus is explained from the words of Autolycus (Eustathius reads them as “hated by many”), and the words that the translation adds, “(and many with me)”, stand outside the quotation marks; the scholia and Eustathius quote the tale of the rain from Silenus of Chios; εἰνοσίφυλλος shares a first element with ἐνοσίχθων; the note on οὐρανὸν says that not every final ν is an ending (the movable ν); the vocabulary calls ἐνίσπω an aorist subjunctive in all three languages (the Russian row said present, the English and Greek rows named no tense). `2026_06_29`: the article (only a definite one; in Homer usually a demonstrative) and the middle voice (some verbs have no active forms). `2026_07_06`: Herodotus names two plants “lotus”; the leaf in Polybius; Pliny; the senses of Modern Greek λωτός; the tree is τζιτζιφιά (Greek text). `2026_07_13`: Ovid is no longer called the first to name the golden age; Virgil's «aurea saecula» is added. `2026_07_20`: ἐκεῖνος is usually far from both the speaker and the listener, and ἐκεῖνος and αὐτός have a neuter without -ν; the infinitive table adds the Homeric endings -μεν and -μεναι, the aorists δοῦναι and στῆναι and the example εἶναι to -ναι, a row for the aorist μεῖναι (stems in λ, μ, ν, ρ) and a present example of -ειν (ἀμβαίνειν). `2026_07_27`: the uncontracted second-person endings of the middle-passive, and the contracted ending in the table is ῃ (it said η); the accusative with the infinitive (English can keep the infinitive; the Russian note names «чтобы» only).
- **`2026_06_22`, `2026_06_29` and `2026_07_06`: the word-in-translation exercise asks less about ὁμοῦ and ἅμα.** Where a translation only joins the two things (with “and”, a comma or a list, or by adding one to the other), a reader can answer either way, so the exercise no longer asks: ὁμοῦ in IX.67–71 (Zhukovsky, Veresaev, Polylas, Spanoudis), ἅμα in IX.47–50 (Zhukovsky, Polylas) and in IX.87–90 (Veresaev, Pope). Veresaev's «и … и» (“both … and”) now counts as “yes” for ἅμα in IX.47–50. The six answer rows of ὁμοῦ in IX.72–75, removed on 2026-11-23 although the word stands in IX.75, are back: Veresaev's is “yes” for the same reason, the other five stay empty.
- **Kavafis «Ithaki»: the word-in-translation exercise takes its items evenly from the three Russian translators.** Before, about one session in five in lessons 2–4 took six or more of its ten items from one translator; now none takes more than four. `make check-presence-balance` checks every lesson (before, the Odyssey lessons only).

## 2026-11-24
- **Two marks of the translation-presence exercise are corrected in Murray's rows.** `2026_06_01`: ἔνθα (I.11–15) is no longer marked as reflected, because Murray's stanza has no "there" or "then". `2026_06_15`: αὐτόθι (IX.29–33) is marked as reflected, because "in her hollow caves" carries the place.

## 2026-11-23
- **The verb of Od. IX.58 is the imperfect, not the aorist.** `2026_06_22`: μετενίσσετο is the imperfect 3rd person singular of μετανίσσομαι (double σ). The vocabulary, the lexicon and the lemma of the lesson say so now.
- **Five Greek lines of two Odyssey lessons follow the printed Loeb and Allen's OCT.** `2026_06_22`: IX.40 ends with a raised dot («αὐτούς·»), IX.51 has no comma after «ἔπειθ'» and reads «γίγνεται», IX.58 reads «μετενίσσετο» with two sigmas; `2026_07_06`: IX.93 reads «ἡμετέροις,» (no elision mark), IX.99 ends with a full stop («ἐρύσσας.»). The vocabulary and the translation-presence rows that carry the same forms follow. Six Murray rows in the translation-presence files of `2026_06_15`, `2026_06_22`, `2026_06_29`, `2026_07_06` and `2026_07_20` are marked as reflected: χθαμαλή, ἁλί, ὅθι, αἰεὶ, τότ' and χρόνον.

## 2026-11-19
- **Three accent errors in the Greek text of two Odyssey lessons are corrected.** `2026_06_01`: I.17 now reads οἶκόνδε (the circumflex was missing) and I.21 ἣν (an acute stood before the next word, where the grave belongs); `2026_06_15`: IX.19 now reads εἴμ' (the circumflex made it the verb "I shall go" instead of "I am"). Murray's Loeb text, which the lessons cite, and Allen's Oxford text both print these forms. The same words are corrected where the vocabulary lists of `2026_06_01` quote line I.17 (Russian, English and Greek) and on the ictus page of `2026_06_15`.

## 2026-11-18
- **Twelve errors in the notes of five Odyssey lessons are corrected, in the Russian, English and Greek text.** `2026_06_15`: the gloss of ὀδύσσομαι is "to be angry, to hate" (it also said "to cause suffering"), and the quoted line about the name of Odysseus says "for I have been angry with many (and many with me)" (it said "for I have caused suffering to many"). `2026_06_29`: the heading of the prepositions says "place and direction" (it said "motion"). `2026_07_06`: Polybius's account of the lotus survives in Athenaeus, *Deipnosophists* XIV 651d (it said "as retold by Strabo"); Polybius describes the plant, and botanists identify it with *Ziziphus lotus* (it said that Polybius identified it); its fruit is the size of a round olive (it said "like a round plum"); the Russian note on «хурма» says that the word came through the Turkic languages from Persian, with a link to Vasmer's dictionary; the Greek note puts the feminine article before τζιτζιφιά (it had «με το»). `2026_07_20`: οὖν confirms or resumes what was said and stands in Homer only in combinations such as γὰρ οὖν (it said "a shift of topic, weaker than ἀτάρ"); the Latin word is lēvis, "smooth" (it said levis, "smooth, light"); the row of κτίζω says that Modern Greek κτίριο does not come from κτίζω but from Medieval Greek κτήριον, spelt with ι by folk etymology; the bathyscaphe is from βαθύς + σκάφη, "boat", in the Russian and English rows (it said σκάφος; the Greek row about βαθυσκάφος stays). `2026_07_27`: the passage has tmesis three times, not twice: IX.157 διὰ δὲ τρίχα κοσμηθέντες (the verb διακοσμέω) is added. `notebook_ru.py`, `notebook_el.py` and `notebook_en.py` of the five lessons are made again from `notebook.py`.

## 2026-11-13
- **`make check-lesson-layout` fails when a lesson page scrolls sideways.** A line that is too wide for a phone makes `div#App`, the box that marimo puts around a lesson, scroll on its own, and the check did not see it. The check now fails when `div#App` holds more than the page is wide, or when an element that is not fixed ends past the right edge of the page (a fixed box, such as the table of contents, does not count). It measures the stanza on show and every translator, so it sees the translation source line too. The long `web.archive.org` links in some source lines are knowledge-base text and stay as they are: the `ok` line counts them and they do not fail the run.
- **`make check-lesson-layout` no longer fails a healthy lesson at the start of a page load.** It used to stop with `TypeError: Cannot read properties of undefined (reading 'getAttribute')` when it asked for the widget between the old and the new drawing; it now waits for the new drawing. marimo sometimes deletes the module of the stanza widget before the page has fetched it ([marimo issue 10494](https://github.com/marimo-team/marimo/issues/10494); the server prints `Virtual file not found`) and the page can then stay without text. The check now loads such a page again, up to 4 times, and the `ok` line says how often; a run that still fails after that says so. Any other error of the lesson at the start still fails the run. The check reads only what the server prints after it opens the page.
- **`make propagate-pages` reads Codeberg over its public URL, and a `--push` run says `nothing to push` when it has nothing to push.** The step that fetched Codeberg's `pages` branch used the SSH key; it needs no key now, so a run needs one key use less: a dry run 5 at most (it was 6), `github --push` 2 (3), `gitlab --push` 5 after a dry run or 8 without one (6 or 9). When no destination has a new commit, a `--push` run ends with `nothing to push: no destination has a new commit`. `tools/propagate-pages.sh` no longer reads `GIT_CMD_CODEBERG`; `tools/push.sh` still does.
- **`make propagate-pages` stops when the local `pages` of the Codeberg folder is not the `pages` that Codeberg serves.** The script copies the local branch to GitHub and GitLab, and it did not compare that branch with Codeberg's: a branch that was behind (a newer commit pushed from another checkout) or ahead (a commit not pushed yet) was copied with no warning. After the fetch, the script now compares the two and, when they differ, stops with `error:` and both short hashes, before it resets, copies or commits anything. A dry run stops too. The error line says what to do for the state it found: push the local branch when it is ahead; run `git merge --ff-only origin/pages` in the folder when it is behind; run `git rebase origin/pages` in the folder and then push when the two have diverged (new commits on both sides). Then run the command again.
- **`make propagate-pages` does not push a GitLab course project again when GitLab already serves its tip.** The script decides whether a course project needs a push by comparing the project's `pages` with its `origin/pages`. A push to a URL, or a push from another checkout, leaves `origin/pages` behind. A run with nothing new then queued a push for each such project (one key use each) and did not end with `nothing to push`. The step that reads GitLab's `pages` tip now also sets `origin/pages` to that tip.
- **The note of `make check-lesson-layout` about an `eee-project` install whose metadata is older than its module says that only an older marimo pins the metadata version in an export.** It said that every export from that Python does; marimo 0.25.1 keeps the floors of the lesson header as written (`AGENTS.md` has the measurement).

## 2026-11-11
- **The other seven Odyssey lessons have one notebook per UI language too.** `2026_06_01`, `2026_06_15`, `2026_06_22`, `2026_06_29`, `2026_07_06`, `2026_07_13` and `2026_07_20` hold `notebook_ru.py`, `notebook_el.py`, `notebook_en.py` and a `README.md` next to `notebook.py`, made the same way as for `2026_07_27`. `python -m eee_project.join_lesson ancient_greek/odyssey/<lesson>/notebook.py --write` puts the edited texts back. The lesson pages are not changed.

## 2026-11-10
- **A lesson page shows the EEE loading screen while the lesson starts.** Before, a page showed nothing, or only the English spinner of marimo, until the first text came. Now the EEE logo and the lesson title show at once, and the screen goes away when the lesson shows its first text (after 150 s at the latest). `make export-notebooks` puts the screen into each page (`tools/_loader.py`). `make add-loader` puts it into the pages exported before, and `make check-loader` checks that every lesson page has it. The published pages change when they get the screen and are synced.
- **The ten hub pages have the look of the eee-project landing page.** The title is 30 px and the second line is a grey sentence (it was a small line of capital letters), the card titles are larger, and a linked card ends with "OPEN →" in the page language (`ОТКРЫТЬ →`, `ΑΝΟΙΓΜΑ →`; it was "◀"). `tools/gen_hub.py` reads the words on the cards and the footer label from the label files of eee-project (`ui-<lang>.tsv`), so `make gen-hub` needs eee-project 1.27.0 or newer in `EEE_PYTHON`, and it stops, before it writes a file, when the hub CSS in `tools/gen_hub.py` differs from the CSS of that eee-project (the differences kept on purpose are listed in `CSS_COPIES`). The classes of the header are `.eee-index-header` and `.eee-subtitle` (they were `.eee-hero` and `.eee-series`), the names that `eee_index_header` of eee-project 1.27.0 uses. The published hubs change when they are generated again (`make gen-hub`) and synced.
- **The ten hub notebooks need eee-project 1.27.0 or newer.** Nine of them call `eee_index_header` instead of `eee_hero`. The Palaestra hub notebook had its own copy of the old header style and now calls `eee_index_header(..., lang_fallback="ru")`, so a local or molab run of a hub looks like the published hub page.

## 2026-11-09
- **Every lesson page shows the links to the lecture presentations at the end.** The eight Odyssey lessons show the text and translation widget first, then the explanations, then the exercises, then the materials line (the PDF links), then the footer; the ten Palaestra lessons show the materials line after the exercises, not under the title; in the Kapodistrias lessons `26_05_01`, `26_05_08` and `26_05_15` the intro sentence names the presentation as plain text and a closing line "Lesson materials" (in the interface language) holds the Google Slides link. `notebook_ru.py`, `notebook_el.py` and `notebook_en.py` of `2026_07_27` are made again from `notebook.py`. `make check-lesson-order` (`tools/check-lesson-order.py`) fails a lesson that breaks the order, and it tests its own rules on made-up lessons at every run. The published pages are snapshots: export the lessons again to show the new order.
- **The language picker of the Odyssey lessons is a row under the top bar and no longer covers text.** It floated at the top right and covered the end of Greek lines on a phone (a local run of `2026_06_22` also found it over text in 2 of 7 scroll steps at 700 and at 830 px and in 1 of 6 at 1280 px). Now its cell stands directly under the top bar and its block is in the page flow, right aligned, at every width, so it scrolls with the page.
- **Six errors in the notes of four Odyssey lessons are corrected.** `2026_06_22`: the phrase that runs over two verses is labelled IX.45–46 (it was IX.45), and the superlative row of the comparison table shows its plural (it was a dash). `2026_06_29`: the Greek gloss of the participle has the person of the translation above it. `2026_07_20`: the note on the poplars quotes only Od. X.510 (its first quoted line, labelled X.509, was a paraphrase and not Homer's text, so it and its translation are removed), and the two table rows labelled IX.131 are labelled IX.134. `2026_07_27`: the Greek gloss of the infinitive phrase of IX.178 gives the work to the companions (third person plural), not to Odysseus.
- **Fixes in the three Odyssey lexicon files (`odyssey_morpheus_*_lexicon.yaml`).** One aorist subjunctive form is tagged middle (it was tagged passive; Morpheus has no passive reading). The cell of a perfect participle holds the participle only (it also held a form of the verb "to be"). Twelve stored forms carry the acute accent that the file header promises (they had a grave accent). The comment about the compounds with the preverb pro- says that Morpheus's lemma for two forms is a different word (the course lemmas stay).
- **The hub pages have a white page background.** They set no background of their own, so a viewer that paints the empty area black (the Telegram mini-app frame on a phone) showed the dark-blue headline on black. `tools/gen_hub.py` sets `html { background: #fff; color-scheme: light; }` in all ten hub pages. The lesson pages already paint their own white page. The published hubs change when they are generated again (`make gen-hub`) and synced.
- **The credit for the Greek text of three Odyssey lessons says "Greek text" and links to the Greek page.** `2026_06_22`, `2026_06_29` and `2026_07_06` print the Murray (Loeb, 1919) citation under the poem heading. Murray is also one of the English translators of the lessons, so the line read like the credit for his translation, and its link opened the English page of the volume on Perseus. It now starts with "Greek text:" and the link opens the Greek page (`1999.01.0135`). The first line of `greek.md` in `2026_06_01`, `2026_06_15`, `2026_06_22`, `2026_06_29` and `2026_07_06` has the same link. The published pages are snapshots: export the five lessons again to show the change.

## 2026-11-04
- **The eight Odyssey lessons fit a phone.** On a screen 390 px wide the Greek lines were one nowrap row each, so the text was wider than the screen and the translation column was out of sight, and the table of a form sat far below the poem after every tap. `2026_06_01` to `2026_07_27` now use `eee-project` 1.26.0 (`>=1.26.0` in the header): `interactive_text(..., wrap=True, translation=, notes=)` wraps each Greek line with a hanging indent and draws the translation in the same widget as one card for the whole stanza (beside the Greek from 600 px of container width, under it below), and `render_gloss_sheet` shows the word's panel and table as one sheet, fixed to the bottom of the screen below 750 px once a word is chosen, with a close button. The translation dropdown has a blank entry that hides the translation. In `2026_07_27` the change was made in `notebook.py`; `notebook_ru.py`, `notebook_el.py` and `notebook_en.py` were made again with `split_lesson` (they join back to `notebook.py` with no change).
- **The Greek translation picker of the eight Odyssey lessons offers Σπανούδης (2020, κυπριακή διάλεκτος), a rendering in the Cypriot dialect.** The text is in `greek-knowledge-eee` 0.10.0 (`texts/odyssey/translations_el.md`): fragments of Άκης Σπανούδης's *Ομήρου Οδύσσεια* (Β' έκδοση, Λάρνακα: ΧΑΒΙΑΡΆΣ & ΦΙΛΊΠΠΟΥ ΔΕΠΕ, 2020), reproduced by the translator's permission to the maintainer and assigned by sense to the 39 stanzas of the lessons, so no file is added to a lesson folder. A verse that renders Greek lines of two stanzas is shown in both. Each `notebook.py` gets `"Σπανούδης"` in `TRANS_BY_LANG["el"]` and the label `Σπανούδης (2020, κυπριακή διάλεκτος)` in `_ALL_OPTIONS`; the default stays Πολυλάς. The lessons fetch `translations_el.md` from the `main` of the knowledge base, where 0.10.0 is since 2026-11-04 (a lesson skips a translator that is missing from the file, in the picker and in the exercises, so nothing fails). `translation_presence.tsv` of each lesson holds the judgments of the Σπανούδης rows (401 "yes", 185 "no"; the 95 rows that are not clear stay blank and are not asked), so the exercise offers Σπανούδης too. The published pages are snapshots: export the eight lessons again to show the option there.
- **The text widget of the Odyssey lessons shows the margin notes of Σπανούδης: each Cypriot word with a note is a link, and a tap shows its meaning in standard Greek.** The edition translates its Cypriot words in the right margin, so these notes are part of the translation and the lessons show them with the verse, with no star drawn: a tap on the word shows its note in the word panel. The exercises do not show the notes: they quote the translation without the stars. A translator without notes is drawn exactly as before. In `greek-knowledge-eee` a starred word carries its asterisk in the verse (`πολλοπάητον*`) and the note is the `<!-- gloss: word — meaning -->` line right after it. The cell that builds `STANZAS` reads those lines before it strips the comments (`STANZAS[...]["margin_glosses"]`: shown line → `[(word, meaning)]`, looked up like the shown text: by exact key in `2026_06_01` and `2026_06_15`, with `find_stanza_translation` in the others). 22 notes in all: `2026_06_01` 5, `2026_06_22` 4, `2026_07_06` 4, `2026_07_13` 3, `2026_07_20` 3, `2026_07_27` 3.
- **The two translation exercises have a choice of translators.** Above the stanza match and above "the word in the translation" a multi-select lists the translators of the interface language (the crib by its label), every one selected at the start (`gu.translator_multiselect`, `eee-project` 1.26.0). The stanza match needs at least 2 translators and shows "Select at least 2 translations to see the choices." (in the interface language) in place of the exercise when fewer are selected; the exercise "the word in the translation" needs at least 1. A new choice starts a new session. The selector of the second exercise lists only the translators that have a judged word. `make check-translator-choice` (`tools/check-translator-choice.py`) checks in every Odyssey lesson that both exercises read the choice.
- **The exercise "Άσκηση: η λέξη στη μετάφραση" takes its items evenly from the translators that have judged rows.** Its session of 10 items had 5 "yes" and 5 "no" items but not an even share of each translator: a translator whose rendering omits many words supplied most of the "no" half, so one translator could supply 7 of the 10 items. The eight lessons now pass `by_translator=True` to `balance_presence_items` (`eee-project` 1.26.0): each pick goes to the translator with the fewest items so far, and the totals differ by at most one when each translator has enough judged rows. `make check-presence-balance` (`tools/check-presence-balance.py`, read-only, no network) fails when an Odyssey lesson calls `balance_presence_items` without the flag.
- **`make check-lesson-layout` checks that layout in a real browser** (`tools/check-lesson-layout.py`): it runs each lesson that calls `render_gloss_sheet` with `marimo run`, opens it in Chromium at 390 and 830 px in the Greek, Russian and English interface, and checks that the text block fits, that the card stands under the Greek below 600 px of box width and beside it from 600, that a tap opens the sheet (fixed below 750 px, in the page from 750) and a closed sheet opens again, that every translator of the dropdown draws a card that fits (on the narrow page in every stanza of the lesson), that a word with a margin note shows it, that the blank entry removes the card, and that neither the page nor a cell of the lesson raises an error (an exception the server prints, such as a `NameError`, fails the run with its line). It needs Playwright and a Chromium next to `marimo` and `eee-project` 1.26 in `EEE_PYTHON`; the lesson folder gets its files back afterwards (a lesson run writes `translation_presence.tsv`).

## 2026-10-28
- **The Russian vocabulary and note files of the Odyssey lessons carry a `_ru` label.** Every language file of an Odyssey lesson is now named `<name>_<language>`: `vocab_<ref>_ru.tsv`, `vocab_<ref>_el.tsv` and `vocab_<ref>_en.tsv` in each lesson folder, and `eee_note_ru.md`, `eee_note_el.md` and `eee_note_en.md` in the course folder (the Russian files had no label). The notebooks pick both files by the language code alone.
- **Odyssey lesson `2026_07_27` has one notebook per UI language.** `notebook_ru.py`, `notebook_el.py` and `notebook_en.py` hold the cells of `notebook.py` with the language selector fixed to one language and the text of the other two languages empty, and the `README.md` of the folder lists the files of each language. A translator edits the text in the notebook of its language; `python -m eee_project.join_lesson ancient_greek/odyssey/2026_07_27/notebook.py --write` (eee-project 1.25.0) puts the edited texts into `notebook.py`. The lesson page is not changed: only `notebook.py` is exported.

## 2026-10-27
- **The "Useful Phrases: Quiz" of the ten `ellinika_b` chapters has an Errors button.** On the done screen of the multiple-choice quiz and of the typing quiz, **Errors** starts a new round over just the phrases that were answered wrong. The chapters now need `eee-project` 1.24.0, which also fixes two faults of this quiz: in the typing quiz, a wrong or an empty answer sent with Enter froze the page, and a new selection of phrases kept the score and the answers of the earlier round (the first question read "5 / 4 — correct: 1").

## 2026-10-26
- **The "word in the translation" answers of the first two Odyssey lessons match the repaired translations.** The translation texts in `greek-knowledge-eee` (0.9.3) now hold each translator's own words in these stanzas: Pope and Πολυλάς in `2026_06_01`, Murray, Вересаев and Жуковский in `2026_06_15`. The 323 answers in `translation_presence.tsv` that depend on those stanzas were judged again against the repaired texts. 274 answers stay and 49 change: 12 from `no` to `yes`, 24 from `yes` to `no`, and 13 to blank, where a real doubt remains. A blank answer leaves the word out of the quiz. The Greek mode of `2026_06_01` now asks 10 questions, not 2: its answer key had one `no` answer and now has 10.

## 2026-10-25
- **The red ictus marks of the three first Odyssey lessons match their slides too.** In `2026_06_01`, `2026_06_15` and `2026_06_22` six lines of `ictus.html` marked other letters than the presentation does (the files had 5 marks on lines that have 6 on the slide). Every line of all eight Odyssey lessons now marks the letters that its slide marks.

## 2026-10-24
- **The Odyssey `AGENTS.md` describes the lecture folders and the translation-presence rows as they are.** Only some lecture folders hold the lecturer's notes (`notes.md` or `notes.txt`), and most hold none; the vocabulary file can be a `.docx`, `.pdf`, `.md` or `.tsv`. One run of a lesson notebook appends the `translation_presence.tsv` rows of the translators of the selected UI language only, so the notebook has to run once in each UI language.
- **The course `AGENTS.md` files name the skills repository `greek-eee-skills`.** The repository that holds the `eee` skill was renamed from `modern-greek-eee-skills`, and the skill is called `/greek-eee-skills:eee`.
- **The red ictus marks of five Odyssey lessons now match their slides.** In `2026_06_29`, `2026_07_06`, `2026_07_13`, `2026_07_20` and `2026_07_27` many lines of `ictus.html` marked other letters than the presentation does, and some lines had 4, 5, 7 or 8 marks where the slide has 6. Every line of the five lessons now marks the letters that the slide marks. One line of `2026_07_27` lacked a word (`ἐν`) that `greek.md` has, and the `ictus.html` line has it now.

## 2026-10-23
- **The Odyssey `AGENTS.md` names the Greek text edition as the lessons have it.** The cell table listed `_MURRAY` (Murray 1919) as the edition citation, and the `greek.md` section called the Greek text Murray 1919. Only `2026_06_22`, `2026_06_29` and `2026_07_06` have `_MURRAY`. The notebooks from `2026_07_13` on have `_EDITION`, and those lessons follow other editions (von der Mühll, 1962; West, Teubner, 2017). The table row and the `greek.md` example now follow the newest lesson, and the file says to copy the edition from the source line that the presentation prints and to ask the user when it prints none.

## 2026-10-21
- **The course `AGENTS.md` files describe the lessons as they are now.** Every course `index.tsv` has the same 13 trilingual columns (the Odyssey and Palaestra files listed one language). All 8 Odyssey lessons keep the chosen language across pages (the root file named 2). The Odyssey translations are not kept in the lesson folders: the notebooks fetch `translations_{ru,en,el}.md` from `greek-knowledge-eee`, and a note in the Odyssey file says so. The Kapodistrias and Zorba section says that a new lesson is built from `ellinika_b/chapter_09` with the `eee` skill, not copied from an old lesson. The Ελληνικά chapter file points to the current skill and to its section for the `Φωνή-γραφή` segment.
- **The Odyssey `AGENTS.md` describes the translation files as they are now.** The translations are in `greek-knowledge-eee` (`texts/odyssey`), not in the lesson folders. The file says how the notebooks fetch them, which sections each file has (the translators, `interlinear_{lang}`, the citation-only ones), what the format rules are, and that the stanzas of a new passage must be added to the knowledge base first. The lesson count (8) and the shared note are corrected.
- **The Odyssey `AGENTS.md` states the translation rules as the notebooks apply them.** A literary translation can have any number of lines: the notebooks show each line on its own line and do not pair it with a Greek line. The `interlinear_{lang}` sections keep one gloss line for each Greek line, and from `2026_06_22` on only they need the exact stanza ref. Pope (from IX.39) and Chapman mark their stanza refs `(equivalent passage)`; Chapman has 8 stanzas and the lessons do not offer it. A description comment may follow a plain source comment. The file no longer says that every section was copied from the old `translations` branch (the branch is gone, and some sections come from Wikisource, Project Gutenberg and the Internet Archive), and it points to `texts/index.md` of `greek-knowledge-eee` for how a work is authored. The cell table names the cell that builds the translation description as it is. The lesson layout lists the three vocabulary files that every lesson has and says that not every lesson has a `vocab_content_problems.md`.

## 2026-10-15
- **Ancient Greek lesson pages start with their paradigms already built.** `make export-notebooks` runs an ancient Greek lesson once on this
  machine, with `uv`, in an environment resolved from the lesson's own script header. It puts the paradigms that the lesson built into the page as an extra
  first cell, and the page builds none of them while it starts, so the page loads faster: an Odyssey lesson page is ready about 2 times sooner than
  before (1.9 to 2.0 times; median page ready time 27 to 31 s instead of about 54 to 62 s on Codeberg, GitHub and GitLab Pages). The faster libraries give
  about 1.5 times of it and the pack about 1.3 times more. The first cell output comes about 4 s later, because the pack cell runs first. An Odyssey lesson
  builds 400 to 500 paradigms (a 60 to 160 KB pack). The page pins
  the four library versions that made the pack (`ARGS=--no-pin` leaves them free; a later release then switches the pack off and the page builds
  the paradigms itself); `ARGS=--no-pack` builds no pack. A lesson that needs fewer than 20 paradigms (the Palaestra lessons) gets none, and a
  failed pack never fails the export. The export needs `uv` and a network connection for an ancient Greek lesson; the README names it in the table of tools.
- **The README lists what each maintainer command needs.** A new part of "Maintainer tooling", "What each command needs before you run it",
  names the tools and logins, the `.env` file with its three `GIT_CMD_*` lines, the folders with their default paths and the two sets of
  variable names (make targets and `propagate-pages.sh` call some of the same folders by different names), and a table of what each
  command changes, how many key uses (fetches, pushes, signed commits) it needs, how long it took and how to check it. It also warns about the length of the
  output and about a mirror that `sync-main` skips with exit status 0, and it says how to undo a pages push. The quick-start examples no
  longer use `--verbose`.
- **`make sync-main ARGS=gitlab` switches GitLab's force-push permission for `main` off again when the push fails.** The script allows the
  force-push for the push and switches it off afterwards. A failed push (for example a missed confirmation of the key) used to end the script
  before the second step, so the permission stayed on. The script now restores it first and then exits with the status of the push.
- **The `ship-eee-change` skill file is no longer in the repository.** It described one maintainer's own shipping routine and now lives in that
  maintainer's personal skills folder. The README ("Quick start" and "What each command needs before you run it") holds the steps that matter to
  everyone, and `AGENTS.md` points there.
- **`make sync-main` exits with the status of a failed GitLab push when the repository has no conversion script.** For such a repository the script
  pushes all branches and tags in one plain push. It switched GitLab's force-push permission off again afterwards, but it swallowed the failure of
  the push: a failed push ended with exit status 0 and nothing pushed. The script now restores the permission and then exits with the status of the push.
- **`make propagate-pages` reads the folder variables of the make targets.** The make targets call three folders `PAGES_DIR`,
  `GITLAB_UNIFIED_PAGES_DIR` and `SPLIT_PROJECTS_DIR`; `tools/propagate-pages.sh` called them `CODEBERG_PAGES_DIR`, `GITLAB_PAGES_DIR` and
  `GITLAB_SPLIT_DIR`, so a make-style variable given to `make propagate-pages` was silently ignored. The script now reads both sets (its own name
  wins when both are set), from the environment or from `.env`. The README table names one variable per folder.

## 2026-10-14
- **Exported lesson pages carry their text data files.** `make export-notebooks` now puts the lesson's TSV, Markdown, YAML, JSON and HTML
  files into the page: the tracked files of the lesson's folder, and the ones it names in the folder above. A page used to download each
  of them from Codeberg while it started, one blocking request after the other. For these files it now makes no request, and they no
  longer change or vanish under a deployed page when `main` moves on. The page starts 1 to 3 seconds sooner (4 to 7 percent; median of three
  alternating runs each: Kavafis Ithaki 1 28.7 s to 27.5 s, Palaestra 2026_07_03 27.4 s to 25.7 s, and 37.3 s to 34.6 s with 200 ms added to
  every request, Odyssey 2026_06_01 50.3 s to 48.4 s). Pyodide and the Python packages still take most of the start. The page is a snapshot:
  after you change such a file, export the lessons that read it again (`tools/check-embedded-data.py --who FILE` lists them). PDFs, images,
  `index.tsv`, `ga.json` and files from other repositories (the Odyssey translations of `greek-knowledge-eee`) are still fetched while the
  page starts. `ARGS=--no-embed` turns the embedding off; the new `make check-embedded-data` checks what each export embeds.
- **`make sync-main` (`tools/push.sh`) stops with an error when it cannot tell whether GitHub or GitLab has a mirror.** A failed
  check (no connection, timeout, login problem, server error) used to be read as "no mirror": the script printed `No … mirror
  … — skipping`, pushed nothing and exited 0. It now asks each host's API (`gh api`, `glab api`): "not found" still skips the
  host, any other answer, or none, prints what went wrong, exits 1 before that host is pushed and names the host argument to run
  again (`make sync-main ARGS=github`). The GitLab check now uses `glab` (logged in, like the force-push switch that follows it)
  instead of an anonymous `git ls-remote`.
- **Athenaze chapter 2: the four nouns that `athenaze_cap2_nouns.yaml` had left out now have full paradigms.** They are σκιά, δεσπότης, σπέρμα
  and βοῦς: a bare noun stem gives them wrong accents or vowel lengths, so each now has a stem plus only the forms the rules
  cannot give, or all eight forms, every one checked against Perseids Morpheus. Lessons 2026_07_03, 2026_07_07 and 2026_07_10
  load that file.

## 2026-10-13
- **The browser-tab title follows the language dropdown on every multilingual lesson and on every hub page.** A lesson's
  tab used to keep the title of its course's default language whatever the dropdown said (Russian for the Odyssey lessons,
  Greek for Kapodistrias, Kavafis and Zorba). A lesson now starts with its English title (`app_title`, which link previews
  and the page before its scripts run also show) and switches the tab to the chosen language's title once the page is up;
  a hub does the same through its language picker. The lessons now ask for eee-project 1.23.0, which provides it
  (`page_titles`), and the titles are the course name plus the lesson's label and title from its `index.tsv` row.
- **The courses served from their own GitLab projects are listed once, in `tools/_split_courses.py`.** The sync, hub and
  GitLab-scope tools, `make`, `propagate-pages` and `codeberg2gitlab.sh` read that table (the hub-card link fix still
  names the B1 project), and the GitLab CI file the scope fix and `propagate-pages` share is `tools/gitlab-ci-pages.yml`.

## 2026-10-12
- **New: `make propagate-pages` publishes Codeberg's `pages` branch to GitHub and GitLab in one run.** It copies every
  notebook export and hub into GitHub's Pages repository, GitLab's unified one and the three GitLab course projects,
  applies each host's link fixes, and force-pushes the repositories that need it (`ARGS=--push`; without it the commits
  are only prepared, and `github` or `gitlab` limits the run to one host). Before it signs anything it reads the `pages`
  tip of each GitLab course project over HTTPS and stops if the local checkout lacks it (those branches refuse a
  force-push). A GitHub or GitLab repository that already serves the prepared tree is not committed or pushed again, so
  repeating the run after a failed signature signs only what is missing. The Git command used for each host is read from
  `.env` or the environment. The maintainer section of the README now starts with a quick start from a notebook change
  to every host.
- **`make sync-pages-export` keeps each destination's `.gitignore` and `.gitlab-ci.yml` and no longer copies marimo's
  generated `CLAUDE.md` files.**
- **`make sync-main` runs the repository's own `tools/push.sh`**, a copy of the maintainer's `push` script that takes
  its Git command for each host from `.env` (or the environment) instead of a hardcoded wrapper call;
  `ARGS=github` (or `codeberg`, `gitlab`) limits it to one host.

## 2026-10-08
- **Odyssey lesson `2026_07_06` (Day 4, IX.82–104): the note on the Russian word «хурма» appears only in Russian mode.**
  The paragraph on the Persian origin of the word (*khormâlu*, "date-plum") was also shown under «Λωτός — a word-trap»
  in the English and Greek versions of the page; it is now removed there, and the Russian page is unchanged.

## 2026-10-07
- **Kavafis «Ithaki» lessons 1-4: in Greek mode the translations are English.** The translation dropdown lists the
  course-authored literal rendering and G. Valassopoulo's 1924 translation instead of the Russian ones, the vocabulary
  tables and drills show English glosses, and the "word in translation" exercise follows the English rules (compared with
  Valassopoulo's version, shown only in the lessons where her translation leaves a word out). The headings, text and
  comments stay Greek; Russian mode is unchanged.
- **GitLab mirror: the course cards on the Ancient Greek and B1 hubs are plain links to the courses.** The three B1 cards
  (Kapodistrias, Kavafis, Zorba) led to "page not found" because those courses live in their own GitLab projects, and the
  Odyssey and Palaestra cards only worked with JavaScript on; all five now open the courses directly. `make check-hub-links`
  crawls the hubs of every host and lists any dead link.

## 2026-10-06
- **Kavafis «Ithaki» lessons 1, 2 and 3 can be read in English.** The language
  switcher gains "English" (listed first, as in the other courses): the translation dropdown then lists a course-authored
  literal rendering and G. Valassopoulo's 1924 translation (public domain in the US), the
  vocabulary tables and drills show English glosses. The "word in translation" exercise
  compares the passage with Valassopoulo's version and appears only in the lessons where
  her translation leaves a word out (2 and 4); elsewhere it is hidden and the remaining
  tests are numbered 1-3.
  Russian and Greek modes are unchanged. Keeley/Sherrard's translation stays out (in
  copyright); English mode only points to where it can be read. New
  `tools/check-kavafis-english.py` (`make check-kavafis-english`) checks the English
  files against their Russian counterparts and the Greek stanza.
- **Kavafis «Ithaki» lessons 1-4: «A mixed poetic language» under the poem.** Short comments on the places
  where Cavafy mixes learned (katharevousa) and everyday (demotic) forms are listed, in Russian, Greek or
  English, under the poem and its translation; select one and its words are highlighted in the Greek text.
- **New: Kavafis «Ithaki» lesson 4 (στ. 24–36).** The poem's last three stanzas — keep Ithaka in
  mind, do not hurry the journey, the journey is what Ithaka gives, «Ithakas» in the plural — with
  the Greek text beside the подстрочник, Шмаков/Бродский, Ильинская and Левитов (Russian) or the
  literal rendering and Valassopoulo (English), comments on the poem's mixed poetic language (select
  one to highlight its words), links to seven readings aloud and to a piece of music, the word-in-translation exercise and the
  noun/verb/adjective drills, in Russian, Greek and English.
- **Kavafis «Ithaki»: lesson `3-4` is now `3`.** The page moved from `kavafis_ithaki/3-4/` to
  `kavafis_ithaki/3/`; update bookmarks.
- **Kavafis «Ithaki» lesson 3: Левитов's translation is back** (his page is open again) and is part
  of the word-in-translation exercise.
- **Kavafis «Ithaki»: corrected texts.** Lesson 3's Ильинская translation had lost a line and
  altered another — restored to the published text; seven lines of the word-for-word Russian
  (подстрочник) in lessons 1-3 were inaccurate (e.g. «за Итаку» for «на Итаку», «торговых
  городах» for «торговых пунктах») and are fixed; lesson 1's Greek now reads «Σα βγεις…» as in
  the Ministry textbook.
- **Kavafis «Ithaki» lessons 1-4: the word-in-translation test asks 10 balanced questions, as in the Odyssey lessons.**
  Lessons 1-2 used to ask every item of their pool (dozens in lesson 2), and lessons 3-4 let you choose 20 or all (up to
  95); every lesson now draws 10 items, half «yes» and half «no» where the answer key has enough «no» rows, with no
  question-count choice.
- **Kavafis «Ithaki» lessons 1-4: the word-in-translation answers were re-checked.** The exercise asks whether a word is
  in the translation, but some answers had been judged by meaning: «βρεις» («[you] will find») counted as present in versions
  that say «не встанут на дороге», «σκέψις» («мысль») in a version that says «помыслам». 45 answers are corrected (41 now «no»,
  one now «yes», three set aside as borderline): a word counts as present only if the translation uses it, in any form, or a
  plain synonym; a different word does not.

## 2026-09-28
- **`2026_07_27` (Day 7, Odyss. IX.152-180) ported to the language switcher**,
  matching `2026_06_01`/`2026_06_15`: full English and Modern Greek
  translations for its 112-word vocabulary and both grammar-note sections
  (Τμῆσις, the imperfect/ναῦς-declension/Accusativus-cum-Infinitivo note),
  plus a coarse-to-fine stanza-range fallback (`find_stanza_translation`)
  so Pope's translation — transcribed against wider "equivalent passage"
  spans than this course's own stanza splits — resolves correctly instead
  of showing nothing for an exact-stanza lookup.
- **Fixed the Russian interlinear translator ("подстрочник") showing no
  text when selected, in `2026_06_01`, `2026_06_15`, and `2026_07_27`.**
  The notebooks hardcoded the old pre-port local file's section name; the
  shared `greek-knowledge-eee` translations file actually names that
  section `interlinear_ru` (matching `interlinear_en`/`interlinear_el`'s
  own convention), so the mismatch silently returned nothing.
- **Fixed the "About form-checking (EEE)" accordion body and the page
  footer staying in Russian after switching to English or Greek, in the
  same 3 lessons.** The accordion's body text (`eee_note.md`) was a single
  Russian-only file with no per-language variant — added
  `eee_note_en.md`/`eee_note_el.md`. The footer's "Source:" label was
  hardcoded to Russian regardless of the language switcher.

## 2026-09-26
- **3 Palaestra homework-review links (`2026_06_23`, `2026_07_07`×2,
  `2026_07_10`) pointed at PDFs in their own session directory instead of
  the directory that actually has the file.** `2026_06_23`'s answer key
  (`κεφ.I, (3)_ἀσκήματα_τέλος.pdf`) is only in `2026_06_26`'s directory;
  `2026_07_07`/`2026_07_10`'s translation exercise
  (`Κεφ.II(2)_μετάφρασις.pdf`) is only in `2026_07_03`'s. Both are cases
  where the material was handed out the following session but linked from
  the session it was homework for. Fixed by routing each link through a
  `NB_REMOTE.replace(...)` cross-directory reference, the same pattern
  already used elsewhere for material shared across sessions.
- **Palaestra's Greek-ordinal lesson titles ("Δίδαγμα α'" through "ι'")
  were never verified against source — replaced with plain Arabic
  numerals 1-10, matching the Russian "Занятие N" labels already used
  everywhere else.** Only 2 of the 10 sessions carry an explicit ordinal
  anywhere in their own lecture materials, and one of them contradicts
  the sequential guess (`2026_07_07`'s own vocabulary deck is
  self-labeled "the 6th lesson," not the 9th). Updated every copy:
  notebook titles, `index.tsv`'s `icon`/`greek` columns, `README.md` and
  `AGENTS.md`'s course-layout diagrams, and `AGENTS.md`'s own
  explanation of the old scheme.

## 2026-09-15
- **`2026_06_01`/`2026_06_15`: fixed the translation-presence exercise
  (`Άσκηση: η λέξη στη μετάφραση`) showing "no reviewed pairs yet" for
  every language on the deployed site.** `translation_presence.tsv` was
  read from a bare local path instead of `ensure_file()`, so it was
  simply missing in the WASM-exported deployment (unlike `greek.md`/
  `ictus.html`/the vocab TSVs, which already fetch remotely) — the
  exercise silently scaffolded an empty, all-unreviewed answer key
  instead of using the real reviewed data.
- **Same fix applied to the other 6 Odyssey lessons** (`2026_06_22`,
  `2026_06_29`, `2026_07_06`, `2026_07_13`, `2026_07_20`, `2026_07_27`),
  which had the identical bare-path bug — found via an audit of every
  other course's notebooks prompted by the fix above; no other course
  had this pattern.

## 2026-09-14
- **Localized `2026_06_01` and `2026_06_15` (the only 2 Odyssey lessons with
  a language switcher) end to end — every exercise now actually respects
  `lang_sel`, not just the surrounding UI labels.**
  - `LITERARY_TRANSLATORS` was hardcoded to Russian (Жуковский/Вересаев)
    regardless of `lang_sel.value`; now derived per-language from a
    `TRANS_BY_LANG` dict. Extended into a full manual translation-presence
    review: 495 `(lemma, form, translator)` rows across both lessons'
    `translation_presence.tsv` reviewed and given real `yes`/`no` judgments
    for Pope/Murray/Πολυλάς (previously unreviewed, silently excluded).
  - The stanza-match exercise (`stanza_match_widgets`/`.stanza_match_form`)
    picked a translator randomly across every language, not filtered by
    `lang_sel` — fixed via `eee-project` 1.14.0's new `valid_translators`
    parameter, threaded through from each lesson's own `TRANS_BY_LANG`.
  - The translation-presence exercise had the identical gap one level up
    (`build_translation_presence_items` had no translator filter at all,
    masked only by unreviewed rows being silently skipped) — fixed via
    `eee-project` 1.15.0's matching `valid_translators` parameter there.
  - Vocab word-gloss `meaning` columns (`vocab_I_1-21.tsv`/
    `vocab_IX_19-38.tsv`) were Russian-only free text, leaking into
    English/Greek UI (e.g. "Ἠελίοιο (Гелиоса...)"). Translated all 236
    words into English and Greek (`vocab_*_{en,el}.tsv`, new files); the
    notebook now picks the file matching `lang_sel.value`.
  - `подстрочник` (RU's own interlinear crib) was listed as valid for
    en/el too despite having no EN/EL content, so a random stanza-match
    pick could still surface raw Russian text in either language. Fixed
    in two parts: `TRANS_BY_LANG` no longer lists `подстрочник` for
    en/el, and `2026_06_15` (the lesson with real interlinear source
    text) now wires in genuine `interlinear_en`/`interlinear_el` content
    from `greek-knowledge-eee`, restoring proper multi-option
    stanza-match rounds instead of leaving en/el with only one candidate.
    `2026_06_01`'s `I.1-21` interlinear content didn't exist anywhere
    (an old attempt on an abandoned branch was judged unfit and never
    ported) — authored fresh and wired in the same way.

## 2026-08-28 (2)
- Added `kavafis_ithaki/3-4/`, the course's 3rd lesson (στ. 13-23, continuing
  directly after lesson 2's στ. 4-12), built from the `Kavafis_Ithaki/3-4/`
  pptx. подстрочник (this notebook's own corrected literal gloss -- the
  source pptx's own RU caption mistranslated σεντέφια as "шёлк", fixed
  rather than propagated) plus Шмаков/Бродский and Ильинская. Левитов
  dropped for this lesson only: his stihi.ru source page is genuinely gone
  ("Автор закрыл свою страницу"), confirmed via a live browser render, not
  just a fetch failure. Vocabulary hand-curated from the stanza + the
  pptx's own thematic slides -- the master dated-notes file's only
  Kavafis session (24/7/2026) turned out to already be fully consumed by
  lesson 1. `translation_presence.tsv` was hand-judged, then corrected 5
  times against live quiz testing (σπουδασμένος/Ильинская,
  σταματήσεις/both translators, εύχεσαι/Ильинская, μαθαίνω/Ильинская, all
  yes->no) -- Ильинская's more freely-restructured translation style kept
  substituting a related-but-different action or referent for the exact
  word being tested. Added a question-count selector (10/20/Все) to the
  presence exercise, wired to `balance_presence_items`'s existing `n=`
  parameter (needs `eee-project>=1.10.2`). `index.tsv`/`README.md` updated;
  `AGENTS.md` build-history note added.

## 2026-08-28 (1)
- ellinika_b chapter_11: translated all 14 previously-untranslated example
  sentences in the "Когда используется" grammar table (RU/EL/EN, main
  notebook + `_ru`/`_el` variant files); added a clarifying sentence on
  να/ας/μη(ν) alternatives to Απλή Υποτακτική; reworded the RU intro
  paragraph; applied a user-supplied corrected table (guillemets, reworded
  glosses), then reverted an initial "Θέλω/θα ήθελα" row-split back to one
  combined row after checking the real textbook, which presents it as a
  single item.
- ellinika_b chapter_12: 2 small wording fixes (μη(ν)/μήπως + θα phrasing;
  "с завтрашнего дня" gloss).
- ellinika_b chapter_08: cross-checked an external grammar review
  (`analisys/ellinika_b1/ch08.notes.md`) against the real textbook -- 2 of
  its claims didn't hold up (the book already uses the stated conditional
  terminology; γκρινιάρης's declension dash is in the book too), 2 did and
  were applied: broadened an overly-narrow adjectives-section header and
  removed 3 duplicate words from the "other adjectives" list (RU/EL/EN,
  main notebook + all 3 `_ru`/`_el`/`_en` variant files); added explicit
  «ты» to 3 conditional-sentence rows for pronoun consistency (RU only).

## 2026-08-27 (8)
- Added `tools/fix-gitlab-unified-pages-scope.py` (+ `make
  fix-gitlab-unified-scope`), a deterministic fix for a regression that hit
  live Pages twice (2026-08-12, 2026-08-18 per project history, and again
  today): `git reset --hard codeberg/pages` on GitLab's unified
  `created_with_eee` checkout silently reintroduces the split-off
  odyssey/palaestra/kapodistrias/kavafis_ithaki/zorba content and deletes
  `.gitlab-ci.yml` -- neither exists on Codeberg's `pages` branch to reset
  "back" to, so a plain reset can't recover them. The script removes the
  5 course directories and restores `.gitlab-ci.yml` from its last-known
  content; idempotent, prints nothing when already correct.

  Also fixed a real, separate Makefile bug found while wiring this up:
  `GITHUB_PAGES_DIR`/`GITLAB_UNIFIED_PAGES_DIR` defaulted to the `main`-branch
  checkouts, not the `-pages-worktree` ones every other pages-branch target
  actually needs -- `make fix-gitlab-unified-scope` run against the wrong
  default briefly deleted tracked source files from the GitLab `main`
  checkout (working-tree only, nothing staged or pushed, fully recovered via
  `git checkout --`). Corrected both defaults to point at the
  `-pages-worktree` checkouts, matching `PAGES_DIR`'s existing convention.

## 2026-08-27 (7)
- Completed the vocabulary/phrase-drift audit from (5)/(6) above with a
  systematic script-driven pass instead of spot examples: checked every
  chapter's "Useful Phrases" table against `phrases_ru.tsv` (all 10
  chapters) and "Vocabulary" table against `nouns/verbs/adjectives_ru.tsv`
  (ch07-09, 11-12, the chapters Pattern B was originally flagged in). Also
  re-verified Kapodistrias's 4 lessons word-by-word -- the original audit's
  "2 of 4 drifted" claim didn't hold up; only the already-reviewed
  `σύγκρουση` case (left as-is) was real. Result: ~110 apparent mismatches
  surfaced, all but one were pairs of equally-valid Russian phrasings (e.g.
  "Как поживаешь?" vs "Как у тебя дела?") with no pedagogical difference --
  left alone rather than arbitrarily picking one over the other. The one
  genuine find: ch12's `ζαλίζομαι` was glossed "кружиться голова", an
  ungrammatical wrong-verb-form construction, fixed to match the TSV's
  correct "чувствовать головокружение" in both `chapter_12_notebook.py`
  and its `_ru` variant.

## 2026-08-27 (6)
- Cross-checked an external ChatGPT naturalness review of ellinika_b's
  Russian translations (`analisys/ellinika_b1/tr-s.md`) against the real
  textbook PDF rather than accepting it at face value: of its 6 highest-
  confidence "wrong" flags, 5 were genuine and fixed (ch01's "Α, και πού
  'σαι..." was glossed everywhere as literal "where are you" instead of the
  discourse idiom "oh, one more thing..." -- confirmed via p.10's dialogue,
  an answering-machine message where a literal reading is impossible; ch03
  "Δε μου λες", ch06 "Για πότε ενδιαφέρεστε;" and "Γίνεται χαμός.", ch08
  "Πώς κάνεις έτσι;"), and 1 was confirmed correct as already written
  (ch12's "προσέξεις τη μηχανή" -- the real p.187 dialogue ties "τη μηχανή"
  specifically to the other party's motorcycle, so ChatGPT's suggested
  "the road" would have been less accurate, not more). For 4 of the 5 real
  fixes, `chapter_NN_notebook.py` already had the correct text -- only the
  standalone `phrases.tsv`/`phrases_ru.tsv` (and ch08's `_el`/`_en`/`_ru`
  variants) still carried the older, wrong version.

## 2026-08-27 (5)
- Audited every course notebook's vocabulary/phrase tables against their
  TSV sources (`/simplify`-style 4-agent pass): fixed real drift in
  ellinika_b ch01 (a character's surname transliterated two ways), ch02
  (dropped object pronoun), ch04 (word-order variant), ch06 (`phrases.tsv`
  was missing the "Τι θα πάρετε;" row a 2026-07-23 fix already corrected in
  the notebook), ch07 ("Enough already!" vs. the extraction-verified "Good
  grief!"), and ch11 (a ferry-phrase wording, plus "ο Δεκαπενταύγουστος"
  had three different translations across the notebook/`nouns.tsv`/
  `vocabulary.tsv` -- corrected to the notebook's fuller, extraction-backed
  reading). Also fixed 2 Palaestra lessons' `οὐκέτι` (a real grammar error,
  not just a style variant), a missing `ὦ` in their reference tables, and
  a spurious second sense on ch06_09's `λέγω`. Each fix was checked against
  that chapter's own textbook extraction or resolved by internal
  consistency -- never a blanket "TSV wins" rule.

  Deleted all 10 ellinika_b `vocabulary.tsv` (+ ch03's `vocabulary_ru.tsv`)
  as orphaned, loaded by zero notebooks -- verified ~100% redundant with
  `nouns.tsv`/`verbs.tsv`/`adjectives.tsv` after a first automated pass
  wrongly flagged real overlap as "unique content" (missed by gender-suffix
  and common-gender-marker formatting differences between the files).
  Migrated the two genuine, extraction-verified gaps that survived manual
  verification before deleting: ch11's noun "ευκαιρία" and 11 multi-word
  phrases across ch08/09/11 that existed nowhere else in the deployed
  material, into `nouns.tsv`/`phrases.tsv` (+`_ru`) so they actually reach
  students. Also corrected `ellinika_b/AGENTS.md`'s "Known gap" section,
  which was still describing a bare-`pd.read_csv` bug that was actually
  fixed course-wide back on 2026-08-01 (commit `dd1d31d`, PR #25) -- the
  note was just never updated afterward.

## 2026-08-27 (4)
- Same regression class as the Odyssey title fix below, found while
  investigating it: `Ελληνικά Β1`'s Russian hero subtitle was deliberately
  changed from "Интерактивные тетради" to "Интерактивные конспекты" directly
  on the deployed hub HTML on 2026-08-13, but `gen_hub.py`'s `HUBS["ellinika_b"]`
  hero dict and `modern_greek/index.tsv`'s `title_ru` column were never
  updated to match, so any hub regeneration would have silently reverted it.
  Corrected the source (`gen_hub.py`, `modern_greek/index.tsv`) and the
  course-index notebook's own hero cell (`modern_greek/ellinika_b/notebook.py`)
  to "Интерактивные конспекты" throughout. The unrelated root-hub occurrence
  of "Интерактивные тетради" (the top-level courses page, not this course)
  is correct as-is and was left untouched.

## 2026-08-27 (3)
- Correction to the 2026-08-26 entry below about Odyssey's Russian title: that
  entry had the direction backwards. "Одиссея с Гомером" was a deliberate
  rename applied directly to the deployed hub HTML on 2026-08-13, but
  `gen_hub.py`'s own `titles` dict (and `ancient_greek/index.tsv`'s
  `title_ru` column) were never updated to match. Regenerating the hub via
  `gen_hub.py` in the 2026-08-26 fix below read from that stale dict and
  silently reverted the deployed title back to "Одиссея для отважных" --
  the opposite of "incidentally picked up" a fix. Corrected the source
  (`gen_hub.py`, `ancient_greek/index.tsv`) and every place the name is
  repeated in the course's own notebooks (topbar title, page heading,
  `app_title`, across the course-index notebook and all 8 lesson
  notebooks) to "Одиссея с Гомером" throughout.

## 2026-08-27 (2)
- Deduplicated vocabulary-table loading across Palaestra and Kapodistrias,
  found while auditing notebook-table/TSV consistency: 8 of 10 Palaestra
  lessons reimplemented `GreekUtils.load_vocab_table()` locally instead of
  calling it; 3 of those also computed an identical second word-list
  (`VOCAB_ALL`) from the same files already loaded as `VOCAB_WORDS` earlier
  in the same file, for no functional difference. Collapsed both to the
  shared helper / single load. Left `2026_06_09`'s `csv.DictReader`-based
  read alone -- that notebook doesn't declare `pandas` as a dependency,
  which is exactly why it avoided the pandas-based shared helper in the
  first place; verified this the hard way (a first attempt to "simplify"
  it broke the page under Pyodide with `ModuleNotFoundError: No module
  named 'pandas'`, silently, with no visible error in the page text --
  only caught via the browser console). Also swapped
  `kapodistrias/26_05_01`'s manual `pd.read_csv` vocabulary-table read for
  the same shared helper already used two lines below it for nouns, and
  deleted `kapodistrias/26_05_01/verbs+.tsv`, an unreferenced duplicate of
  9 rows already present in that lesson's `vocabulary.tsv`.

## 2026-08-27
- Renamed "Ελληνικά Β" to "Ελληνικά Β1" and "Σύγχρονα Ελληνικά" to "Νέα
  Ελληνικά" everywhere either appears as a UI label (hub cards, topbar
  titles, browser-tab titles) across `gen_hub.py`, both `index.tsv` hub
  files, and the ellinika_b course-index and all 10 chapter notebooks.
  Left every textbook-citation instance untouched (extracted_content.md
  files, "**Textbook:** Ελληνικά Β'..." lines, and the per-chapter
  AGENTS.md/README.md prose) -- those describe the real printed book's
  title, not the UI label being renamed. Also added an explicit
  `app_title` to all 37 lesson/chapter notebooks across every course
  (ellinika_b, odyssey, palaestra, kapodistrias, zorba, kavafis_ithaki):
  marimo falls back to the bare filename (e.g. "chapter 01 notebook") as
  the exported page's browser-tab title when `app_title` is unset, which
  every one of these notebooks previously left unset. Each title is built
  from that course's own already-vetted `index.tsv` label/title columns,
  verbatim, in the course's own default UI language -- no invented text.

## 2026-08-26 (3)
- Fixed b1greeklanguageandculture's own hub page (kapodistrias/kavafis_ithaki/
  zorba course cards) 404ing on its GitLab split project
  (created-with-eee-b1glc) -- reported live by the user right after the
  2026-08-26 ancient_greek/modern_greek hub-link fix below. Root cause was
  different from that fix, and simpler: modern_greek/b1greeklanguageandculture/
  index.tsv's own `url` column used absolute unified-project paths
  (`/created_with_eee/modern_greek/b1greeklanguageandculture/kapodistrias/`),
  while ancient_greek/odyssey/index.tsv's equivalent column already used
  plain relative paths (`2026_06_01/`) for the exact same
  hub-card-to-immediate-subdirectory relationship. Since both the unified
  deployment and the split project keep each course/lesson directory
  directly nested under its own hub, a bare relative href resolves
  correctly in both places with no client-side host detection needed --
  matched b1glc's TSV to the convention odyssey's already used. Verified
  against both the unified pages-worktree layout and the actual
  created-with-eee-b1glc checkout directly (both serve the linked
  subdirectories at HTTP 200 via the same relative hrefs).

## 2026-08-26 (2)
- Fixed grammar explanations and translations in ellinika_b chapters 9, 11,
  and 12, found via cross-AI review reports (analisys/ellinika_b1/ch{09,11,
  12}.md) and verified page-by-page against the source textbook, continuing
  the same pass that covered chapters 6-8 (see 2026-08-25 (3) below). ch09:
  the "Simple Future = one completed action" comparison note recurring in
  its own Continuous Future cell, the Tenses-in-Context table's column
  headers literally mislabeling Future-tense rows as "Past," an
  indirect-questions rule missing the yes/no-uses-αν case, and translated
  the el branch's four grammar/pronunciation cells into actual Greek (same
  untranslated-duplicate pattern as ch06's -δες cell -- the fourth, the
  Φωνή-γραφή/elision cell, was missed by an initial byte-identity check
  since it differed from the en branch by two table alternates, not zero,
  and was only caught on a later pass). ch11: the Simple Subjunctive's
  "same stem as Simple Future, swap θα for να" framing (checked against the
  book's own pp. 168-169 -- pure example lists and bare formation tables,
  no such prose rule at all), and a conditional section that collapsed the
  book's own two explicitly-labeled patterns (open condition vs.
  invitation/advice) into one undifferentiated table. ch12: a notebook-only
  "same stem" sentence that also mixed a 2nd-person conjugated form (τρως)
  into what was presented as "the stem," and "Once / completed" /
  "Ongoing / repeated" table headers where the book's own labels (checked
  against p. 192) are the bare "μία φορά" / "συνέχεια συχνά," no
  completion/repetition claim attached.

  ch12 in particular turned out to be a striking check-before-fixing case:
  of 6 items both reviewers flagged as high-confidence, 4 were verified
  word-for-word against book pages 188-192 and found to be the textbook's
  own stated framing -- including "Φοβάμαι ότι = certainty," which the book
  glosses explicitly as "Είμαι σχεδόν σίγουρος" (I am almost certain).
  Neither reviewer had access to the book to catch this.

## 2026-08-26
- Fixed broken hub-card links to the 3 GitLab-split courses (odyssey,
  palaestra, b1greeklanguageandculture) on the GitLab-hosted copy of the
  unified project's ancient_greek/modern_greek hub pages -- reported live as
  a 404 on eee-project.gitlab.io/created_with_eee/ancient_greek/odyssey/.
  gen_hub.py had no host-awareness at all: every hub card's href is read
  verbatim from index.tsv as a root-relative path, which is correct on
  Codeberg/GitHub (where these 3 courses live at that path) but wrong on
  GitLab specifically, since all 3 were deliberately split into their own
  GitLab projects for the 1GB Pages-per-project cap (see README). Fixed by
  baking a small client-side host check into gen_hub.py's own template
  (matching the same live-hostname-detection pattern eee_footer()'s "Source"
  link and the 2026-08-25 eee_lang fix already use, rather than a
  fragile post-generation hand-patch): affected cards get a
  `data-gitlab-href` pointing at the split project's own Pages URL, and a
  small inline script swaps it in only when `location.hostname ===
  'eee-project.gitlab.io'` -- Codeberg and GitHub keep the unmodified
  root-relative href. Verified via Playwright with real route interception
  (not a `location` object mock, which Chromium doesn't allow overriding) at
  both the true GitLab hostname and a non-GitLab one. Regenerating the two
  affected hubs also incidentally picked up an unrelated, already-committed
  source fix (Odyssey's Russian title in ancient_greek/index.tsv had said
  "Одиссея для отважных" since at least 2026-08-05, but the deployed hub was
  never regenerated to pick it up) -- hub regeneration is a manual step per
  the README, so this kind of drift is expected until it's automated.

## 2026-08-25 (3)
- Fixed grammar explanations and translations in ellinika_b chapters 6-8,
  found via cross-AI review reports (analisys/ellinika_b1/ch0{6,7,8}.md)
  and verified page-by-page against the source textbook before changing
  anything. ch06: the aorist stress-rule sentence (claimed an exact "3rd
  syllable" position rather than a ceiling), the -δες plural "one rule
  across all genders" framing (conflates the masc/fem -δ- patterns with
  the unrelated neuter -ατα pattern), and translated the el branch's -δες
  grammar cell into actual Greek (it had been left as an untranslated
  duplicate of the English branch). ch07: the augment rule wrongly said
  "monosyllabic" stems (ru already correctly said "two-syllable"; neither
  cited example, παίζω/γράφω, is monosyllabic), the -αν/ε ending notation
  (book uses -αν(ε)), and an elision bracket reading [ε-, ι-] while its
  own table lists a η-initial example (το ήξερε). ch08: the Simple
  Future's "single, completed action" definition (conflates completion
  with perfective aspect, same issue as ch06/ch07's tense definitions), an
  overly narrow θα αγοράζω gloss, a stale "Πώς κάνεις έτσι;" translation
  that didn't match the chapter's own already-verified
  extracted_content.md, an absolute "often colloquial" framing on the
  -ης/-α/-ικο adjective type, and a wind-direction list missing the head
  noun on ανατολικός/δυτικός. Left untouched: several other reviewer-
  flagged items that turned out to be faithful transcriptions of the book
  itself -- the conditional clause's "χωρίς το θα" phrasing is the
  textbook's own verbatim wording; γκρινιάρης's blank Gen.Pl.Fem. cell,
  ανεβαίνω/κατεβαίνω's dual future forms, and μικρούλης's inclusion in the
  adjective list are all exactly as printed.

## 2026-08-25 (2)
- Removed the "Open in molab" badge from every notebook's title cell
  (41 files across ellinika_b, odyssey, palaestra, kapodistrias,
  kavafis_ithaki, zorba, and the modern_greek hub) -- content is served
  from self-hosted WASM Pages now, not molab, and the badges pointed at
  molab uploads that are no longer the primary way students reach a
  lesson. Per AGENTS.md, the badge was always "a separate, optional
  convenience link... no connection to index.tsv or to whether the lesson
  is actually live on Pages" -- removing it doesn't touch deployment.
  Three distinct removal shapes depending on how the badge was wired in:
  a `_badge` variable interpolated into a title string (ellinika_b,
  kapodistrias, kavafis_ithaki, zorba), `_badge` rendered as its own
  `mo.md(_badge)` list element (odyssey), or the badge markdown inlined
  directly with no variable at all (palaestra, modern_greek hub -- the
  latter's badge was its own standalone cell, removed entirely rather
  than left empty). The two code comments elsewhere describing molab's
  file-bundling behavior (odyssey, kavafis_ithaki) are about a real,
  separate authoring gotcha and were left untouched. Verified live
  (marimo check clean repo-wide; a 5-notebook sample spanning every
  removal shape executes with zero errors).

## 2026-08-25
- Added `athenaze_cap1_adjs.yaml`/`athenaze_cap2_adjs.yaml`, Palaestra's
  Athenaze chapters I/II adjective lexicons (`2026_06_09`'s notebook
  already wired both filenames into its `AncientGreekBackend(lexicons=...)`
  call; only the data files themselves were missing). Every form
  cross-checked against Perseids Morpheus; `μικρός`/`σκαιός` use full
  `forms:` overrides where the stems/accents mechanism gets the "α-purum"
  genitive/dative singular feminine wrong (ᾱ instead of computed η). Also
  wrapped a long inline `mo.md()` materials line onto its own multi-line
  f-string in three other 2026 Palaestra lessons (06_12, 06_16, 06_19) for
  readability, and bumped their `__generated_with` marimo version string.

## 2026-08-24
- Rolled out chapter_08's nav_icons/show_prev_when_done pos-test and
  phrase-quiz UI polish (see 2026-08-22 below) to the other 9 `ellinika_b`
  chapters (01,02,03,04,06,07,09,11,12), and unified the phrase quiz's
  duplicated per-mode state into one shared set of `mo.state()` pairs
  (`cv_phrase`, `remaining_phrase`, `score_phrase`, `restore_phrase`,
  `history_phrase`, `future_phrase`, `checked_phrase_d`) used by both "type
  the answer" and "multiple choice" modes — previously each mode tracked
  its own separate state, which could silently drift (e.g. mismatched
  score/position when switching modes mid-quiz). `GreekUtils` construction
  now takes `config=dataclasses.replace(MODERN_GREEK, nav_icons=True,
  show_prev_when_done=True)` once per notebook instead of repeating both
  kwargs at every call site (~130 occurrences removed); see `eee_project`
  1.10.0's own changelog and AGENTS.md's new "Course-wide GreekConfig
  customization" section for the mechanism. Each chapter's `eee-project`
  PEP-723 dependency bumped to `>=1.10.0` to match. Verified live: all 10
  chapters' example notebooks execute cleanly end to end (554 cells, zero
  errors) against the updated `eee-project`.
- Added two Claude Code skills for this repo's own workflow:
  `verify-pages` (drives headless Playwright across Codeberg/GitHub/GitLab
  to confirm hub navigation and a real WASM lesson boot, not just an HTTP
  200) and `ship-eee-change` (the full commit-branch-PR-merge-mirror-sync
  workflow, written specifically because mirror sync has been missed on
  this repo three separate times).

## 2026-08-23
- Grammar/transcription fixes in `ellinika_b` chapters 2-4, cross-checked
  against the source textbook: chapter_02's extracted content had a missing
  accent (`το τηλέφωνο του` → `το τηλέφωνό του`) and mis-described its own
  vowel-drop rule (elision of the *verb's* vowel before ε-, not the pronoun
  suffix's); chapter_03's ίδιος/τέτοιος/τόσος demonstrative table showed
  `τόσος`'s masc. accusative as bare `τόσον`, now `τόσο(ν)` matching the
  other two rows' parenthesized-final-ν convention, applied across the
  notebook and its `_el`/`_en`/`_ru` sources; chapter_03's `η οδός` gained a
  distinguishing note (`street (formal, + name)`) against `ο δρόμος`;
  chapter_04's extracted content fixed a verb form (`Ακολουθήστε` →
  `Ακολουθήσατε`) and softened an overstated invariance claim about
  καφετής/καφετιά/καφετί. Also disambiguated chapter_04's φαρδύς/πλατύς and
  παχύς/χοντρός adjective pairs (both previously flattened to identical
  "wide"/"fat, thick" translations — the same collision class as the
  2026-08-21 vocab fix below) across `adjectives.tsv`, `adjectives_ru.tsv`,
  and `vocabulary.tsv`.

## 2026-08-22
- Fixed chapter_08's phrase quiz showing "Select at least 4 phrases for a
  real multiple-choice quiz" in "Type the answer" mode too, blocking it with
  as few as 1-3 phrases selected even though free-text answers have no
  multiple-choice-style minimum -- the `< 4` gate applied regardless of
  `phrase_mode`, when it should only ever apply to the multiple-choice mode
  it names. Now checks the truly-empty case first (`phrases_empty`, unused
  until now despite being added alongside the feature) and gates the `< 4`
  message on `phrase_mode.value == "choice"` specifically.
- Added a "warn"-colored (orange) Check button to the phrase quiz's "Type
  the answer" mode, live as-you-type, and reordered its Prev/Next buttons to
  bare ◀/▶ triangles flanking Check, hidden (not greyed out) at a history
  boundary -- e.g. ◀ is simply absent on the first phrase, reappearing once
  there's history to go back to -- both via new opt-in `eee_project` 1.9.1
  parameters (`word_drill_check_button`, `nav_icons=True`) that leave every
  other `word_drill_widgets`/`word_drill_form` caller (Odyssey's word-form
  quizzes) unaffected. See eee-project's own changelog for the mechanism,
  including two real bugs this surfaced and fixed in the same pass: a check
  button that recolors live necessarily rebuilds on every check attempt,
  which was erasing the wrong-answer feedback before it ever rendered until
  `word_drill_display` gained a persisted-state fallback for "was this exact
  text just checked"; and a first attempt at the hide-when-disabled nav
  crashed the live notebook outright (`AttributeError`) because a real
  `mo.ui.button` has no readable `.disabled` after construction, unlike the
  test double -- full suite stayed green while the live page threw.
- Verified the phrase quiz's forward/backward navigation across a full
  15-phrase cycle by driving the live notebook through marimo-pair (not
  just clicking around by hand) after a report that some buttons "don't
  get presented" at edge cases. The history walk itself turned out
  correct in both directions, including the seam between replaying
  history and reaching a genuinely new word. But the done screen (all 15
  phrases finished) had two real issues: the restart button showed a bare
  ▶ (visually contradicting its own "Press «Again»" text) -- now shows ↺,
  matching the icon `make_renew_button` already uses elsewhere -- and Prev
  was entirely absent there, so a finished quiz could only restart, never
  be reviewed. Added `show_prev_when_done=True` (new opt-in `eee_project`
  1.9.1 parameter, scoped to this quiz -- Odyssey's word-form quizzes and
  every other caller sharing the same done-screen code keep today's
  restart-only behavior) so Prev now works from the done screen too:
  reviewing the last answer decrements the score/history exactly like
  reviewing any other answered word, and clicking Next again returns
  cleanly to the same done screen. See eee-project's own changelog for
  the mechanism.
- Extended the ◀/▶ triangle nav (hidden, not greyed, at the start of
  history) from "Type the answer" mode to "Multiple choice" mode too, so
  both quiz modes look and behave consistently -- new opt-in
  `eee_project` 1.9.1 `nav_icons=True` on the `word_quiz_widgets`/
  `word_quiz_form` calls, alongside the existing `word_drill_widgets`/
  `word_drill_form` ones. Verified live: ◀ absent on question 1 of a
  5-phrase multiple-choice run, both ◀/▶ present on question 2.
- "Multiple choice" mode's Next button now always advances, whether or
  not a radio option was picked -- previously it only re-rendered the
  same question in place until you chose something, unlike "Type the
  answer" mode (an empty submit there has always just scored wrong and
  advanced). This is `eee_project` 1.9.1's own default `word_quiz_form`
  behavior, not a per-notebook opt-in, so it applies to every other
  Odyssey/Palaestra lesson using multiple-choice quizzes too, not just
  this one -- confirmed explicitly before making it the default rather
  than scoping it here. Verified live: clicking ▶ with nothing selected
  advances (1/4 → 2/4, still 0 correct) and ◀ correctly reviews it back
  as an unanswered question with no radio pre-selected.
- Added text labels back to the ◀/▶ nav triangles (e.g. "◀ Prev",
  "Next ▶", "↺ Again" on the done screen) instead of bare glyphs, and
  confirmed Prev/Next stay first/last in the button row in both quiz
  modes (an `eee_project` 1.9.1 fix ensures this holds even with an
  optional extra button in the row, though this course's own phrase quiz
  doesn't currently use one). Verified live: "◀ Prev" / "Check" /
  "Next ▶" all render correctly, in order, through a full type-answer
  cycle.
- Extended the same ◀/▶/↺ nav treatment to chapter_08's noun/verb/
  adjective "pos tests" (`Test 1: Nouns` / `Test 2: Verbs` / `Test 3:
  Adjectives`), via `eee_project` 1.9.1's `nav_icons=True` now also
  supported on `paradigm_drill_widgets` and the `verb_`/`noun_`/
  `adjective_paradigm_drill_form` calls. In the same pass, `eee_project`
  fixed an unrelated pre-existing bug this surfaced: the English
  translations for these buttons already had triangle icons hardcoded
  into just the English text ("Next ▸", "◂ Prev", "↺ Start over" --
  Russian/Greek were plain), which would have shown doubled-up icons once
  `nav_icons` added its own; now plain in English too, consistent with
  every other language and every other nav button in the course. Verified
  live on the noun test: ◀ Prev appeared once history existed.
- Compared the two test families' button logic directly at the user's
  request after noticing that selecting only one word/phrase left pos
  tests with just a "Check" button, while phrase tests still showed
  "Next" too. Root cause: `paradigm_drill_widgets` disabled Next whenever
  `remaining_len <= 1`, while the phrase quiz's own Next was never
  disabled by remaining count at all -- a genuine, if narrow,
  inconsistency between the two families rather than a bug in either one
  alone (pos tests also never scored a skipped word as wrong the way
  phrase tests do, so there was no scoring reason for the difference).
  Confirmed with the user and fixed in `eee_project` 1.9.1: Next in pos
  tests is no longer disabled at exactly one word remaining, matching the
  phrase quiz -- skipping the sole word via Next now goes straight to the
  done screen, unscored (this family still has no per-word score to get
  wrong on skip). Verified live on the noun test with a single noun
  selected: "Next ▶" was clickable and correctly reached "All nouns done
  for this session!" with "↺ Start over" rendering correctly.
- Chapter_08's noun/verb/adjective "pos tests" (`Test 1: Nouns`/`Test 2:
  Verbs`/`Test 3: Adjectives`) can now be reviewed via Prev from their own
  done screen too, matching the phrase quiz's existing "Type the answer"
  mode -- previously a finished pos-test round only offered "Start over",
  with no way back into the last word answered. New opt-in `eee_project`
  1.9.1 `show_prev_when_done=True` parameter, added to all three pos-test
  call sites, alongside the existing `nav_icons=True`. Found in the same
  pass as the fix: pos-tests' Prev button wasn't just hidden on the done
  screen, it was structurally unreachable there even if rendered -- see
  eee-project's own changelog for the mechanism, and for why a single
  shared function turned out to cover the done *screen* (message, score
  line, buttons) but not the two families' Next-button click-handling,
  which track genuinely different state. Verified live on the noun test
  with a single noun selected: the done screen now shows "◀ Prev"
  alongside "↺ Start over", and clicking it correctly returns to the
  question; re-confirmed the phrase quiz's own done screen is unchanged
  by the underlying refactor ("🎉 All words done! Press «Again» to
  repeat.", "Correct: 0 / 1", "◀ Prev" / "↺ Again").

## 2026-08-21
- Fixed vocab TSV translation collisions across `ellinika_b` and
  `kapodistrias`: pairs of distinct Greek words sharing the exact same
  `Translation` value, which makes them indistinguishable in a quiz/checker
  since the prompt shown is the translation (e.g. `ο μεζές`/`το ορεκτικό`
  both "appetizer"; `η ηλιοφάνεια`/`η λιακάδα` both "солнечная погода").
  Added `check-vocab-collisions.py` (+ `make check-vocab`) to catch this
  mechanically going forward — groups every TSV's rows by `Translation` and
  flags any value shared by 2+ distinct `Word` values. See AGENTS.md's new
  "Vocabulary TSV translation collisions" section for the resolution
  workflow.

## 2026-08-19
- Added `verify-pages-deploy.py`, a standalone script that checks whether
  created_with_eee's Pages deployments are actually serving current content
  across all 6 known sites (Codeberg/GitHub/GitLab for the main repo, plus
  the three GitLab split projects: odyssey, palaestra, b1glc) -- a clean
  `git push` to a `pages` branch is not evidence the site updated. Built
  after GitHub's legacy Pages build got silently stuck "building" for 24+
  hours after a transient 503 from GitHub's own deploy API, with zero
  signal from the push itself. Cross-checks the legacy builds API against
  the Actions run for the same commit (the builds API can show "building"
  forever even after the Actions run actually succeeded) via `gh`, checks
  the latest pipeline for GitLab's CI/CD-based Pages via `glab`, and falls
  back to a live no-store fetch (status/last-modified/etag) everywhere,
  since Codeberg has no deploy-status API at all. Tested against the
  current, already-verified-healthy deployment state: all 6 sites report
  `[OK]` (or `[--]` for Codeberg, by design).

## 2026-08-17
- Removed the "Load nouns/verbs/adjectives/pronouns TSV" upload buttons from
  every ellinika_b chapter (01-12, including its `_el`/`_en`/`_ru` legacy
  source variants) and both kavafis_ithaki lessons -- 91 buttons across 37
  files total. First pass only matched the English "Load ... TSV" label
  text (37 buttons, 19 files); a second pass caught 54 more that used
  Greek/Russian labels or a different English wording/argument order the
  first regex didn't anticipate ("Φόρτωση TSV ουσιαστικών", "Upload nouns
  TSV", `mo.ui.file(filetypes=..., label=...)`). Each vocab table now
  always loads straight from its bundled TSV, the same fallback path every
  notebook already used when no file had been uploaded -- the override was
  never used in practice and only added a confusing extra control above
  each table. kapodistrias and zorba keep their upload widgets (never asked
  to remove them there).
- Added `eee_project` 1.8.0's `GreekUtils.vocab_table()`/`load_vocab_table()`
  (see eee-project's own changelog) and migrated every call site in the
  repo to use them instead of hand-rolled `mo.ui.table(...)`/
  `ensure_file()`+`pd.read_csv()`/`os.path.join()`+`try`-`except` code --
  189 table-construction sites and 186 load-fallback sites across 63 files
  (all of ellinika_b, kavafis_ithaki, kapodistrias, zorba). Each course's
  own quirks (kapodistrias/zorba's upload-widget override, some `_ru`
  variants unconditionally preferring the Russian file over checking the
  interface language, chapters without `RAW_BASE`/remote-fetch) are
  preserved exactly via the new helpers' `file_upload=`/`ru_variant=`/
  `language=`/`remote_base=` parameters -- a pure refactor, no behavior
  change. Verified: `py_compile` + `marimo check` clean across all 65
  files in the four affected course directories; live end-to-end retest of
  the κεμπάπ fix (search, select, fill all 6 fields, submit) on chapter_06
  after the full migration; kapodistrias smoke-tested to confirm its
  upload widget and bundled-file fallback both still work. `ruff` caught a
  real side effect of the load-cell migration: 26 `_el`/`_en`/`_ru` files'
  shared setup cell imports `pandas` only to hand it down to the old
  `pd.read_csv(...)` load cells -- now unneeded, `ruff --fix` removed the
  30 now-dead imports (`os` stays; still used locally for `notebook_dir`).

## 2026-08-16
- Every vocabulary-selection table (`mo.ui.table(df_noun/df_verb/df_adj/
  df_pron/..., selection="multi", ...)`) across every course notebook now
  passes `page_size=len(<df>)`, so the table shows every row on one
  scrollable page instead of paginating at marimo's default 10/page (max
  selectable via the "Rows per page" dropdown is 100 -- chapter_06's 135
  nouns didn't fit even at that ceiling). Reported live: a word deep in a
  long list (γαλακτοκομικά, row 106 of 135) was easy to miss when paging
  manually rather than using the search box; this removes the need to page
  or search at all. 190 call sites across 61 files (all of ellinika_b,
  kavafis_ithaki, kapodistrias, zorba). No `page_size` was previously set
  on any of these calls. Verified live on chapter_06: all three tables
  (135/74/7 rows) now render with zero pagination controls.

## 2026-08-15
- Fixed `adjective_paradigm_drill_form()`'s missing `adj_meta` threading in
  14 more notebooks -- `chapter_03` got this fix on 2026-08-14 (see below),
  but every other adjective test in the repo still called the function
  without `adj_meta`, which has been a required argument since
  `eee-project` v1.7.0. Any of them crashed with `TypeError: missing 1
  required keyword-only argument: 'adj_meta'` the instant a student picked
  a word to practice -- reported live from `chapter_04`. Audited every
  `adjective_paradigm_drill_form()` call site in the repo and fixed the
  same gap in `modern_greek/ellinika_b/chapter_01/02/06/07/08/09/11/12`,
  `ancient_greek/palaestra/ancient_greek.2026.summer/2026_07_03/07/10`,
  and `modern_greek/b1greeklanguageandculture/kavafis_ithaki/1/2`.

## 2026-08-14
- `modern_greek/ellinika_b/chapter_03`: added a dedicated pronoun test (Test 4),
  alongside the existing adjective test. κανένας is engine-mismatched as an
  adjective (the Adjective engine mis-declines it; `Pronoun('κανένας').all()`
  already gets it right) -- moved to the new pronoun-only test. ίδιος/μόνος
  are genuinely dual-class and stay in both tests. New Test 4 section mirrors
  Test 3's structure; requires `eee-project>=1.7.1`. Also fixes Test 3's own
  missing `adj_meta`/`active_slots` threading, which would have broken once a
  newer `eee-project` reaches PyPI.
