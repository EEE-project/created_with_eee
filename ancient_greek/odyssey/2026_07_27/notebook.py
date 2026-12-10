# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.25.1",
#     "eee-project>=1.29.0",
#     "ancient-greek-backend-eee>=2.0.0",
#     "unimorph-backend-eee>=1.0.3",
#     "modern-greek-backend-eee>=1.0.0",
# ]
# ///

import marimo

__generated_with = "0.23.14"
app = marimo.App(width="medium", app_title="Odyssey with Homer — Day 7: Odyssey IX.152–180")


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import ConfigStore, eee_topbar
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(__file__, f"{_ROOT}/ancient_greek/odyssey/index.tsv", ga=f"{_ROOT}/ga.json")
    _TITLES = {
        "ru": "Одиссея с Гомером",
        "en": "Odyssey with Homer",
        "el": "Οδύσσεια με τον Όμηρο",
    }
    eee_topbar(mo, back_url=cfg.index_url(), lang=lang_sel.value, titles=_TITLES,
               page_titles=cfg.page_titles(_TITLES, "2026_07_27/"), ga_config=cfg.ga_config(), same_window=True)
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(cfg):
    import pathlib as _pl
    # Course-local lexicon files (moved from greek-inflexion-eee 2026-07-31,
    # see this course's own AGENTS.md) -- Epic-register, Odyssey-course-
    # vocabulary-specific data merged into ag_backend/ag_homer below,
    # alongside homer (same register), not lsj/byzantine (Attic/Koine).
    _odyssey_yamls = [_pl.Path(__file__).parent.parent / f"odyssey_morpheus_{_p}_lexicon.yaml" for _p in ("adjs", "nouns", "verbs")]
    from eee_project import GreekUtils as _GU
    for _y in _odyssey_yamls:
        _GU.ensure_file(_y.name, nb_dir=_y.parent, remote_base=cfg.raw_base)
    ODYSSEY_EXTRA_LEXICONS = [str(_y.resolve()) for _y in _odyssey_yamls]
    return (ODYSSEY_EXTRA_LEXICONS,)


@app.cell(hide_code=True)
def _(eee, lang_sel, mo):
    from pathlib import Path as _Path
    _TITLES = {
        "ru": ("# Одиссея с Гомером", "## День 7 · Odyss. IX.152–180"),
        "en": ("# Odyssey with Homer", "## Day 7 · Odyss. IX.152–180"),
        "el": ("# Οδύσσεια με τον Όμηρο", "## Ημέρα 7 · Odyss. IX.152–180"),
    }
    _h1, _h2 = _TITLES.get(lang_sel.value, _TITLES["ru"])
    _thumb_path = _Path(__file__).parent / "meeting7_vase.jpg"
    _left = mo.vstack([
        mo.md(_h1),
        mo.md(_h2),
    ])
    _img = eee.magnify_image(mo, _thumb_path, raw_base="https://raw.githubusercontent.com/EEE-project/created_with_eee/main/ancient_greek/odyssey/2026_07_27", width=280)
    _right = mo.vstack([_img], align="center")
    mo.hstack([_left, _right], align="start")
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, mo):
    mo.md(f"""
    ---
    {gu.ui_label('poem_section_heading', lang_sel.value)}
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    _EDITION = (
        "<b>Homerus. Odyssea.</b> Ed. M. West. "
        "Bibliotheca Teubneriana, De Gruyter, 2017."
    )
    mo.md(_EDITION)
    return


@app.cell(hide_code=True)
def _(TRANS_DESC: dict, eee, gu, lang_sel, mo, trans_selector):
    _desc_map = {eee.interlinear_translator_key(lang_sel.value): gu.ui_label('interlinear_description', lang_sel.value), **TRANS_DESC}
    mo.md(_desc_map.get(trans_selector.value, ""))
    return


@app.cell(hide_code=True)
def _():
    # The choices on the page: a new language builds the widgets again from these. A plain dict, so a write starts no rerun.
    kept = {"ictus": True, "homer": True, "stanza": None, "direction": "grc_to_tr", "text": {}, "gloss": {}}
    return (kept,)


@app.cell(hide_code=True)
def _(cfg, gu, kept, lang_sel, mo):
    from pathlib import Path as _P
    SHOW_ICTUS = mo.ui.switch(value=kept["ictus"], on_change=lambda value: kept.update(ictus=value))
    SHOW_HOMER = mo.ui.switch(value=kept["homer"], on_change=lambda value: kept.update(homer=value))

    # Shared across all lessons. Fetched via ensure_file, not a bare local
    # read: molab only bundles files that live in the notebook's own directory,
    # so a parent-directory file like this one is missing there unless we
    # download it ourselves (matches the pattern already used for materials PDFs).
    _eee_note_filename = f"eee_note_{lang_sel.value}.md"
    _eee_note_path = gu.ensure_file(
        _eee_note_filename, nb_dir=_P(__file__).parent.parent, remote_base=cfg.raw_base,
    )
    EEE_NOTE = _eee_note_path.read_text(encoding="utf-8") if _eee_note_path else (
        gu.ui_label('eee_note_load_error', lang_sel.value)
    )

    _ICTUS_COLOR_NAME = {"ru": "красным", "en": "red", "el": "κόκκινο"}
    gu.ictus_toggle_panel(SHOW_ICTUS, SHOW_HOMER, EEE_NOTE,
                           ictus_color="#980000",
                           ictus_color_name=_ICTUS_COLOR_NAME.get(lang_sel.value, "красным"),
                           lang=lang_sel.value)
    return EEE_NOTE, SHOW_HOMER, SHOW_ICTUS


@app.cell(hide_code=True)
def _(
    CLICKABLE_FORMS,
    HOMER_WORDS,
    RHYTHM_HTML,
    SHOW_HOMER,
    SHOW_ICTUS,
    STANZAS,
    eee,
    kept,
    mo,
    stanza_selector,
    trans_selector,
):
    _st_map = {s["ref"]: s for s in STANZAS}
    _stanza = _st_map[stanza_selector.value]

    # One translation card per stanza; the blank choice (None) shows none; a tap on a word with a margin note (a link, no star) shows its note in the word panel.
    _tr = trans_selector.value
    text_widget = eee.interactive_text(
        mo,
        lines=_stanza["lines"],
        clickable=CLICKABLE_FORMS,
        homer_words=HOMER_WORDS if SHOW_HOMER.value else set(),
        ictus_html=RHYTHM_HTML,
        show_ictus=SHOW_ICTUS.value,
        wrap=True,
        translation=None if _tr is None else _stanza["translations"].get(_tr, "—").split("\n"),
        notes=_stanza.get("margin_glosses", {}).get(_tr, {}),
        keep=kept["text"],  # the clicked word stays on a new language or translator
    )

    mo.vstack([
        mo.hstack([stanza_selector, trans_selector], justify="start", wrap=True, gap=1.5),
        text_widget,
    ])
    return (text_widget,)


@app.cell(hide_code=True)
def _(QUIZ_WORDS_RAW, build_period_tables, gu, kept, lang_sel, text_widget):
    # Builds the panel and its period dropdown; shows nothing (the sheet cell below does).
    period_tables, period_selector, gloss_panel = gu.render_gloss_selector(
        QUIZ_WORDS_RAW, text_widget.widget.selected_word, build_period_tables, lang=lang_sel.value, keep=kept["gloss"],
    )
    return gloss_panel, period_selector, period_tables


@app.cell(hide_code=True)
def _(gloss_panel, gu, lang_sel, period_selector, period_tables, text_widget):
    # Takes period_selector as a parameter, so a pick in the dropdown reruns only this cell; a tapped margin note (note=) replaces the forms.
    gu.render_gloss_sheet(
        gloss_panel, period_tables, period_selector, lang=lang_sel.value,
        selected_word=text_widget.widget.selected_word, click_seq=text_widget.widget.click_seq,
        note=text_widget.widget.selected_note,
    )
    return


@app.cell(hide_code=True)
def _(EEE_NOTE, gu, lang_sel, mo):
    mo.accordion({gu.ui_label('form_check_accordion_label', lang_sel.value): EEE_NOTE})
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    _TXT = {
        "ru": r"""
    ---
    ## Τμῆσις — «рассечение» глагола предлогом

    В этом отрывке трижды встречается **тмесис** — приставка глагола
    отделена от самого глагола другими словами, как будто это ещё не
    приставка, а самостоятельный предлог (в классическом аттическом
    такое разделение уже практически не встречается, приставка и
    глагол слились в одно слово):

    - **διὰ δὲ τρίχα κοσμηθέντες** (IX.157) — «разделившись на три отряда»: διά отделено
      от κοσμηθέντες словами δὲ τρίχα; вместе это глагол διακοσμέω.
    - **ἀνὰ νηὸς ἔβην** (IX.177) — «взошёл на корабль»: ἀνά отделено
      от ἔβην словом νηός; вместе это ἀνέβην = ἀναβαίνω.
    - **ἀνά τε πρυμνήσια λῦσαι** (IX.178) — «отвязать причальные
      канаты»: ἀνά отделено от λῦσαι словом πρυμνήσια; вместе это
      ἀναλῦσαι = ἀναλύω.

    Во всех трёх случаях предлог сохраняет собственное значение
    («врозь», «вверх», «обратно») и относится ко всей фразе, а не только к
    глаголу — след более раннего, ещё не полностью грамматикализованного
    состояния языка.
    """,
        "en": r"""
    ---
    ## Τμῆσις — "Splitting" a Verb with a Preposition

    This passage contains **tmesis** three times — a verb's prefix is
    separated from the verb itself by other words, as though it
    were still not a prefix but an independent preposition (in
    Classical Attic this kind of separation has almost entirely
    disappeared, the prefix and the verb having merged into a
    single word):

    - **διὰ δὲ τρίχα κοσμηθέντες** (IX.157) — "arranged in three bands": διά is
      separated from κοσμηθέντες by δὲ τρίχα; together this is the verb διακοσμέω.
    - **ἀνὰ νηὸς ἔβην** (IX.177) — "went aboard the ship": ἀνά is
      separated from ἔβην by the word νηός; together this is
      ἀνέβην = ἀναβαίνω.
    - **ἀνά τε πρυμνήσια λῦσαι** (IX.178) — "to cast off the
      mooring ropes": ἀνά is separated from λῦσαι by the word
      πρυμνήσια; together this is ἀναλῦσαι = ἀναλύω.

    In all three cases the preposition retains its own meaning ("apart", "up",
    "back/away") and applies to the whole phrase, not just to the
    verb — a trace of an earlier stage of the language, not yet
    fully grammaticalized.
    """,
        "el": r"""
    ---
    ## Τμῆσις — «Διαχωρισμός» ρήματος με πρόθεση

    Σε αυτό το απόσπασμα εμφανίζεται τρεις φορές η **τμήσις** — η
    πρόθεση ενός ρήματος διαχωρίζεται από το ίδιο το ρήμα με άλλες
    λέξεις, σαν να μην είναι ακόμα πρόθεμα αλλά αυτοτελής πρόθεση
    (στην κλασική αττική αυτός ο διαχωρισμός σχεδόν δεν απαντάται
    πια, το πρόθεμα και το ρήμα έχουν συγχωνευτεί σε μία λέξη):

    - **διὰ δὲ τρίχα κοσμηθέντες** (IX.157) — «χωρισμένοι σε τρεις ομάδες»: το διά
      διαχωρίζεται από το κοσμηθέντες με τις λέξεις δὲ τρίχα· μαζί σχηματίζουν το ρήμα διακοσμέω.
    - **ἀνὰ νηὸς ἔβην** (IX.177) — «ανέβηκα στο πλοίο»: το ἀνά
      διαχωρίζεται από το ἔβην με τη λέξη νηός· μαζί σχηματίζουν
      το ἀνέβην = ἀναβαίνω.
    - **ἀνά τε πρυμνήσια λῦσαι** (IX.178) — «να λύσουν τα πρυμνήσια
      σχοινιά»: το ἀνά διαχωρίζεται από το λῦσαι με τη λέξη
      πρυμνήσια· μαζί σχηματίζουν το ἀναλῦσαι = ἀναλύω.

    Και στις τρεις περιπτώσεις η πρόθεση διατηρεί τη δική της
    σημασία («χωριστά», «προς τα πάνω», «πίσω/ξανά») και αναφέρεται σε
    ολόκληρη τη φράση, όχι μόνο στο ρήμα — ίχνος ενός παλαιότερου,
    ακόμα όχι πλήρως γραμματικοποιημένου σταδίου της γλώσσας.
    """,
    }
    mo.md(_TXT.get(lang_sel.value, _TXT["ru"]))
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    _TXT = {
        "ru": r"""
    ---
    ## Грамматическая памятка

    #### Имперфект δινέω (медиального/пассивного залога)

    `imperf.: [ἐ] + δινέ + вторичные окончания`

    | | Первичные оконч. (акт./мед.-пасс.) | Вторичные оконч. (акт./мед.-пасс.) |
    |---|---|---|
    | 1 ед. | ω / (ο)μαι | (ο)ν / (ο)μην |
    | 2 ед. | εις / (ε)σαι > ῃ | (ε)ς / (ε)σο > ου |
    | 3 ед. | ει / (ε)ται | (ε) / (ε)το |
    | 1 мн. | (ο)μεν / (ο)με(σ)θα | (ο)μεν / (ο)με(σ)θα |
    | 2 мн. | (ε)τε / (ε)σθε | (ε)τε / (ε)σθε |
    | 3 мн. | ουσι / (ο)νται | (ο)ν / (ο)ντο |

    У Гомера во 2 л. ед. ч. мед.-пасс. залога окончания часто остаются неслитными.
    Первичное окончание — **-εαι** (в конъюнктиве **-ηαι**). Вторичное окончание, которое есть и в повелительном
    наклонении, — **-εο** (может стягиваться в **-ευ**).
    Примеры: *κέλεαι* «ты велишь» (IX.274), *εὔχεο* «молись» (повел. накл., IX.412).

    #### Склонение ναῦς/νηῦς — «корабль»

    | | Ед. число | Мн. число |
    |---|---|---|
    | Им. | ναῦς/νηῦς | νῆες |
    | Род. | νηός | νηῶν |
    | Дат. | νηί | νηυσί |
    | Вин. | νῆα | νῆας |

    #### Конструкция Accusativus cum infinitivo (Винительный с инфинитивом)

    **ἐκέλευσα** δ' ἑταίρους αὐτούς τ' **ἀμβαίνειν** (IX.177–178)
    — управляющий глагол + вин. п. (*ἑταίρους* — субъект инфинитива; *αὐτούς* «сами» согласуется с ним) + инфинитив:
    «**Я приказал**, чтобы **товарищи сами взошли**» — по-русски
    переводим придаточным с союзом «чтобы».
    """,
        "en": r"""
    ---
    ## Grammar Notes

    #### Imperfect δινέω (middle/passive voice)

    `imperf.: [ἐ] + δινέ + secondary endings`

    | | Primary endings (act./mid.-pass.) | Secondary endings (act./mid.-pass.) |
    |---|---|---|
    | 1 sg. | ω / (ο)μαι | (ο)ν / (ο)μην |
    | 2 sg. | εις / (ε)σαι > ῃ | (ε)ς / (ε)σο > ου |
    | 3 sg. | ει / (ε)ται | (ε) / (ε)το |
    | 1 pl. | (ο)μεν / (ο)με(σ)θα | (ο)μεν / (ο)με(σ)θα |
    | 2 pl. | (ε)τε / (ε)σθε | (ε)τε / (ε)σθε |
    | 3 pl. | ουσι / (ο)νται | (ο)ν / (ο)ντο |

    In Homer the 2nd person singular middle-passive often keeps its endings uncontracted.
    The primary ending is **-εαι** (subjunctive **-ηαι**). The secondary ending, also found in the imperative,
    is **-εο** (it may contract to **-ευ**).
    Examples: *κέλεαι* "you bid" (IX.274), *εὔχεο* "pray" (imperative, IX.412).

    #### Declension of ναῦς/νηῦς — "ship"

    | | Singular | Plural |
    |---|---|---|
    | Nom. | ναῦς/νηῦς | νῆες |
    | Gen. | νηός | νηῶν |
    | Dat. | νηί | νηυσί |
    | Acc. | νῆα | νῆας |

    #### The Accusativus cum Infinitivo Construction

    **ἐκέλευσα** δ' ἑταίρους αὐτούς τ' **ἀμβαίνειν** (IX.177–178)
    — governing verb + accusative (*ἑταίρους*, the subject of the infinitive; *αὐτούς* "themselves" agrees with it) + infinitive:
    "**I ordered** **the companions themselves to go aboard**" — English
    can use the same construction here (object + infinitive).
    """,
        "el": r"""
    ---
    ## Γραμματική Υπενθύμιση

    #### Παρατατικός δινέω (μέσης/παθητικής φωνής)

    `παρατ.: [ἐ] + δινέ + δευτερεύουσες καταλήξεις`

    | | Πρωτεύουσες καταλήξεις (ενεργ./μέσο-παθ.) | Δευτερεύουσες καταλήξεις (ενεργ./μέσο-παθ.) |
    |---|---|---|
    | 1 εν. | ω / (ο)μαι | (ο)ν / (ο)μην |
    | 2 εν. | εις / (ε)σαι > ῃ | (ε)ς / (ε)σο > ου |
    | 3 εν. | ει / (ε)ται | (ε) / (ε)το |
    | 1 πλ. | (ο)μεν / (ο)με(σ)θα | (ο)μεν / (ο)με(σ)θα |
    | 2 πλ. | (ε)τε / (ε)σθε | (ε)τε / (ε)σθε |
    | 3 πλ. | ουσι / (ο)νται | (ο)ν / (ο)ντο |

    Στον Όμηρο το β' ενικό της μέσης-παθητικής φωνής διατηρεί συχνά ασυναίρετες καταλήξεις.
    Η πρωτεύουσα κατάληξη είναι **-εαι** (στην υποτακτική **-ηαι**). Η δευτερεύουσα κατάληξη, που απαντά και στην
    προστακτική, είναι **-εο** (συναιρείται και σε **-ευ**).
    Παραδείγματα: *κέλεαι* «προστάζεις» (IX.274), *εὔχεο* «προσευχήσου» (προστακτική, IX.412).

    #### Κλίση ναῦς/νηῦς — «πλοίο»

    | | Ενικός | Πληθυντικός |
    |---|---|---|
    | Ονομ. | ναῦς/νηῦς | νῆες |
    | Γεν. | νηός | νηῶν |
    | Δοτ. | νηί | νηυσί |
    | Αιτ. | νῆα | νῆας |

    #### Η σύνταξη Accusativus cum infinitivo (Αιτιατική με απαρέμφατο)

    **ἐκέλευσα** δ' ἑταίρους αὐτούς τ' **ἀμβαίνειν** (IX.177–178)
    — κύριο ρήμα + αιτιατική (*ἑταίρους*, υποκείμενο του απαρεμφάτου· το *αὐτούς* «οι ίδιοι» συμφωνεί με αυτό) + απαρέμφατο:
    «**Διέταξα** να **ανέβουν οι ίδιοι οι σύντροφοι**» — στα
    ελληνικά αποδίδεται με δευτερεύουσα πρόταση με «να».
    """,
    }
    mo.md(_TXT.get(lang_sel.value, _TXT["ru"]))
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, mo):
    mo.md(f"""
    ---
    {gu.ui_label('exercises_section_heading', lang_sel.value)}
    """)
    return


@app.cell(hide_code=True)
def _():
    # Shared per-lesson default: how many items each exercise below draws per
    # session. Change this one value to affect every exercise at once, or
    # override a single exercise by editing its own n=SESSION_SIZE argument.
    SESSION_SIZE = 10
    return (SESSION_SIZE,)


@app.cell(hide_code=True)
def _(gu, lang_sel):
    quiz_renew_btn = gu.make_renew_button(lang=lang_sel.value)
    return (quiz_renew_btn,)


@app.cell(hide_code=True)
def _(QUIZ_WORDS, cv, gu, history, lang_sel, remaining, restore_entry):
    _ = cv()
    answer_radio, next_btn, prev_btn = gu.word_quiz_widgets(
        cv=cv(),
        remaining=remaining(),
        vocab=QUIZ_WORDS,
        restore_entry=restore_entry(),
        history_len=len(history()),
        lang=lang_sel.value,
    )
    return answer_radio, next_btn, prev_btn


@app.cell(hide_code=True)
def _(
    QUIZ_WORDS,
    answer_radio,
    cv,
    future,
    gu,
    history,
    lang_sel,
    next_btn,
    prev_btn,
    quiz_renew_btn,
    remaining,
    restore_entry,
    score,
    set_cv,
    set_future,
    set_history,
    set_remaining,
    set_restore_entry,
    set_score,
):
    gu.word_quiz_form(
        cv, set_cv, remaining, set_remaining,
        score, set_score, restore_entry, set_restore_entry,
        history, set_history, future, set_future,
        answer_radio, next_btn, prev_btn,
        vocab=QUIZ_WORDS,
        title=gu.ui_label('word_find_exercise_heading', lang_sel.value),
        meaning_key='_label',
        form_key='form',
        lang=lang_sel.value,
        renew_btn=quiz_renew_btn,
    )
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, mo):
    mo.md(gu.ui_label('stanza_match_section_heading', lang_sel.value))
    return


@app.cell(hide_code=True)
def _(gu, kept, lang_sel, mo):
    _DIRECTION_OPTS = {
        gu.ui_label('stanza_match_toggle_grc_to_tr', lang_sel.value): "grc_to_tr",
        gu.ui_label('stanza_match_toggle_tr_to_grc', lang_sel.value): "tr_to_grc",
    }
    sm_direction = mo.ui.radio(
        options=_DIRECTION_OPTS,
        value=next(k for k, v in _DIRECTION_OPTS.items() if v == kept["direction"]),
        label=gu.ui_label('stanza_match_direction_label', lang_sel.value),
        inline=True,
        on_change=lambda value: kept.update(direction=value),
    )
    sm_direction
    return (sm_direction,)


@app.cell(hide_code=True)
def _(TRANS_BY_LANG, gu, lang_sel):
    sm_translators = gu.translator_multiselect(TRANS_BY_LANG.get(lang_sel.value, TRANS_BY_LANG["ru"]), lang_sel.value)
    sm_translators
    return (sm_translators,)


@app.cell(hide_code=True)
def _(mo):
    sm_cv, sm_set_cv = mo.state(None)
    sm_score, sm_set_score = mo.state({"correct": 0, "total": 0})
    sm_remaining, sm_set_remaining = mo.state(None)
    sm_history, sm_set_history = mo.state([])
    sm_future, sm_set_future = mo.state([])
    sm_restore_entry, sm_set_restore_entry = mo.state(None)
    return (
        sm_cv,
        sm_future,
        sm_history,
        sm_remaining,
        sm_restore_entry,
        sm_score,
        sm_set_cv,
        sm_set_future,
        sm_set_history,
        sm_set_remaining,
        sm_set_restore_entry,
        sm_set_score,
    )


@app.cell(hide_code=True)
def _(sm_direction, sm_set_cv, sm_set_remaining, sm_translators):
    _ = sm_direction.value
    _ = sm_translators.value
    sm_set_cv(None)
    sm_set_remaining(None)
    return


@app.cell(hide_code=True)
def _(
    SESSION_SIZE,
    STANZAS,
    gu,
    sm_renew_btn,
    sm_set_cv,
    sm_set_future,
    sm_set_history,
    sm_set_remaining,
    sm_set_restore_entry,
    sm_set_score,
):
    SM_STANZAS = gu.sample_session_items(STANZAS, n=SESSION_SIZE)
    gu.reset_quiz_state(sm_renew_btn, sm_set_cv, sm_set_remaining, sm_set_score,
                         sm_set_history, sm_set_future, sm_set_restore_entry)
    return (SM_STANZAS,)


@app.cell(hide_code=True)
def _(gu, lang_sel):
    sm_renew_btn = gu.make_renew_button(lang=lang_sel.value)
    return (sm_renew_btn,)


@app.cell(hide_code=True)
def _(
    SM_STANZAS,
    gu,
    lang_sel,
    sm_cv,
    sm_direction,
    sm_history,
    sm_remaining,
    sm_restore_entry,
    sm_translators,
):
    _ = sm_cv()
    sm_choice_radio, sm_next_btn, sm_prev_btn = gu.stanza_match_widgets(
        cv=sm_cv(),
        remaining=sm_remaining(),
        stanzas=SM_STANZAS,
        direction=sm_direction.value,
        restore_entry=sm_restore_entry(),
        history_len=len(sm_history()),
        lang=lang_sel.value,
        valid_translators=sm_translators.value,
    )
    return sm_choice_radio, sm_next_btn, sm_prev_btn


@app.cell(hide_code=True)
def _(
    SM_STANZAS,
    gu,
    lang_sel,
    sm_choice_radio,
    sm_cv,
    sm_direction,
    sm_future,
    sm_history,
    sm_next_btn,
    sm_prev_btn,
    sm_remaining,
    sm_renew_btn,
    sm_restore_entry,
    sm_score,
    sm_set_cv,
    sm_set_future,
    sm_set_history,
    sm_set_remaining,
    sm_set_restore_entry,
    sm_set_score,
    sm_translators,
):
    gu.stanza_match_form(
        sm_cv, sm_set_cv, sm_remaining, sm_set_remaining,
        sm_score, sm_set_score, sm_restore_entry, sm_set_restore_entry,
        sm_history, sm_set_history, sm_future, sm_set_future,
        sm_choice_radio, sm_next_btn, sm_prev_btn,
        stanzas=SM_STANZAS,
        direction=sm_direction.value,
        lang=lang_sel.value,
        renew_btn=sm_renew_btn,
        valid_translators=sm_translators.value,
        translator_choice=True,
    )
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, mo):
    mo.md(gu.ui_label('presence_exercise_heading', lang_sel.value))
    return


@app.cell(hide_code=True)
def _(QUIZ_WORDS_RAW, STANZAS, TRANS_BY_LANG, cfg, eee, gu, lang_sel):
    from pathlib import Path as _P

    _interlinear_keys = {eee.interlinear_translator_key(_l) for _l in ("ru", "en", "el")}
    LITERARY_TRANSLATORS = [
        t for t in TRANS_BY_LANG.get(lang_sel.value, TRANS_BY_LANG["ru"])
        if t not in _interlinear_keys
    ]
    _tp_vocab = [w for w in QUIZ_WORDS_RAW if w.get("pos") in eee.TRANSLATION_PRESENCE_CONTENT_POS]
    # Same-directory file, but the WASM export doesn't bundle it -- needs ensure_file like the vocab TSV above.
    _tp_path = gu.ensure_file(
        "translation_presence.tsv", nb_dir=_P(__file__).parent, remote_base=cfg.nb_remote("2026_07_27"),
    )
    gu.sync_translation_presence_tsv(_tp_vocab, LITERARY_TRANSLATORS, STANZAS, _tp_path)
    TP_ALL = gu.build_translation_presence_items(
        gu.read_translation_presence_tsv(_tp_path), QUIZ_WORDS_RAW, STANZAS,
        valid_translators=LITERARY_TRANSLATORS,
    )
    return LITERARY_TRANSLATORS, TP_ALL


@app.cell(hide_code=True)
def _(LITERARY_TRANSLATORS, TP_ALL, gu, lang_sel):
    # only the translators that have a judged word to ask about
    tp_translators = gu.translator_multiselect(
        [t for t in LITERARY_TRANSLATORS if any(it["translator"] == t for it in TP_ALL)], lang_sel.value,
    )
    tp_translators
    return (tp_translators,)


@app.cell(hide_code=True)
def _(
    SESSION_SIZE,
    TP_ALL,
    gu,
    tp_renew_btn,
    tp_set_cv,
    tp_set_future,
    tp_set_history,
    tp_set_remaining,
    tp_set_restore_entry,
    tp_set_score,
    tp_translators,
):
    TP_ITEMS = gu.balance_presence_items(
        [it for it in TP_ALL if it["translator"] in set(tp_translators.value)], n=SESSION_SIZE, by_translator=True,
    )
    gu.reset_quiz_state(tp_renew_btn, tp_set_cv, tp_set_remaining, tp_set_score,
                         tp_set_history, tp_set_future, tp_set_restore_entry)
    return (TP_ITEMS,)


@app.cell(hide_code=True)
def _(mo):
    tp_cv, tp_set_cv = mo.state(None)
    tp_score, tp_set_score = mo.state({"correct": 0, "total": 0})
    tp_remaining, tp_set_remaining = mo.state(None)
    tp_history, tp_set_history = mo.state([])
    tp_future, tp_set_future = mo.state([])
    tp_restore_entry, tp_set_restore_entry = mo.state(None)
    return (
        tp_cv,
        tp_future,
        tp_history,
        tp_remaining,
        tp_restore_entry,
        tp_score,
        tp_set_cv,
        tp_set_future,
        tp_set_history,
        tp_set_remaining,
        tp_set_restore_entry,
        tp_set_score,
    )


@app.cell(hide_code=True)
def _(gu, lang_sel):
    tp_renew_btn = gu.make_renew_button(lang=lang_sel.value)
    return (tp_renew_btn,)


@app.cell(hide_code=True)
def _(TP_ITEMS, gu, lang_sel, tp_cv, tp_history, tp_remaining, tp_restore_entry):
    _ = tp_cv()
    tp_choice_radio, tp_next_btn, tp_prev_btn, tp_source_switch = gu.translation_presence_widgets(
        cv=tp_cv(),
        remaining=tp_remaining(),
        items=TP_ITEMS,
        restore_entry=tp_restore_entry(),
        history_len=len(tp_history()),
        lang=lang_sel.value,
    )
    return tp_choice_radio, tp_next_btn, tp_prev_btn, tp_source_switch


@app.cell(hide_code=True)
def _(
    TP_ITEMS,
    gu,
    lang_sel,
    tp_choice_radio,
    tp_cv,
    tp_future,
    tp_history,
    tp_next_btn,
    tp_prev_btn,
    tp_remaining,
    tp_renew_btn,
    tp_restore_entry,
    tp_score,
    tp_set_cv,
    tp_set_future,
    tp_set_history,
    tp_set_remaining,
    tp_set_restore_entry,
    tp_set_score,
    tp_source_switch,
    tp_translators,
):
    gu.translation_presence_form(
        tp_cv, tp_set_cv, tp_remaining, tp_set_remaining,
        tp_score, tp_set_score, tp_restore_entry, tp_set_restore_entry,
        tp_history, tp_set_history, tp_future, tp_set_future,
        tp_choice_radio, tp_next_btn, tp_prev_btn, tp_source_switch,
        items=TP_ITEMS,
        lang=lang_sel.value,
        renew_btn=tp_renew_btn,
        valid_translators=tp_translators.value,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    cv, set_cv = mo.state(None)
    score, set_score = mo.state({"correct": 0, "total": 0})
    remaining, set_remaining = mo.state(None)
    history, set_history = mo.state([])
    future, set_future = mo.state([])
    restore_entry, set_restore_entry = mo.state(None)
    return (
        cv,
        future,
        history,
        remaining,
        restore_entry,
        score,
        set_cv,
        set_future,
        set_history,
        set_remaining,
        set_restore_entry,
        set_score,
    )


@app.cell(hide_code=True)
def _(STANZAS, gu, kept, lang_sel, mo):
    _refs = [s["ref"] for s in STANZAS]
    stanza_selector = mo.ui.dropdown(
        options=_refs,
        value=kept["stanza"] if kept["stanza"] in _refs else _refs[0],
        label=gu.ui_label('stanza_label', lang_sel.value),
        on_change=lambda ref: kept.update(stanza=ref),
    )
    return (stanza_selector,)


@app.cell(hide_code=True)
def _(eee, gu, lang_sel, mo):
    TRANS_BY_LANG = {
        # Each language's own interlinear crib is a "## interlinear_{lang}"
        # section inside that language's translations_{lang}.md (KB naming
        # convention -- confirmed against greek-knowledge-eee's actual file
        # headers, not the old pre-port local translations_ru.md, which used
        # "подстрочник" instead). eee.interlinear_translator_key derives the
        # per-language key from this same convention -- see the
        # STANZAS-building cell.
        "ru": [eee.interlinear_translator_key("ru"), "Жуковский", "Вересаев"],
        "en": ["Pope", "Murray", eee.interlinear_translator_key("en")],
        "el": ["Πολυλάς", "Σπανούδης", eee.interlinear_translator_key("el")],
    }
    _DEFAULT_BY_LANG = {"ru": "Жуковский", "en": "Pope", "el": "Πολυλάς"}
    # Only one interlinear variant is ever relevant for the current language,
    # so it's looked up dynamically rather than listed as three static
    # entries -- all three would render the same gu.ui_label(...) text for
    # a given lang_sel.value and silently collide as dict keys otherwise.
    _ALL_OPTIONS = {
        gu.ui_label('interlinear_label', lang_sel.value): eee.interlinear_translator_key(lang_sel.value),
        "Жуковский (1849)":    "Жуковский",
        "Вересаев (1953)":     "Вересаев",
        "Pope (1725)":          "Pope",
        "Murray (1919)":        "Murray",
        "Πολυλάς (1875/1877)":  "Πολυλάς",
        "Σπανούδης (2020, κυπριακή διάλεκτος)": "Σπανούδης",
    }
    _valid = TRANS_BY_LANG.get(lang_sel.value, TRANS_BY_LANG["ru"])
    _opts = {k: v for k, v in _ALL_OPTIONS.items() if v in _valid}
    _default_v = _DEFAULT_BY_LANG.get(lang_sel.value, "Жуковский")
    _default_k = next((k for k, v in _opts.items() if v == _default_v), list(_opts.keys())[0])
    trans_selector = mo.ui.dropdown(
        options=_opts,
        value=_default_k,
        allow_select_none=True,  # the blank choice (value None) hides the translation
        label=gu.ui_label('trans_selector_label', lang_sel.value),
    )
    return TRANS_BY_LANG, trans_selector


@app.cell(hide_code=True)
async def _(cfg, eee):
    from pathlib import Path as _P
    from eee_project import GreekUtils as _GU

    _root = _P(__file__).parent
    _session_remote = cfg.nb_remote("2026_07_27")
    _fetched = await _GU.ensure_files(
        "greek.md", "ictus.html",
        nb_dir=_root, remote_base=_session_remote,
    )
    _greek_md = _fetched["greek.md"]
    _ictus_html = _fetched["ictus.html"]

    _gke_remote = "https://codeberg.org/EEE-project/greek-knowledge-eee/raw/branch/main/texts/odyssey"
    _trans_fetched = await _GU.ensure_files(
        "translations_ru.md", "translations_en.md", "translations_el.md",
        nb_dir=_root, remote_base=_gke_remote,
    )
    if _greek_md is None or _ictus_html is None or any(v is None for v in _trans_fetched.values()):
        raise FileNotFoundError(
            "greek.md/ictus.html/translations_{ru,en,el}.md: one or more "
            "required session files could not be fetched (see ensure_file "
            "diagnostics above)"
        )
    _greek = eee.parse_stanza_text(_greek_md.read_text(encoding="utf-8"), ref_prefix="### Odyss. ")

    _translations: dict = {}
    TRANS_DESC: dict = {}
    for _fname in ("translations_ru.md", "translations_en.md", "translations_el.md"):
        _tr, _desc = eee.parse_stanza_translations(
            _trans_fetched[_fname].read_text(encoding="utf-8"), ref_prefix="### Odyss. "
        )
        _translations.update(_tr)
        TRANS_DESC.update(_desc)

    # The "<!-- gloss: ... -->" margin-note lines after a verse are comments: read them here, before the strip below.
    def _margin_glosses(raw):
        """{index of the shown line a note follows: [(word, meaning), ...]} from one stanza's raw text."""
        notes, shown = {}, 0
        for L in raw.splitlines():
            s = L.strip()
            if s.startswith("<!-- gloss:") and s.endswith("-->"):
                for part in s[len("<!-- gloss:"):-len("-->")].split(" · "):
                    word, _, meaning = part.partition(" — ")
                    if shown and meaning.strip():
                        notes.setdefault(shown - 1, []).append((word.strip(), meaning.strip()))
            elif not (s.startswith("<!--") and s.endswith("-->")):
                shown += 1
        return notes

    _raw_translations = _translations

    def _stanza_glosses(ref):
        found = {}
        for tr, d in _raw_translations.items():
            notes = _margin_glosses(eee.find_stanza_translation(ref, d, allow_coarse_fallback=not tr.startswith("interlinear_")))
            if notes:
                found[tr] = notes
        return found

    # Strip any <!-- ... --> annotation (e.g. an interlinear translator's
    # own echoed Greek source line) from every translator's stanza text --
    # a no-op for translators without one.
    _translations = {
        tr: {ref: eee.strip_comment_lines(txt) for ref, txt in d.items()}
        for tr, d in _translations.items()
    }

    STANZAS = [
        {
            "ref": ref,
            "lines": lines,
            # find_stanza_translation, not a bare d.get(ref, "—"): Pope and
            # Murray are transcribed against coarser "equivalent passage"
            # spans than this course's own per-lesson stanza split from
            # IX.39 onward (Πολυλάς stays fine-grained). interlinear_{en,el}
            # were ALSO coarser here until greek-knowledge-eee's KB was
            # re-split to match every lesson (like interlinear_ru already
            # did) -- allow_coarse_fallback=False is kept for interlinear
            # keys as a safety net: a coarse match there would mean extra
            # lines from a neighboring stanza, not a genuine equivalent
            # passage -- see eee-project's own find_stanza_translation
            # docstring.
            "translations": {
                tr: eee.find_stanza_translation(ref, d, allow_coarse_fallback=not tr.startswith("interlinear_"))
                for tr, d in _translations.items()
            },
            # {translator: {shown line index: [(word, meaning), ...]}}, only for translators that have notes
            "margin_glosses": _stanza_glosses(ref),
        }
        for ref, lines in _greek.items()
    ]

    # ictus (rhythm) markup: one marked-up line per plain line, in the same
    # reading order as greek.md -- zipped by position, not re-keyed, so a plain
    # line's own accents/punctuation never need to match the markup exactly.
    _ictus_lines = _ictus_html.read_text(encoding="utf-8").splitlines()
    _all_plain_lines = [line for lines in _greek.values() for line in lines]
    RHYTHM_HTML = dict(zip(_all_plain_lines, _ictus_lines))
    return RHYTHM_HTML, STANZAS, TRANS_DESC


@app.cell(hide_code=True)
def _(ag_backend, cfg, eee, grc_lexicons, gu, lang_sel):
    from pathlib import Path

    _vocab_filename = f"vocab_IX_152-180_{lang_sel.value}.tsv"
    QUIZ_WORDS_RAW = gu.resolve_word_grammar(
        gu.load_inflected_vocab_tsv(_vocab_filename, nb_dir=Path(__file__).parent, remote_base=cfg.nb_remote("2026_07_27")),
        ag_backend, lang_sel.value
    )

    def _lexicon_tag(w):
        sources = eee.grc_lexicon_sources(w, lexicons=grc_lexicons)
        if not sources:
            return ""
        lexicons = ", ".join(f'"{s}"' for s in sources)
        return f"ancient-greek[{lexicons}]"

    for _w in QUIZ_WORDS_RAW:
        _tag = _lexicon_tag(_w)
        if _tag:
            _w["lexicon_tag"] = _tag
    return (QUIZ_WORDS_RAW,)


@app.cell(hide_code=True)
def _(
    QUIZ_WORDS_RAW,
    SESSION_SIZE,
    build_paradigm_table,
    eee,
    grc_lexicons,
    gu,
    quiz_renew_btn,
    set_cv,
    set_future,
    set_history,
    set_remaining,
    set_restore_entry,
    set_score,
):
    QUIZ_WORDS = gu.sample_session_items(eee.filter_grc_quiz_words(
        QUIZ_WORDS_RAW, "none",
        build_paradigm_table=build_paradigm_table, lexicons=grc_lexicons,
    ), n=SESSION_SIZE)

    eee.add_labels(QUIZ_WORDS)

    gu.reset_quiz_state(quiz_renew_btn, set_cv, set_remaining, set_score,
                         set_history, set_future, set_restore_entry)
    return (QUIZ_WORDS,)


@app.cell(hide_code=True)
def _(QUIZ_WORDS_RAW, build_paradigm_table, eee, grc_lexicons):
    CLICKABLE_FORMS = eee.grc_coverage_words(
        QUIZ_WORDS_RAW, "none",
        build_paradigm_table=build_paradigm_table, lexicons=grc_lexicons,
    )
    # words whose exact attested surface form is confirmed by the Homeric
    # corpus lexicon specifically -- highlighted (background) in the clickable
    # text so a reader can tell "Homer himself confirms this form" apart from
    # "some later-period lexicon in the combined engine reaches it".
    HOMER_WORDS = eee.grc_coverage_words(
        QUIZ_WORDS_RAW, "homer",
        build_paradigm_table=build_paradigm_table, lexicons=grc_lexicons,
    )
    return CLICKABLE_FORMS, HOMER_WORDS


@app.cell(hide_code=True)
def _(ag_backend, eee, grc_lexicons, lang_sel, mg, um_backend):
    build_paradigm_table = eee.build_grc_paradigm_table(ag_backend, um_backend, lang=lang_sel.value)
    build_period_tables = eee.build_grc_period_tables(
        ag_backend, um_backend,
        lexicons=grc_lexicons,
        el_backend=mg,
        require_lexicon="homer",
        lang=lang_sel.value,
    )
    return build_period_tables, build_paradigm_table


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(ODYSSEY_EXTRA_LEXICONS, mo):
    import sys as _sys
    import pathlib as _pl
    for _pth in _pl.Path(_sys.prefix).glob("lib/python*/site-packages/_editable_impl_*.pth"):
        _src = _pth.read_text().strip()
        if _src not in _sys.path:
            _sys.path.insert(0, _src)

    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from unimorph_backend_eee import UniMorphBackend
    from modern_greek_backend_eee import ModernGreekBackend

    # union recognizer for coverage + quiz — all diachronic rungs, incl. Classical Attic (pratt + ltrg + lsj)
    ag_backend = AncientGreekBackend.for_period("epic", "attic", "hellenistic_koine", "roman_koine", extra_lexicons=ODYSSEY_EXTRA_LEXICONS)
    # odyssey_morpheus is Epic-register, Odyssey-course-vocabulary-specific --
    # merged alongside homer (same register), not lsj/byzantine (Attic/Koine).
    ag_homer = AncientGreekBackend.for_period("epic", extra_lexicons=ODYSSEY_EXTRA_LEXICONS)
    ag_lsj = AncientGreekBackend.for_period("attic")
    ag_lxx = AncientGreekBackend.for_period("hellenistic_koine")
    ag_morphgnt = AncientGreekBackend.for_period("roman_koine")
    # byzantine is a sparse exceptions layer, not a standalone engine -- merge
    # onto the same Koine/Attic base the other rungs use so it inherits their
    # lemma coverage and only overrides the specific cells it documents.
    ag_byzantine = AncientGreekBackend.for_period("byzantine")
    grc_lexicons = {"homer": ag_homer, "lsj": ag_lsj, "lxx": ag_lxx, "morphgnt": ag_morphgnt, "byzantine": ag_byzantine}
    um_backend = UniMorphBackend(language="grc")
    mg = ModernGreekBackend()   # Modern-Greek rung of the diachronic dropdown
    eee.register_backend("grc", ag_backend, backend="ancient-greek")
    eee.register_backend("grc", ag_homer, backend="ag-homer")
    eee.register_backend("grc", um_backend, backend="unimorph")
    eee.set_chain("grc", ["ancient-greek", "unimorph"])
    gu = eee.GreekUtils(mo_module=mo)
    return ag_backend, eee, grc_lexicons, gu, mg, um_backend


@app.cell(hide_code=True)
def _(cfg, gu):
    from pathlib import Path as _P
    NB_DIR = _P(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_07_27")
    for _f in (
        'Od_IX_152-180.pdf',
        'Od_IX_152-180_vocabula.pdf',
    ):
        gu.ensure_file(_f, nb_dir=NB_DIR, remote_base=NB_REMOTE)

    # Set True to underline words known to eee in the poem text (coverage view)
    return (NB_REMOTE,)


@app.cell(hide_code=True)
def _(NB_REMOTE, gu, lang_sel, mo):
    _txt = (
        f"{gu.ui_label('lesson_materials_label', lang_sel.value)} "
        f"[Od_IX_152-180.pdf]({NB_REMOTE}/Od_IX_152-180.pdf) · "
        f"[Od_IX_152-180_vocabula.pdf]({NB_REMOTE}/Od_IX_152-180_vocabula.pdf)"
    )
    mo.md(_txt)
    return


@app.cell(hide_code=True)
def _(cfg, lang_sel, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_07_27/")
    eee_footer(mo, lang=lang_sel.value, prev_url=_prev_url, next_url=_next_url, same_window=True)
    return


@app.cell(hide_code=True)
def _(mo):
    from eee_project import language_bridge
    # own cell, undisplayed: a cell that also displays/uses this would
    # rerun (and reset the bridge) on every dependent re-render
    bridge = language_bridge(mo)
    return (bridge,)


@app.cell(hide_code=True)
def _(bridge, mo):
    from eee_project import language_selector
    # takes `bridge` as a parameter (not just via closure) so marimo
    # reruns this cell -- rebuilding the dropdown with the persisted
    # language -- the moment the browser's async localStorage read lands
    lang_sel = language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
