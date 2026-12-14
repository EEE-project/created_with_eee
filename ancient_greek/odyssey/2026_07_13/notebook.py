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
app = marimo.App(width="medium", app_title="Odyssey with Homer — Day 5: Odyssey IX.105–129")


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
               page_titles=cfg.page_titles(_TITLES, "2026_07_13/"), ga_config=cfg.ga_config(), same_window=True)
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
        "ru": ("# Одиссея с Гомером", "## День 5 · Odyss. IX.105–129"),
        "en": ("# Odyssey with Homer", "## Day 5 · Odyss. IX.105–129"),
        "el": ("# Οδύσσεια με τον Όμηρο", "## Ημέρα 5 · Odyss. IX.105–129"),
    }
    _h1, _h2 = _TITLES.get(lang_sel.value, _TITLES["ru"])
    _thumb_path = _Path(__file__).parent / "cyclope_and_elephants_skull.jpg"
    _left = mo.vstack([
        mo.md(_h1),
        mo.md(_h2),
    ])
    _img = eee.magnify_image(mo, _thumb_path, raw_base="https://raw.githubusercontent.com/EEE-project/created_with_eee/main/ancient_greek/odyssey/2026_07_13", width=280)
    _CAP = {
        "ru": (
            "Одна из гипотез геомифологии: крупная носовая полость в центре черепа "
            "карликового слона (<i>Palaeoloxodon falconeri</i>, плейстоцен) могла "
            "восприниматься древними как единственная гигантская глазница. Его "
            "ископаемые находили в пещерах Сицилии и Мальты — там же, где античные "
            "авторы селили циклопов."
        ),
        "en": (
            "One geomythology hypothesis: the large nasal cavity in the center of a "
            "dwarf elephant's skull (<i>Palaeoloxodon falconeri</i>, Pleistocene) may "
            "have looked to ancient observers like a single giant eye socket. Its "
            "fossils were found in caves on Sicily and Malta -- the same places where "
            "ancient authors placed the Cyclopes."
        ),
        "el": (
            "Μία υπόθεση γεωμυθολογίας: η μεγάλη ρινική κοιλότητα στο κέντρο του "
            "κρανίου ενός νάνου ελέφαντα (<i>Palaeoloxodon falconeri</i>, "
            "Πλειστόκαινο) μπορεί να φαινόταν στους αρχαίους σαν μια μοναδική "
            "γιγάντια κόγχη ματιού. Τα απολιθώματά του βρέθηκαν σε σπηλιές της "
            "Σικελίας και της Μάλτας -- τα ίδια μέρη όπου οι αρχαίοι συγγραφείς "
            "τοποθετούσαν τους Κύκλωπες."
        ),
    }
    _cap = mo.md(
            "<div style='font-size:.8em;color:#6b7280;color:light-dark(#6b7280,#9ca3af);text-align:center'>"
            + _CAP.get(lang_sel.value, _CAP["ru"]) + "</div>"
        )

    _right = mo.vstack([_img, _cap], align="center")
    mo.hstack([_left, _right], align="start")
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, mo):
    mo.md(gu.ui_label('poem_section_heading', lang_sel.value))
    return


@app.cell(hide_code=True)
def _(mo):
    _EDITION = (
        "<b>Homeri Odyssea.</b> Ed. P. von der Mühll. "
        "Basel: Helbing & Lichtenhahn, 1962."
    )
    mo.md(_EDITION)
    return


@app.cell(hide_code=True)
def _(TRANS_DESC, eee, gu, lang_sel, mo, trans_selector):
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
    ## Золотой век

    ### χρύσεον γένος — Гесиод (VIII–VII вв. до н.э.)

    Древнейшее из известных описаний — у Гесиода, «Труды и дни» (109–119). Он
    называет этих людей, современников Крона, **χρύσεον γένος** — «золотой
    род/поколение» (*γένος* — «род, поколение, племя», не время как таковое:
    у Гесиода это именно смена *родов* людей, а не «веков» в строгом смысле).
    Они не знают ни труда, ни старости; землю кормит сама (пер. В. В. Вересаева):

    > **Χρύσεον μὲν πρώτιστα γένος μερόπων ἀνθρώπων
    > ἀθάνατοι ποίησαν...**
    > Создали прежде всего поколенье людей золотое
    > Вечноживущие боги...

    > **ὥστε θεοὶ δ᾽ ἔζωον ἀκηδέα θυμὸν ἔχοντες
    > νόσφιν ἄτερ τε πόνων καὶ ὀιζύος·**
    > Жили те люди, как боги, с спокойной и ясной душою,
    > Горя не зная, не зная трудов.

    > **καρπὸν δ᾽ ἔφερε ζείδωρος ἄρουρα
    > αὐτομάτη πολλόν τε καὶ ἄφθονον·**
    > Большой урожай и обильный
    > Сами давали собой хлебодарные земли.

    ### aurea aetas — Овидий (I в. до н.э. — I в. н.э.)

    Спустя примерно семь веков Овидий в «Метаморфозах» (I.89–112)
    называет ту же эпоху **aurea aetas** — «золотой век» в привычном
    нам смысле (*aetas* — «век, эпоха, время жизни»). Ещё раньше Вергилий писал о
    «золотых веках», *aurea saecula* («Энеида», VIII.324–325). Само словосочетание
    «золотой век» ближе к этим латинским формулировкам, чем к
    греческому *γένος* Гесиода, хотя сюжет — гесиодовский. Пер. С. В. Шервинского:

    > **Aurea prima sata est aetas, quae vindice nullo,
    > sponte sua, sine lege fidem rectumque colebat.**
    > Первым век золотой народился, не знавший возмездий,
    > Сам соблюдавший всегда, без законов, и правду и верность.

    > **nullaque mortales praeter sua litora norant;**
    > Смертные, кроме родных, никаких побережий не знали.

    > **ipsa quoque inmunis rastroque intacta nec ullis
    > saucia vomeribus per se dabat omnia tellus,**
    > Также, от дани вольна, не тронута острой мотыгой,
    > Плугом не ранена, всё земля им сама приносила.

    ### У Гомера

    Гомеровские киклопы живут той же спонтанной щедростью земли (IX.109:
    *τά γ᾽ ἄσπαρτα καὶ ἀνήροτα πάντα φύονται* — «всё растёт несеяное и
    непаханое само»), без сева и пахоты (IX.106–111) — но без богов рядом и
    без общины: ни собраний, ни законов, ни судов, ни кораблей; каждый правит
    один, «друг до друга им дела нет» (IX.112–115). Тот же образ
    доцивилизационного изобилия — но с разным знаком: не идиллия, а дикость.
    """,
        "en": r"""
    ---
    ## The Golden Age

    ### χρύσεον γένος — Hesiod (8th–7th c. BC)

    The oldest known description is in Hesiod's *Works and Days* (109–119). He
    calls these people, contemporaries of Cronus, **χρύσεον γένος** — the
    "golden race/generation" (*γένος* — "race, generation, tribe," not time as
    such: for Hesiod this is specifically a succession of *generations* of
    people, not "ages" in the strict sense). They know neither toil nor old
    age; the earth feeds them on its own (literal rendering):

    > **Χρύσεον μὲν πρώτιστα γένος μερόπων ἀνθρώπων
    > ἀθάνατοι ποίησαν...**
    > First of all the immortals made a golden race
    > of mortal people...

    > **ὥστε θεοὶ δ᾽ ἔζωον ἀκηδέα θυμὸν ἔχοντες
    > νόσφιν ἄτερ τε πόνων καὶ ὀιζύος·**
    > They lived like gods, with a carefree heart,
    > far removed from toil and misery.

    > **καρπὸν δ᾽ ἔφερε ζείδωρος ἄρουρα
    > αὐτομάτη πολλόν τε καὶ ἄφθονον·**
    > And the grain-giving earth bore fruit
    > of its own accord, abundant and unstinted.

    ### aurea aetas — Ovid (1st c. BC – 1st c. AD)

    Some seven centuries later, Ovid in the *Metamorphoses* (I.89–112)
    calls that same era **aurea aetas** — "the golden
    age" in the sense we now use (*aetas* — "age, era, lifetime"). Virgil had
    already written of "golden ages", *aurea saecula* (*Aeneid* VIII.324–325). The phrase
    "golden age" itself is closer to these Latin formulations than to
    Hesiod's Greek *γένος*, even though the story is Hesiod's. Literal
    rendering:

    > **Aurea prima sata est aetas, quae vindice nullo,
    > sponte sua, sine lege fidem rectumque colebat.**
    > First came the golden age, which, with no one to avenge it
    > and no law, of its own accord kept faith and did what was right.

    > **nullaque mortales praeter sua litora norant;**
    > And mortals knew no coastlines but their own.

    > **ipsa quoque inmunis rastroque intacta nec ullis
    > saucia vomeribus per se dabat omnia tellus,**
    > The earth itself, too, untaxed and untouched by the hoe,
    > unwounded by any plowshare, gave everything of its own accord,

    ### In Homer

    Homer's Cyclopes live by that same spontaneous bounty of the earth
    (IX.109: *τά γ᾽ ἄσπαρτα καὶ ἀνήροτα πάντα φύονται* — "everything grows
    unsown and unplowed, of itself"), with no sowing or plowing (IX.106–111)
    — but with no gods nearby and no community: no assemblies, no laws, no
    courts, no ships; each one rules alone, "each cares nothing for the
    others" (IX.112–115). The same image of pre-civilized abundance — but
    with the opposite sign: not an idyll, but savagery.
    """,
        "el": r"""
    ---
    ## Η Χρυσή Εποχή

    ### χρύσεον γένος — Ησίοδος (8ος–7ος αι. π.Χ.)

    Η παλαιότερη γνωστή περιγραφή βρίσκεται στον Ησίοδο, «Έργα και Ημέραι»
    (109–119). Ονομάζει αυτούς τους ανθρώπους, συγχρόνους του Κρόνου,
    **χρύσεον γένος** — «χρυσό γένος/γενιά» (*γένος* — «γένος, γενιά, φυλή»,
    όχι χρόνος καθαυτός: για τον Ησίοδο πρόκειται ακριβώς για διαδοχή
    *γενών* ανθρώπων, όχι «εποχών» με την αυστηρή έννοια). Δεν γνωρίζουν
    ούτε κόπο ούτε γήρας· η γη τους τρέφει μόνη της (κατά λέξη απόδοση):

    > **Χρύσεον μὲν πρώτιστα γένος μερόπων ἀνθρώπων
    > ἀθάνατοι ποίησαν...**
    > Πρώτα-πρώτα οι αθάνατοι δημιούργησαν χρυσό γένος
    > θνητών ανθρώπων...

    > **ὥστε θεοὶ δ᾽ ἔζωον ἀκηδέα θυμὸν ἔχοντες
    > νόσφιν ἄτερ τε πόνων καὶ ὀιζύος·**
    > Ζούσαν σαν θεοί, με ανέμελη ψυχή,
    > μακριά και απαλλαγμένοι από κόπους και δυστυχία.

    > **καρπὸν δ᾽ ἔφερε ζείδωρος ἄρουρα
    > αὐτομάτη πολλόν τε καὶ ἄφθονον·**
    > Και η καρποφόρα γη έδινε καρπό
    > από μόνη της, άφθονο και απλόχερο.

    ### aurea aetas — Οβίδιος (1ος αι. π.Χ. — 1ος αι. μ.Χ.)

    Περίπου επτά αιώνες αργότερα, ο Οβίδιος στις «Μεταμορφώσεις» (I.89–112)
    ονομάζει την ίδια εποχή **aurea aetas** —
    «χρυσή εποχή» με την έννοια που τη χρησιμοποιούμε σήμερα (*aetas* —
    «εποχή, ηλικία, διάρκεια ζωής»). Νωρίτερα ο Βιργίλιος είχε γράψει για
    «χρυσούς αιώνες», *aurea saecula* («Αινειάδα», VIII.324–325). Η ίδια η έκφραση «χρυσή εποχή»
    είναι πιο κοντά σε αυτές τις λατινικές διατυπώσεις παρά στο ελληνικό
    *γένος* του Ησιόδου, αν και η αφήγηση είναι ησιόδεια. Κατά λέξη απόδοση:

    > **Aurea prima sata est aetas, quae vindice nullo,
    > sponte sua, sine lege fidem rectumque colebat.**
    > Πρώτη γεννήθηκε η χρυσή εποχή, που χωρίς τιμωρό,
    > από μόνη της, χωρίς νόμο, τηρούσε την πίστη και το δίκαιο.

    > **nullaque mortales praeter sua litora norant;**
    > Και οι θνητοί δεν γνώριζαν άλλες ακτές εκτός από τις δικές τους.

    > **ipsa quoque inmunis rastroque intacta nec ullis
    > saucia vomeribus per se dabat omnia tellus,**
    > Η ίδια η γη, ανέγγιχτη από τσάπα, χωρίς φόρους,
    > απλήγωτη από κανένα υνί, τα έδινε όλα μόνη της,

    ### Στον Όμηρο

    Οι κύκλωπες του Ομήρου ζουν με την ίδια αυθόρμητη γενναιοδωρία της γης
    (IX.109: *τά γ᾽ ἄσπαρτα καὶ ἀνήροτα πάντα φύονται* — «όλα φυτρώνουν
    ασπόρευτα και ανόργωτα μόνα τους»), χωρίς σπορά και όργωμα (IX.106–111)
    — αλλά χωρίς θεούς κοντά τους και χωρίς κοινότητα: ούτε συνελεύσεις,
    ούτε νόμους, ούτε δικαστήρια, ούτε πλοία· ο καθένας κυβερνά μόνος του,
    «ο ένας δεν νοιάζεται καθόλου για τον άλλον» (IX.112–115). Η ίδια
    εικόνα προπολιτισμικής αφθονίας — αλλά με αντίθετο πρόσημο: όχι
    ειδύλλιο, αλλά αγριότητα.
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
        "translation_presence.tsv", nb_dir=_P(__file__).parent, remote_base=cfg.nb_remote("2026_07_13"),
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
    _session_remote = cfg.nb_remote("2026_07_13")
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
            # find_stanza_translation, not a bare d.get(ref, "—"): Pope is
            # transcribed against coarser "equivalent passage" spans than
            # this course's own per-lesson stanza split (Murray/Πολυλάς/
            # interlinear_{ru,en,el} all stay fine-grained here, matching
            # every lesson's own greek.md, since greek-knowledge-eee's KB
            # was re-split 2026-09-28 to fix exactly this mismatch for the
            # interlinear cribs) -- allow_coarse_fallback=False for
            # interlinear keys is kept as a safety net regardless: a coarse
            # match there would mean extra lines from a neighboring stanza,
            # not a genuine equivalent passage -- see eee-project's own
            # find_stanza_translation docstring.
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
def _(
    ag_backend,
    cfg,
    eee,
    grc_lexicons,
    gu,
    lang_sel,
):
    from pathlib import Path

    _vocab_filename = f"vocab_IX_105-129_{lang_sel.value}.tsv"
    QUIZ_WORDS_RAW = gu.resolve_word_grammar(
        gu.load_inflected_vocab_tsv(_vocab_filename, nb_dir=Path(__file__).parent, remote_base=cfg.nb_remote("2026_07_13")),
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
    return (
        ag_backend,
        ag_byzantine,
        ag_homer,
        ag_lsj,
        ag_lxx,
        ag_morphgnt,
        eee,
        grc_lexicons,
        gu,
        mg,
        um_backend,
    )


@app.cell(hide_code=True)
def _(cfg, gu):
    from pathlib import Path as _P
    NB_DIR = _P(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_07_13")
    for _f in (
        'Od_IX_105-129.pdf',
        'Od_IX_105-129_vocabula.pdf',
    ):
        gu.ensure_file(_f, nb_dir=NB_DIR, remote_base=NB_REMOTE)

    # Set True to underline words known to eee in the poem text (coverage view)
    return (NB_REMOTE,)


@app.cell(hide_code=True)
def _(NB_REMOTE, gu, lang_sel, mo):
    _txt = (
        f"{gu.ui_label('lesson_materials_label', lang_sel.value)} "
        f"[Od_IX_105-129.pdf]({NB_REMOTE}/Od_IX_105-129.pdf) · "
        f"[Od_IX_105-129_vocabula.pdf]({NB_REMOTE}/Od_IX_105-129_vocabula.pdf)"
    )
    mo.md(_txt)
    return


@app.cell(hide_code=True)
def _(cfg, lang_sel, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_07_13/")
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
