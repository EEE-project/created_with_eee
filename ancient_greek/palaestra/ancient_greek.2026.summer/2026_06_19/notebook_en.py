# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.25.1",
#     "pandas>=2.0",
#     "eee-project>=1.32.0",
#     "ancient-greek-backend-eee>=2.0.0",
# ]
# ///

import marimo

__generated_with = "0.23.13"
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 4 · 19.06.2026: The Middle Voice and 2nd Declension")


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import ConfigStore, eee_topbar
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(
        __file__,
        f"{_ROOT}/ancient_greek/palaestra/ancient_greek.2026.summer/index.tsv",
        ga=f"{_ROOT}/ga.json",
    )
    _TITLES = {"ru": "", "en": "Ancient Greek, Beginner Level", "el": ""}
    eee_topbar(mo, back_url=cfg.index_url(), lang=lang_sel.value, titles=_TITLES,
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_06_19/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    # Δίδαγμα 4
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": fr"""
    ## Homework check · τὸ δεύτερον προστεταγμένον

    ### 1. Questions about Δικαιόπολις · [κεφ\_Ι(0,5)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf)

    | Question | Answer |
    |:-------|:------|
    | Τίς ἐστιν ὁ Δικαιόπολις; | ὁ Δικαιόπολις **αὐτουργός** ἐστιν |
    | Ποδαπός ἐστιν ὁ Δ.; | ὁ Δ. **Ἀθηναῖος** ἐστιν |
    | Ποῦ ὁ Δ. οὐκ οἰκεῖ; Ποῦ οἰκεῖ; | ὁ Δ. οὐκ ἐν ταῖς Ἀθήναις, ἀλλὰ **ἐν τοῖς ἀγροῖς** οἰκεῖ |
    | Διὰ τί οἰκεῖ ἐν τοῖς ἀγροῖς; | αὐτουργὸς **γάρ** ἐστιν |
    | Ἆρα Ῥωμαῖός ἐστιν ὁ Δ.; | οὐδαμῶς — οὐ Ῥωμαῖος, ἀλλὰ **Ἀθηναῖος** ἐστιν |

    ### 2. Enclitics · [enclitics+a little alphabet and writing practice+final.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)

    File with the answers to exercise 8 and the alphabet task.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Ο ΔΙΚΑΙΟΠΟΛΙΣ (α) · Athenaze, Capitolo I, p. 3

    Δικαιόπολις Ἀθηναῖός ἐστιν· οἰκεῖ δὲ ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις ἀλλὰ
    ἐν τοῖς ἀγροῖς· αὐτουργὸς γάρ ἐστιν.

    Γεωργεῖ οὖν τὸν κλῆρον καὶ πονεῖ ἐν τοῖς ἀγροῖς. Χαλεπὸς δέ ἐστιν ὁ βίος· ὁ
    γὰρ κλῆρός ἐστι μικρός, μακρὸς δὲ ὁ πόνος. Ἀεὶ οὖν πονεῖ ὁ Δικαιόπολις καὶ
    πολλάκις στενάζει καὶ λέγει· “Ὦ Ζεῦ, χαλεπὸς ἐστιν ὁ βίος· ἀπέραντος γάρ
    ἐστιν ὁ πόνος, μικρὸς δὲ ὁ κλῆρος καὶ οὐ πολὺν σῖτον παρέχει.”

    Ἀλλὰ ἰσχυρός ἐστιν ὁ ἄνθρωπος καὶ ἄοκνος· πολλάκις οὖν χαίρει· ἐλεύθερος
    γάρ ἐστι καὶ αὐτουργός· φιλεῖ δὲ τὸν οἶκον. Καλὸς γάρ ἐστιν ὁ κλῆρος καὶ
    σῖτον παρέχει οὐ πολὺν ἀλλὰ ἱκανόν.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἐρωτῶ · Contracted verb (-άω)

    The verb **ἐρωτάω** (“to ask”) in the present tense contracts -ά- + ending:

    | | ὁριστική | προστακτική |
    |:--|:--:|:--:|
    | (σύ) | ἐρωτ**ᾷς** | ἐρ**ώ**τα |
    | (ὑμεῖς) | ἐρωτ**ᾶ**τε | ἐρωτ**ᾶ**τε |

    Accent in contraction: ἐρ**ώ**ταε → ἐρ**ώ**τα (σύ) — acute; ἐρωτ**ά**ετε → ἐρωτ**ᾶ**τε (ὑμεῖς) — circumflex.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἀποκρίνομαι · γίγνομαι · Imperative of the middle voice

    Verbs of the **middle voice** end in **-μαι**. Their imperative mood:

    | ὁριστική | (σύ) | (ὑμεῖς) |
    |:---------|:----:|:-------:|
    | ἀποκρίνο**μαι** | ἀποκρίν**ου** | ἀποκρίν**εσθε** |
    | γίγνο**μαι** | γίγν**ου** | γίγν**εσθε** |

    > **γίγνεσθε καλοὶ μαθηταί!** — Be good students!
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἐν τῇ παλαίστρᾳ · In class

    | | |
    |:--|:--|
    | διδάσκαλος λέγει: | **ἀποκρίνεσθε, ὦ μαθηταί** |
    | οἱ μαθηταὶ λέγουσιν: | **πρῶτον ἐρώτα, ὦ διδάσκαλε!** |

    | Expression | Translation |
    |:----------|:--------|
    | συγνώμην ἔχε! | Excuse me! / Sorry! |
    | σύγνωθι! | Forgive! (aorist) |
    | τίς μέμνηται; | Who remembers? |
    | ἐγὼ μέμνημαι! | I remember! |
    | τίς οἶδε; | Who knows? |
    | ἐγὼ οἶδα! | I know! |
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ὁ αὐτουργός · Citizen and soldier

    The Athenian αὐτουργός combined three roles:

    - **γεωργός** — farmer (worked his own κλῆρος — allotment)
    - **πολίτης** — participant in political affairs
    - **στρατιώτης** — hoplite soldier of the citizen militia
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἡ ἀρετή, -ῆς

    “superiority, valour” (Hom. Il.)

    > **Il. XIII. 275, 277** (Idomeneus to Meriones):
    >
    > *οἶδʼ ἀρετὴν οἷός ἐσσι· τί σε χρὴ ταῦτα λέγεσθαι;*
    > *…ἔνθα μάλιστʼ ἀρετὴ διαείδεται ἀνδρῶν*
    >
    > “I know your valour, and you speak of it in vain” —
    > “…in dangerous ambushes the valour of men is revealed” (N. I. Gnedich)
    >
    > “I know your valour. Why do you speak of it to me? —
    > …the valour of men shows itself most of all in ambushes” (V. V. Veresaev)

    Word family (Beekes, *EDG* p. 128):

    | word | meaning | note |
    |:------|:---------|:-----------|
    | **ἀρείων** | “better, nobler, more valiant” | comparative degree (Hom. Il.); Mycenaean *a-rjo-a* /arjoha/ |
    | **ἄριστος** | “the best” | superlative degree |
    | **ἀρός** | “benefit, advantage” | ἀρός· ὄφελος (Hesych.) |

    Indo-European root: presumably *\*h₂erh₁-*.

    The etymology is disputed: the link with **ἀρείων** is attractive in meaning, but formally unclear
    (Beekes p. 128). Nikolaev (2005) reconstructs *\*h₂nr-etéh₂-* — from the word “man, hero”.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Second declension · ὁ κλῆρος (o-stem)

    | πτῶσις | ἄρθρον | κλῆρος |
    |:-------|:------:|:------:|
    | ὀνομαστική | ὁ | κλῆρ**ος** |
    | γενική | τοῦ | κλήρ**ου** |
    | δοτική | τῷ | κλήρ**ῳ** |
    | αἰτιατική | τόν | κλῆρ**ον** |
    | κλητική | ὦ | κλῆρ**ε** |

    *βλέπω τὸν κλῆρον* — I see the allotment (αἰτιατική = direct object).

    Accent: before a long ending (-ου, -ῳ) περισπώμενον → ὀξύ: κλ**ῆ**ρος, but κλ**ή**ρου, κλ**ή**ρῳ.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(NB_DIR, NB_REMOTE, gu):
    for _pdf in (
        'Κεφ.I(1).pdf',
        'заметки_19.06.pdf',
        'κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf',
        'энклитики+немного_алфавита_и_практики_письма_τέλος.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu, mo):
    _verbs = gu.load_vocab_table(f"verbs_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _nouns = gu.load_vocab_table(f"nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _adj = gu.load_vocab_table(f"adjectives_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    mo.vstack([
        mo.md({"ru": "", "en": "## Capitulum I · Athenaze vocabulary", "el": ""}[lang_sel.value]),
        mo.md({"ru": "", "en": "**Verba (verbs):**", "el": ""}[lang_sel.value]),
        mo.ui.table(_verbs, selection=None),
        mo.md({"ru": "", "en": "**Nomina substantiva (nouns, 2nd declension):**", "el": ""}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
        mo.md({"ru": "", "en": "**Nomina adjectiva (adjectives):**", "el": ""}[lang_sel.value]),
        mo.ui.table(_adj, selection=None),
        mo.md({"ru": "", "en": r"""
    **Praepositiones · Adverbia · Coniunctiones:**

    | | | |
    |:--|:--|:--|
    | πρός + acc. — to (ad) | ἀεί — always (semper) | ἀλλά — but (sed) |
    | ἐκ + gen. — out of (ex) | μάλα — very (valde) | γάρ — because, for (nam) |
    | ἐν + dat. — in, where? (in) | οὐ/οὐκ/οὐχ — not (non) | οὖν — therefore (ergo) |
    | | οὐκέτι — no longer (iam non) | καί — and (et) |
    | | πολλάκις — often (saepe) | ὦ — oh! (o!) |
    | | τέλος — at last (tandem) | |

    *Locutiones:* δι'ὀλίγου — after a short time · ἐν ταῖς Ἀθήναις — in Athens
        """, "el": ""}[lang_sel.value]),
    ])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    VOCAB_WORDS = gu.load_vocab_tsv(
        f"verbs_{lang_sel.value}.tsv", f"nouns_{lang_sel.value}.tsv", f"adjectives_{lang_sel.value}.tsv", f"particles_{lang_sel.value}.tsv",
        nb_dir=NB_DIR, remote_base=NB_REMOTE,
    )
    return (VOCAB_WORDS,)


@app.cell(hide_code=True)
def _(lang_sel, mo):
    cv_c, set_cv_c = mo.state(None)
    score_c, set_score_c = mo.state({'correct': 0, 'total': 0})
    remaining_c, set_remaining_c = mo.state(None)
    history_c, set_history_c = mo.state([])
    future_c, set_future_c = mo.state([])
    restore_entry_c, set_restore_entry_c = mo.state(None)
    return (
        cv_c,
        future_c,
        history_c,
        remaining_c,
        restore_entry_c,
        score_c,
        set_cv_c,
        set_future_c,
        set_history_c,
        set_remaining_c,
        set_restore_entry_c,
        set_score_c,
    )


@app.cell(hide_code=True)
def _(lang_sel, set_cv_c, set_remaining_c, set_history_c, set_future_c, set_restore_entry_c, set_cv_w, set_remaining_w, set_history_w, set_future_w, set_restore_entry_w):
    # A new language starts every quiz and drill again: a question or answer kept from the old language would show its old text.
    _ = lang_sel.value  # the read makes the cell run on a switch; a parameter alone does not (marimo)
    set_cv_c(None)
    set_remaining_c(None)
    set_history_c([])
    set_future_c([])
    set_restore_entry_c(None)
    set_cv_w(None)
    set_remaining_w(None)
    set_history_w([])
    set_future_w([])
    set_restore_entry_w(None)
    return


@app.cell(hide_code=True)
def _(lang_sel, VOCAB_WORDS, cv_c, gu, history_c, remaining_c, restore_entry_c):
    _ = cv_c()
    answer_radio, next_btn_c, prev_btn_c = gu.word_quiz_widgets(
        cv=cv_c(),
        remaining=remaining_c(),
        vocab=VOCAB_WORDS,
        restore_entry=restore_entry_c(),
        history_len=len(history_c()),
        lang=lang_sel.value,
    )
    return answer_radio, next_btn_c, prev_btn_c


@app.cell(hide_code=True)
def _(lang_sel, 
    VOCAB_WORDS,
    answer_radio,
    cv_c,
    future_c,
    gu,
    history_c,
    next_btn_c,
    prev_btn_c,
    remaining_c,
    restore_entry_c,
    score_c,
    set_cv_c,
    set_future_c,
    set_history_c,
    set_remaining_c,
    set_restore_entry_c,
    set_score_c,
):
    gu.word_quiz_form(
        cv_c, set_cv_c, remaining_c, set_remaining_c,
        score_c, set_score_c, restore_entry_c, set_restore_entry_c,
        history_c, set_history_c, future_c, set_future_c,
        answer_radio, next_btn_c, prev_btn_c,
        vocab=VOCAB_WORDS,
        title={"ru": "", "en": '## Exercise 1 · Choose the word', "el": ""}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    cv_w, set_cv_w = mo.state(None)
    score_w, set_score_w = mo.state({'correct': 0, 'total': 0})
    remaining_w, set_remaining_w = mo.state(None)
    history_w, set_history_w = mo.state([])
    future_w, set_future_w = mo.state([])
    restore_entry_w, set_restore_entry_w = mo.state(None)
    return (
        cv_w,
        future_w,
        history_w,
        remaining_w,
        restore_entry_w,
        score_w,
        set_cv_w,
        set_future_w,
        set_history_w,
        set_remaining_w,
        set_restore_entry_w,
        set_score_w,
    )


@app.cell(hide_code=True)
def _(lang_sel, cv_w, gu, history_w, remaining_w, restore_entry_w):
    _ = cv_w()
    write_input_w, dia_w, check_btn_w, prev_btn_w, next_btn_w = gu.word_drill_widgets(
        cv=cv_w(),
        remaining=remaining_w(),
        restore_entry=restore_entry_w(),
        history_len=len(history_w()),
        lang=lang_sel.value,
    )
    return check_btn_w, dia_w, next_btn_w, prev_btn_w, write_input_w


@app.cell(hide_code=True)
def _(lang_sel, 
    VOCAB_WORDS,
    check_btn_w,
    cv_w,
    dia_w,
    future_w,
    gu,
    history_w,
    next_btn_w,
    prev_btn_w,
    remaining_w,
    restore_entry_w,
    score_w,
    set_cv_w,
    set_future_w,
    set_history_w,
    set_remaining_w,
    set_restore_entry_w,
    set_score_w,
    write_input_w,
):
    gu.word_drill_form(
        cv_w, set_cv_w, remaining_w, set_remaining_w,
        score_w, set_score_w, restore_entry_w, set_restore_entry_w,
        history_w, set_history_w, future_w, set_future_w,
        write_input_w, dia_w, check_btn_w, prev_btn_w, next_btn_w,
        vocab=VOCAB_WORDS,
        title={"ru": "", "en": '## Exercise 2 · Write the Greek word', "el": ""}[lang_sel.value],
        comment={"ru": "", "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed. You can **combine several diacritic marks** (for example, a breathing mark + the accent before typing the letter → ἆ).', "el": ""}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## τὸ τρίτον προστεταγμένον · Homework

    **Μελετήματα** (Carmelo Consoli), Capitolo I, p. 7–8 — exercises after the first reading (linee 1–16):

    **1.1.** Complete the sentences, adding the necessary endings and articles:

    1. Ὁ Δικαιόπολις αὐτουργ_____ ἐστιν.
    2. _____ αὐτουργὸς ἰσχυρ_____ ἐστιν.
    3. Ὁ ἀγρ_____ μικρ_____ ἐστιν.
    4. _____ πόνος μακρ_____ ἐστιν.
    5. Ὁ αὐτουργὸς πον_____.
    6. Ὁ κλῆρ_____ παρέχ_____ σῖτ_____.
    7. Ὁ κλῆρ_____ μικρ_____ ἐστιν, ἀλλὰ καλ_____.
    8. _____ Δικαιόπολις γεωργ_____ τὸν ἀγρ_____.
    9. Ὁ αὐτουργ_____ φιλ_____ _____ καλ_____ κλῆρ_____.
    10. Οὐ πολ_____ σῖτ_____ ἀλλὰ ἱκαν_____ παρέχει _____ κλῆρ_____.

    **1.2.** Insert the suitable word from the list (the form may change):
    *(αὐτουργός, βίος, κλῆρος, σῖτος, ἱκανός, ἰσχυρός, μακρός, γεωργεῖ, οἰκεῖ, πονεῖ, χαίρει)*

    1. Ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις _________, ἀλλὰ ἐν τοῖς ἀγροῖς.
    2. Ὁ Δικαιόπολις _________ ἐστιν, οἰκεῖ γάρ ἐν τοῖς ἀγροῖς.
    3. Ὁ αὐτουργὸς _________ τὸν ἀγρόν· καὶ ἐν τοῖς ἀγροῖς _________· _________ ἐστιν ὁ πόνος, ἀλλ' ὁ ἄνθρωπος _________ ἐστιν.
    4. Χαλεπός ἐστιν ὁ _________, ἀλλ' ὁ ἄνθρωπος _________, ἐλεύθερος γάρ ἐστιν.
    5. Ὁ _________ παρέχει _________ οὐ πολὺν ἀλλ' _________.

    **1.3.** Fill in the table (ὀνομαστική ↔ αἰτιατική):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | βίος | |
    | | αὐτουργόν |
    | μικρός | |
    | ἐλεύθερος | |
    | | τόν |
    | | πολύν |
    | κλῆρος | |
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": fr"""
    ### [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf)

    ### 1. Τί οὐκ ἔστι τούτου αὐλίου καὶ διὰ τί; · What does not belong?

    Ἰσχυρός · καλός · ἄοκνος · **σῖτος** · μικρός · πολύς

    ### 2. προσάπτετε τὰς περιόδους (1) · Join the sentences

    - Μικρὸς μὲν ὁ ἀγρός ἐστιν, ὁ δὲ πόνος ἀπέραντος.
    - ὁ βίος χαλεπός ἐστιν.

    *Choose the suitable particle — there may be more than one option.*

    ### 3. Τί ἐστι; · What is it?

    > Μικρὸς μέν ἐστι, σῖτον δὲ παρέχει οὐ πολὺν, ἀλλὰ ἱκανόν.

    ### 4. Γεμίζετε (1) · *ἀεί / οὖν / αὐτουργός / γάρ / δέ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_\_ ἐστιν· τὸν \_\_\_ κλῆρον \_\_\_ γεωργεῖ·
    μικρὸς μὲν \_\_\_\_\_ ὁ ἀγρός ἐστι, πολὺν \_\_\_ σῖτον παρέχει.

    ### 5. προσάπτετε τὰς περιόδους (2) · Join the sentences

    - ὁ Δικαιόπολις τὸν οἶκον φιλεῖ.
    - Μικρὸς μέν ἐστι, καλός δέ.

    *Choose the suitable particle — there may be more than one option.*

    ### 6. Τί ἐστι; (ἐπίθετον) · Which adjective?

    > ἀεὶ πονεῖ καὶ φιλεῖ τὸν πόνον

    ### 7. Γεμίζετε (2) · *ἀεί / πολλάκις / ἐλεύθερος / ἰσχυρός / χαίρει / πονεῖ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_ ἐστι καὶ ἐν τοῖς ἀγροῖς ἀεὶ \_\_\_\_\_\_\_\_\_·
    στενάζει δὲ \_\_\_\_\_\_\_\_\_· ὁ γὰρ πόνος μακρὸς καὶ χαλεπός ἐστιν.
    Ἀλλ' \_\_\_\_ ὁ αὐτουργὸς \_\_\_\_\_\_\_\_\_· ἄνθρωπος γὰρ \_\_\_\_\_\_\_\_\_ ἐστιν.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf) · [notes 19.06.pdf]({NB_REMOTE}/заметки_19.06.pdf) · [κεφ\\_Ι(0,5)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf) · [enclitics+a little alphabet and writing practice+final.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    from eee_project import GreekUtils, ANCIENT_GREEK
    from pathlib import Path as _Path
    gu = GreekUtils(mo_module=mo, config=ANCIENT_GREEK)
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_06_19")
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_06_19/")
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
    lang_sel = language_selector(mo, bridge, options={"English": "en"}, default="en")  # eee-split lang=en orig=language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
