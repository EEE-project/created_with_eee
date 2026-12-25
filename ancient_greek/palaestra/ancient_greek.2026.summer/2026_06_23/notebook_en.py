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
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 5 · 23.06.2026: Conjugation and Cases")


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
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_06_23/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    # Δίδαγμα 5
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    _next_remote = NB_REMOTE.replace("/2026_06_23", "/2026_06_26")
    mo.md({"ru": "", "en": fr"""
    ## Homework check · τὸ τρίτον προστεταγμένον

    ### Μελετήματα · exercises 1.4, 1.5, 1.6, 1.8

    [κεφ.I, (3)\_ἀσκήματα\_τέλος.pdf]({_next_remote}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) — file with the answers.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ὀνόματα γραμματικά · Grammatical terms

    | ὄνομα | meaning | example |
    |:------|:---------|:-------|
    | τὸ **ῥῆμα** | verb (verbum) | λέγω, ἀκούω, παύω, ἀναγιγνώσκω, κτλ. |
    | τὸ **οὐσιαστικόν** [ὄνομα] | noun | ὁ ἄνθρωπος, ἡ κόρη, τὸ πρόβλημα, κτλ. |
    | τὸ **ἐπίθετον** [ὄνομα] | adjective | καλός, ἀγαθός, κακός, μικρός, κτλ. |
    | τὸ **ἐπίρρημα** | adverb (ad-verbium) | καλῶς, ἀγαθῶς, ὀρθῶς, κτλ. |

    *Useful abbreviations:* **κτλ.** = καὶ τὰ λοιπά = etc. · **π.χ.** = παραδείγματος χάριν = e.g. · **διό** = ergo
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἡ συζυγία · Conjugation in the present tense

    ### εἶναι

    | | ὁ ἑνικὸς ἀριθμός | ὁ πληθυντικὸς ἀριθμός |
    |:--|:--:|:--:|
    | Πρῶτον πρόσωπον | ἐγώ **εἰμί** | ἡμεῖς **ἐσμέν** |
    | Δεύτερον πρόσωπον | σὺ **εἶ** | ὑμεῖς **ἐστέ** |
    | Τρίτον πρόσωπον | ὁ γεωργός **ἐστί(ν)** | οἱ γεωργοί **εἰσί(ν)** |

    > *Τίς εἰμι ἐγώ;* — σὺ **διδάσκαλος** εἶ.
    > *Τίνες ὑμεῖς ἐστε;* — ἡμεῖς **μαθηταί** ἐσμεν.

    ### λέγ-ειν · ἀκού-ειν (thematic verbs)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | λέγ**-ω** / ἀκού**-ω** | λέγ**-ομεν** / ἀκού**-ομεν** |
    | 2 | λέγ**-εις** / ἀκού**-εις** | λέγ**-ετε** / ἀκού**-ετε** |
    | 3 | λέγ**-ει** / ἀκού**-ει** | λέγ**-ουσι(ν)** / ἀκού**-ουσι(ν)** |

    ### φιλ-εῖν (ε-contract)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | ἐγὼ φιλ**ῶ** (φιλέ**-ω**) | ἡμεῖς φιλ**οῦμεν** (φιλέ**-ομεν**) |
    | 2 | σὺ φιλ**εῖς** (φιλέ**-εις**) | ὑμεῖς φιλ**εῖτε** (φιλέ**-ετε**) |
    | 3 | φιλ**εῖ** (φιλέ**-ει**) | φιλ**οῦσι(ν)** (φιλέ**-ουσι**) |

    > *Ἆρα φιλεῖς τὴν ἑλληνικὴν γλῶτταν;* — **φιλέω** ↔ **μισέω**
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἡ αἰτιατικὴ πτῶσις · Accusative case

    Direct object of the verb (answers the question *τίνα; / τί;*):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | ὁ οἶκος | ἔχω τ**ὸν** οἶκ**ον** |
    | ὁ ἀγρός | ἔχω τ**ὸν** ἀγρ**όν** |
    | ὁ κλῆρος | γεωργεῖ τ**ὸν** κλῆρ**ον** |

    > *Τί σκάπτει ὁ Δικαιόπολις;* — ὁ Δ. σκάπτει **τὸν ἀγρόν**.
    > *Τίνα φιλεῖ ὁ Ἀνδρέας;* — ὁ Ἀνδρέας φιλεῖ **τὸν γεωργόν**.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Ποῦ; / Πόθεν; / Ποῖ; · Questions about place

    | question | case | preposition | example |
    |:-------|:-----:|:-------:|:-------|
    | **Ποῦ;** — where? | δοτική | ἐν | ἐν τῷ ἀγρ**ῷ** |
    | **Πόθεν;** — from where? | γενική | ἐκ | ἐκ τοῦ ἀγρ**οῦ** |
    | **Ποῖ;** — where to? | αἰτιατική | πρός | πρὸς τὸν ἀγρ**όν** |
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Notes

    - **ν movable ([ν ἐφελκυστικόν](https://en.wiktionary.org/wiki/ephelcystic_nu)):** ἐστι(ν) can take a final **ν** before a vowel and at the end of a sentence.
    - **[εἰμί](https://mysite.du.edu/~etuttle/classics/nugreek/lesson6.htm):** most forms of the present tense are enclitic (except εἶ).
    - **[Contraction](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%8F%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5) (συναίρεσις):** the merging of two adjacent vowels into one long vowel or a diphthong ([φιλέω](https://www.greek-language.gr/digitalResources/ancient_greek/tools/liddel-scott/search.html?lq=%CF%86%CE%B9%CE%BB%CE%B5%CF%89) → φιλῶ, ε + ω → ω). [See the class of contract verbs, where the stem itself ends in a vowel, and this vowel contracts with the initial (thematic) vowel of the endings.](http://www.languagreek.ru/glagoly.html)
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Ἄσκησις α' · Γεμίζετε

    **Words to insert:** ὁ ἀγρός (2×) · μέγας · πολύς · τὸ δένδρον (2×) · τὸ ἕρμα

    > Ὁ Δικαιόπολις ἐν τῷ **ἀγρῷ** πονεῖ· αἴρει γάρ **μέγαν** λίθον καὶ ἐκ **τοῦ ἀγροῦ** ἐκφέρει
    > πρὸς **τὸ ἕρμα**. κάμνει οὖν καὶ πρὸς **τὸ δένδρον** βαδίζει καὶ ὑπὸ **τῷ δένδρῳ** καθίζει
    > καὶ ἡσυχάζει, ἀλλὰ δι᾿ ὀλίγου ἐπαίρει ἑαυτὸν καὶ **τὸν ἀγρόν** σκάπτει.
    > Ὁ οὖν μικρὸς κλῆρος οὐ **πολὺν** σῖτον παρέχει, ἀλλὰ ἱκανόν.

    ## Ἄσκησις β' · Γεμίζετε

    **Words to insert:** καθίζει · ἡσυχάζει · δι᾿ ὀλίγου · κάμνει · δένδρον · κατατρίβει

    > Ὁ μὲν Δικαιόπολις ἰσχυρός ἐστι, πονεῖ δὲ πολὺν χρόνον καὶ ὁ ἥλιος αὐτὸν **κατατρίβει**.
    > ὁ οὖν αὐτουργὸς μάλα **κάμνει**. βαδίζει οὖν καὶ **καθίζει** ὑπὸ **δένδρῳ**,
    > ἀλλὰ **δι᾿ ὀλίγου** ἐπαίρει ἑαυτὸν καὶ βαδίζει πρὸς τὸν ἀγρόν. τέλος δὲ ἐν τῷ οἴκῳ **ἡσυχάζει**.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    _cap1_remote = NB_REMOTE.replace("/2026_06_23", "/2026_06_16")
    gu.ensure_file('Athenaze_1_vocabula.pdf', nb_dir=NB_DIR, remote_base=_cap1_remote)
    for _pdf in (
        'заметки_23.06.pdf',
        'I(1,5).pdf',
        'κεφ.I, (3)_ἀσκήματα.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    for _f in (f"cap1_verbs_{lang_sel.value}.tsv", f"cap1_nouns_{lang_sel.value}.tsv", f"cap1_adjectives_{lang_sel.value}.tsv", f"cap1_particles_{lang_sel.value}.tsv"):
        gu.ensure_file(_f, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu, mo):
    _nouns = gu.load_vocab_table(f"nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _adj = gu.load_vocab_table(f"adjectives_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    mo.vstack([
        mo.md({"ru": "", "en": "## Νέαι λέξεις · New words", "el": ""}[lang_sel.value]),
        mo.md({"ru": "", "en": "**Nomina substantiva (nouns):**", "el": ""}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
        mo.md({"ru": "", "en": "**Nomina adjectiva (adjectives):**", "el": ""}[lang_sel.value]),
        mo.ui.table(_adj, selection=None),
    ])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    VOCAB_WORDS = gu.load_vocab_tsv(
        f"nouns_{lang_sel.value}.tsv", f"adjectives_{lang_sel.value}.tsv",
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
def _(lang_sel, set_cv_c, set_remaining_c, set_history_c, set_future_c, set_restore_entry_c, set_cv_w, set_remaining_w, set_history_w, set_future_w, set_restore_entry_w, set_w4t_v3, WORDS_VERB_V3, set_hist_v3, set_msg_v3, set_cap_v3, set_entered_v3, set_errors_v3, set_cv_a, set_remaining_a, set_history_a, set_future_a, set_restore_entry_a, set_cv_aw, set_remaining_aw, set_history_aw, set_future_aw, set_restore_entry_aw):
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
    set_w4t_v3(list(WORDS_VERB_V3))
    set_hist_v3([])
    set_msg_v3("")
    set_cap_v3(None)
    set_entered_v3({})
    set_errors_v3({})
    set_cv_a(None)
    set_remaining_a(None)
    set_history_a([])
    set_future_a([])
    set_restore_entry_a(None)
    set_cv_aw(None)
    set_remaining_aw(None)
    set_history_aw([])
    set_future_aw([])
    set_restore_entry_aw(None)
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
        comment={"ru": "", "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed.', "el": ""}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": """
    ## Verb conjugation · Present Active Indicative
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    _PAI = {"VerbForm": "Fin", "Tense": "Pres", "Voice": "Act", "Mood": "Ind"}
    _raw_v3 = gu.load_slot_drill(
        gu.ensure_file(f"cap1_verbs_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE),
        {
            "verb": None,
            "1sg": {**_PAI, "Person": "1", "Number": "Sing"},
            "2sg": {**_PAI, "Person": "2", "Number": "Sing"},
            "3sg": {**_PAI, "Person": "3", "Number": "Sing"},
            "1pl": {**_PAI, "Person": "1", "Number": "Plur"},
            "2pl": {**_PAI, "Person": "2", "Number": "Plur"},
            "3pl": {**_PAI, "Person": "3", "Number": "Plur"},
        },
        pos="verb",
    )
    WORDS_VERB_V3 = [
        {"Word": v["verb"], "Translation": v["meaning"]}
        for v in _raw_v3
        if all(v.get(k) for k in ["1sg", "2sg", "3sg", "1pl", "2pl", "3pl"])
    ]
    return (WORDS_VERB_V3,)


@app.cell(hide_code=True)
def _(lang_sel, WORDS_VERB_V3, mo):
    w4t_v3, set_w4t_v3 = mo.state(list(WORDS_VERB_V3))
    hist_v3, set_hist_v3 = mo.state([])
    msg_v3, set_msg_v3 = mo.state("")
    cap_v3, set_cap_v3 = mo.state(None)
    entered_v3, set_entered_v3 = mo.state({})
    sub_cnt_v3, set_sub_cnt_v3 = mo.state(0)
    prev_cnt_v3, set_prev_cnt_v3 = mo.state(0)
    nxt_cnt_v3, set_nxt_cnt_v3 = mo.state(0)
    restart_cnt_v3, set_restart_cnt_v3 = mo.state(0)
    entercnt_v3, set_entercnt_v3 = mo.state(0)
    errors_v3, set_errors_v3 = mo.state({})
    retry_cnt_v3, set_retry_cnt_v3 = mo.state(0)
    return (
        cap_v3,
        entercnt_v3,
        entered_v3,
        errors_v3,
        hist_v3,
        msg_v3,
        nxt_cnt_v3,
        prev_cnt_v3,
        restart_cnt_v3,
        retry_cnt_v3,
        set_cap_v3,
        set_entercnt_v3,
        set_entered_v3,
        set_errors_v3,
        set_hist_v3,
        set_msg_v3,
        set_nxt_cnt_v3,
        set_prev_cnt_v3,
        set_restart_cnt_v3,
        set_retry_cnt_v3,
        set_sub_cnt_v3,
        set_w4t_v3,
        sub_cnt_v3,
        w4t_v3,
    )


@app.cell(hide_code=True)
def _(lang_sel, 
    entered_v3,
    gu,
    hist_v3,
    set_entercnt_v3,
    set_nxt_cnt_v3,
    set_prev_cnt_v3,
    w4t_v3,
):
    cv_v3 = w4t_v3()[0] if w4t_v3() else None
    _entered_form_v3 = entered_v3().get(cv_v3["Word"]) if cv_v3 else None
    verb_meta_v3 = gu.verb_drill_meta(cv_v3["Word"], "present") if cv_v3 else None
    verb_form_v3, prev_btn_v3, nxt_btn_v3, restart_btn_v3 = gu.paradigm_drill_widgets(
        labels=gu.verb_slot_labels(verb_meta_v3.active_slots if verb_meta_v3 else None),
        values=_entered_form_v3,
        history_len=len(hist_v3()),
        remaining_len=len(w4t_v3()),
        next_label=gu.ui_label('next_label', lang_sel.value),
        prev_label=gu.ui_label('prev_label', lang_sel.value),
        lang=lang_sel.value,
    )
    set_prev_cnt_v3(0)
    set_nxt_cnt_v3(0)
    set_entercnt_v3(0)
    return cv_v3, nxt_btn_v3, prev_btn_v3, restart_btn_v3, verb_form_v3, verb_meta_v3


@app.cell(hide_code=True)
def _(lang_sel, 
    WORDS_VERB_V3,
    cap_v3,
    check_btn_v3,
    cv_v3,
    entercnt_v3,
    entered_v3,
    errors_v3,
    gu,
    hist_v3,
    msg_v3,
    nxt_btn_v3,
    nxt_cnt_v3,
    prev_btn_v3,
    prev_cnt_v3,
    restart_btn_v3,
    restart_cnt_v3,
    retry_btn_v3,
    retry_cnt_v3,
    set_cap_v3,
    set_entercnt_v3,
    set_entered_v3,
    set_errors_v3,
    set_hist_v3,
    set_msg_v3,
    set_nxt_cnt_v3,
    set_prev_cnt_v3,
    set_restart_cnt_v3,
    set_retry_cnt_v3,
    set_sub_cnt_v3,
    set_w4t_v3,
    sub_cnt_v3,
    verb_form_v3,
    verb_meta_v3,
    w4t_v3,
):
    gu.verb_paradigm_drill_form(
        w4t_v3, set_w4t_v3, hist_v3, set_hist_v3, msg_v3, set_msg_v3,
        cap_v3, set_cap_v3, entered_v3, set_entered_v3,
        sub_cnt_v3, set_sub_cnt_v3, prev_cnt_v3, set_prev_cnt_v3,
        nxt_cnt_v3, set_nxt_cnt_v3, entercnt_v3, set_entercnt_v3,
        restart_cnt_v3, set_restart_cnt_v3,
        cv_v3, verb_form_v3, check_btn_v3, prev_btn_v3, nxt_btn_v3, restart_btn_v3,
        vocab=WORDS_VERB_V3,
        verb_meta=verb_meta_v3,
        tense="present",
        word_key="Word",
        meaning_key="Translation",
        get_errors=errors_v3, set_errors=set_errors_v3,
        get_retry_cnt=retry_cnt_v3, set_retry_cnt=set_retry_cnt_v3,
        retry_btn=retry_btn_v3,
        meaning_label=gu.ui_label('trans_selector_label', lang_sel.value),
        title={"ru": "", "en": "## Exercise 3 · Conjugation in the present tense", "el": ""}[lang_sel.value],
        done_message=gu.ui_label('test2_done', lang_sel.value),
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": fr"""
    ## τὸ τέταρτον προστεταγμένον · Homework

    1. **ἀναγιγνώσκετε ὅλον τὸ πρῶτον κεφάλαιον** — read the whole first chapter again.

    2. **Μελετήματα** (Carmelo Consoli), exercises for the first lesson:
       - **1.4 + 1.5** — write the correct forms of the nouns and verbs
       - **1.6** — fill in the gaps
       - **1.8** — write the correct forms of the nouns

    3. **ἀσκήματα ποιεῖτε** — [κεφ.I, (3)\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα.pdf)
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    _cap1_remote = NB_REMOTE.replace("/2026_06_23", "/2026_06_16")
    mo.md({"ru": "", "en": f"""## Full Athenaze I vocabulary · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf)""", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    VOCAB_ALL = gu.load_vocab_tsv(
        f"cap1_verbs_{lang_sel.value}.tsv", f"cap1_nouns_{lang_sel.value}.tsv", f"cap1_adjectives_{lang_sel.value}.tsv", f"cap1_particles_{lang_sel.value}.tsv",
        nb_dir=NB_DIR, remote_base=NB_REMOTE,
    )
    return (VOCAB_ALL,)


@app.cell(hide_code=True)
def _(lang_sel, mo):
    cv_a, set_cv_a = mo.state(None)
    score_a, set_score_a = mo.state({'correct': 0, 'total': 0})
    remaining_a, set_remaining_a = mo.state(None)
    history_a, set_history_a = mo.state([])
    future_a, set_future_a = mo.state([])
    restore_entry_a, set_restore_entry_a = mo.state(None)
    return (
        cv_a,
        future_a,
        history_a,
        remaining_a,
        restore_entry_a,
        score_a,
        set_cv_a,
        set_future_a,
        set_history_a,
        set_remaining_a,
        set_restore_entry_a,
        set_score_a,
    )


@app.cell(hide_code=True)
def _(lang_sel, VOCAB_ALL, cv_a, gu, history_a, remaining_a, restore_entry_a):
    _ = cv_a()
    answer_radio_a, next_btn_a, prev_btn_a = gu.word_quiz_widgets(
        cv=cv_a(),
        remaining=remaining_a(),
        vocab=VOCAB_ALL,
        restore_entry=restore_entry_a(),
        history_len=len(history_a()),
        lang=lang_sel.value,
    )
    return answer_radio_a, next_btn_a, prev_btn_a


@app.cell(hide_code=True)
def _(lang_sel, 
    VOCAB_ALL,
    answer_radio_a,
    cv_a,
    future_a,
    gu,
    history_a,
    next_btn_a,
    prev_btn_a,
    remaining_a,
    restore_entry_a,
    score_a,
    set_cv_a,
    set_future_a,
    set_history_a,
    set_remaining_a,
    set_restore_entry_a,
    set_score_a,
):
    gu.word_quiz_form(
        cv_a, set_cv_a, remaining_a, set_remaining_a,
        score_a, set_score_a, restore_entry_a, set_restore_entry_a,
        history_a, set_history_a, future_a, set_future_a,
        answer_radio_a, next_btn_a, prev_btn_a,
        vocab=VOCAB_ALL,
        title={"ru": "", "en": '## Exercise 4 · Choose the word', "el": ""}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    cv_aw, set_cv_aw = mo.state(None)
    score_aw, set_score_aw = mo.state({'correct': 0, 'total': 0})
    remaining_aw, set_remaining_aw = mo.state(None)
    history_aw, set_history_aw = mo.state([])
    future_aw, set_future_aw = mo.state([])
    restore_entry_aw, set_restore_entry_aw = mo.state(None)
    return (
        cv_aw,
        future_aw,
        history_aw,
        remaining_aw,
        restore_entry_aw,
        score_aw,
        set_cv_aw,
        set_future_aw,
        set_history_aw,
        set_remaining_aw,
        set_restore_entry_aw,
        set_score_aw,
    )


@app.cell(hide_code=True)
def _(lang_sel, cv_aw, gu, history_aw, remaining_aw, restore_entry_aw):
    _ = cv_aw()
    write_input_aw, dia_aw, check_btn_aw, prev_btn_aw, next_btn_aw = gu.word_drill_widgets(
        cv=cv_aw(),
        remaining=remaining_aw(),
        restore_entry=restore_entry_aw(),
        history_len=len(history_aw()),
        lang=lang_sel.value,
    )
    return check_btn_aw, dia_aw, next_btn_aw, prev_btn_aw, write_input_aw


@app.cell(hide_code=True)
def _(lang_sel, 
    VOCAB_ALL,
    check_btn_aw,
    cv_aw,
    dia_aw,
    future_aw,
    gu,
    history_aw,
    next_btn_aw,
    prev_btn_aw,
    remaining_aw,
    restore_entry_aw,
    score_aw,
    set_cv_aw,
    set_future_aw,
    set_history_aw,
    set_remaining_aw,
    set_restore_entry_aw,
    set_score_aw,
    write_input_aw,
):
    gu.word_drill_form(
        cv_aw, set_cv_aw, remaining_aw, set_remaining_aw,
        score_aw, set_score_aw, restore_entry_aw, set_restore_entry_aw,
        history_aw, set_history_aw, future_aw, set_future_aw,
        write_input_aw, dia_aw, check_btn_aw, prev_btn_aw, next_btn_aw,
        vocab=VOCAB_ALL,
        title={"ru": "", "en": '## Exercise 5 · Write the Greek word', "el": ""}[lang_sel.value],
        comment={"ru": "", "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed.', "el": ""}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(VOCAB_WORDS):
    _REQUIRED = {"form", "meaning"}
    assert VOCAB_WORDS, "load_vocab_tsv returned empty list"
    assert all(_REQUIRED <= set(w) for w in VOCAB_WORDS), f"word missing keys: {VOCAB_WORDS}"
    assert all(w["form"] and w["meaning"] for w in VOCAB_WORDS), "word has empty form or meaning"
    del _REQUIRED
    return


@app.cell(hide_code=True)
def _(VOCAB_ALL):
    _REQUIRED = {"form", "meaning"}
    assert VOCAB_ALL, "load_vocab_tsv returned empty list (cap1)"
    assert all(_REQUIRED <= set(w) for w in VOCAB_ALL), f"cap1 word missing keys: {VOCAB_ALL}"
    assert all(w["form"] and w["meaning"] for w in VOCAB_ALL), "cap1 word has empty form or meaning"
    del _REQUIRED
    return


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    _cap1_remote = NB_REMOTE.replace("/2026_06_23", "/2026_06_16")
    mo.md({"ru": "", "en": f"{gu.ui_label('lesson_materials_label', lang_sel.value)} [notes 23.06.pdf]({NB_REMOTE}/заметки_23.06.pdf) · [I(1,5).pdf]({NB_REMOTE}/I(1,5).pdf) · [κεφ.I, (3)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα.pdf) · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf)", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from eee_project import GreekUtils, ANCIENT_GREEK, setup_ancient_greek
    from pathlib import Path as _Path
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_06_23")
    _verb_yaml = NB_DIR.parent / "athenaze_cap1_verbs.yaml"
    GreekUtils.ensure_file(_verb_yaml.name, nb_dir=_verb_yaml.parent, remote_base=cfg.raw_base)
    ag = AncientGreekBackend(lexicons=["pratt", "ltrg", str(_verb_yaml.resolve())])
    setup_ancient_greek(ag)
    gu = GreekUtils(ag, mo, eee_module=eee, config=ANCIENT_GREEK)
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_06_23/")
    eee_footer(mo, lang=lang_sel.value, prev_url=_prev_url, next_url=_next_url, same_window=True)
    return


@app.cell(hide_code=True)
def _(lang_sel, cap_v3, cv_v3, gu, set_sub_cnt_v3, verb_form_v3):
    check_btn_v3 = gu.dirty_check_button(
        verb_form_v3, cap_v3, cv_v3, "verb_word", word_key="Word", label=gu.ui_label('check_label', lang_sel.value)
    )
    set_sub_cnt_v3(0)
    return (check_btn_v3,)


@app.cell(hide_code=True)
def _(lang_sel, errors_v3, gu):
    # Verb retry-mistakes button
    retry_btn_v3 = gu.retry_mistakes_button(errors_v3(), lang=lang_sel.value)
    return (retry_btn_v3,)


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
