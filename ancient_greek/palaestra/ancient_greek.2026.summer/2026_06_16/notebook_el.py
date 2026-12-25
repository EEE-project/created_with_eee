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
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 3 · 16.06.2026: Verbs and Syntax")


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import ConfigStore, eee_topbar
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(
        __file__,
        f"{_ROOT}/ancient_greek/palaestra/ancient_greek.2026.summer/index.tsv",
        ga=f"{_ROOT}/ga.json",
    )
    _TITLES = {"ru": "", "en": "", "el": "Αρχαία Ελληνικά, Επίπεδο Αρχαρίων"}
    eee_topbar(mo, back_url=cfg.index_url(), lang=lang_sel.value, titles=_TITLES,
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_06_16/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    # Δίδαγμα 3
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": "", "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · τὸ πρῶτον προστεταγμένον

    Αρχείο: [εργασία για το σπίτι+εγκλιτικές+σημειώσεις.pdf]({NB_REMOTE}/дз+энклитики+заметки.pdf)

    **Εργασίες 1–3** — τόνοι στα barytona, oxytona/perispomena, στην υπογραμμισμένη συλλαβή.

    **Εργασίες 4–8** — ὁριστική ↔ προστακτική:

    | ὁριστική | (σύ) | (ὑμεῖς) |
    |:---------|:----:|:-------:|
    | ἀναγιγνώσκω | ἀναγίγνωσκε! | ἀναγιγνώσκετε! |
    | ἀκούω | ἄκουε! | ἀκούετε! |
    | παύω | παῦε! | παύετε! |
    | λέγω | λέγε! | λέγετε! |
    | καταλαμβάνω | καταλάμβανε! | καταλαμβάνετε! |

    Ο τόνος είναι αναδρομικός: βραχεία κατάληξη → 3η συλλαβή από το τέλος· μακρά κατάληξη → 2η συλλαβή από το τέλος.

    εὖ / ὀρθῶς / καλῶς λέγεις, ἀναγιγνώσκεις… — καλά, σωστά μιλάς, διαβάζεις…

    **Εργασία 9** — αντώνυμο: δῆλόν ἐστιν ↔ **ἄδηλόν ἐστιν**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## Ο ΔΙΚΑΙΟΠΟΛΙΣ (α) · Athenaze, Capitolo I, σ. 3

    Δικαιόπολις Ἀθηναῖός ἐστιν· οἰκεῖ δὲ ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις ἀλλὰ
    ἐν τοῖς ἀγροῖς· αὐτουργὸς γάρ ἐστιν.

    Γεωργεῖ οὖν τὸν κλῆρον καὶ πονεῖ ἐν τοῖς ἀγροῖς. Χαλεπὸς δέ ἐστιν ὁ βίος· ὁ
    γὰρ κλῆρός ἐστι μικρός, μακρὸς δὲ ὁ πόνος. Ἀεὶ οὖν πονεῖ ὁ Δικαιόπολις καὶ
    πολλάκις στενάζει καὶ λέγει· «Ὦ Ζεῦ, χαλεπὸς ἐστιν ὁ βίος· ἀπέραντος γάρ
    ἐστιν ὁ πόνος, μικρὸς δὲ ὁ κλῆρος καὶ οὐ πολὺν σῖτον παρέχει.»

    Ἀλλὰ ἰσχυρός ἐστιν ὁ ἄνθρωπος καὶ ἄοκνος· πολλάκις οὖν χαίρει· ἐλεύθερος
    γάρ ἐστι καὶ αὐτουργός· φιλεῖ δὲ τὸν οἶκον. Καλὸς γάρ ἐστιν ὁ κλῆρος καὶ
    σῖτον παρέχει οὐ πολὺν ἀλλὰ ἱκανόν.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## αἱ μεταβολαί · Αλλαγές με τις εγκλιτικές λέξεις

    Η εγκλιτική λέξη προσκολλάται στην προηγούμενη λέξη· σε ορισμένους τύπους εμφανίζεται πρόσθετος τόνος:

    | Τύπος | + τίς | + ἐστί |
    |:----|:-----:|:------:|
    | ὀξύτονον: ἀγρός | ἀγρός τις | ἀγρός ἐστι |
    | **παροξύτονον**: λίθος | λίθος τις | λίθος **ἐστί** |
    | **προπαροξύτονον**: ἄνθρωπος | ἄνθρωπ**ό**ς τις | ἄνθρωπ**ό**ς ἐστι |
    | περισπώμενον: φῶς | φῶς τι | φῶς ἐστι |
    | **προπερισπώμενον**: οἶκος | οἶκ**ό**ς τις | οἶκ**ό**ς ἐστι |

    Αλυσίδα προκλιτικών και εγκλιτικών: εἴ τίς ποτέ μοι εἶπε…

    φῶς = φόος (← φο + ος = 2 μόρες → περισπώμενον όχι στη 2η από το τέλος — ειδική περίπτωση)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(NB_DIR, NB_REMOTE, gu):
    for _pdf in (
        'Athenaze_1_vocabula.pdf',
        'κεφ_Ι(0,5)_ἀσκήματα.pdf',
        'энклитики+немного_алфавита_и_практики_письма.pdf',
        'дз+энклитики+заметки.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu, mo):
    _verbs = gu.load_vocab_table(f"verbs_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _nouns = gu.load_vocab_table(f"nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _adj = gu.load_vocab_table(f"adjectives_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    mo.vstack([
        mo.md({"ru": "", "en": "", "el": "## Capitulum I · Λεξιλόγιο του Athenaze"}[lang_sel.value]),
        mo.md({"ru": "", "en": "", "el": f"Αρχείο: [Athenaze_1_vocabula.pdf]({NB_REMOTE}/Athenaze_1_vocabula.pdf)"}[lang_sel.value]),
        mo.md({"ru": "", "en": "", "el": "**Verba (ρήματα):**"}[lang_sel.value]),
        mo.ui.table(_verbs, selection=None),
        mo.md({"ru": "", "en": "", "el": "**Nomina substantiva (ουσιαστικά, 2η κλίση):**"}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
        mo.md({"ru": "", "en": "", "el": "**Nomina adjectiva (επίθετα):**"}[lang_sel.value]),
        mo.ui.table(_adj, selection=None),
        mo.md({"ru": "", "en": "", "el": r"""
    **Praepositiones · Adverbia · Coniunctiones:**

    | | | |
    |:--|:--|:--|
    | πρός + αιτ. — προς (ad) | ἀεί — πάντα (semper) | ἀλλά — αλλά (sed) |
    | ἐκ + γεν. — από (ex) | μάλα — πολύ (valde) | γάρ — επειδή, αφού (nam) |
    | ἐν + δοτ. — σε, πού; (in) | οὐ/οὐκ/οὐχ — δεν (non) | οὖν — επομένως (ergo) |
    | | οὐκέτι — όχι πια (iam non) | καί — και (et) |
    | | πολλάκις — συχνά (saepe) | ὦ — ω! (o!) |
    | | τέλος — επιτέλους (tandem) | |

    *Locutiones:* δι'ὀλίγου — μετά από λίγο · ἐν ταῖς Ἀθήναις — στην Αθήνα
        """}[lang_sel.value]),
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
        title={"ru": "", "en": "", "el": '## Άσκηση 1 · Επιλέξτε τη λέξη'}[lang_sel.value],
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
        title={"ru": "", "en": "", "el": '## Άσκηση 2 · Γράψτε την ελληνική λέξη'}[lang_sel.value],
        comment={"ru": "", "en": "", "el": 'Για να γράψετε, χρησιμοποιήστε το **πολυτονικό πληκτρολόγιο** ή τα κουμπιά των διακριτικών παρακάτω (πατήστε «Κουμπιά διακριτικών» για να εμφανιστούν).<br>**Πώς χρησιμοποιείται:** πατήστε ένα κουμπί διακριτικού → γράψτε φωνήεν → εφαρμόζεται το σημάδι. Πατήστε ξανά ή γράψτε σύμφωνο — το σημάδι αφαιρείται. Μπορείτε να **συνδυάζετε πολλά διακριτικά** (για παράδειγμα, πνεύμα + τόνος πριν από την πληκτρολόγηση του γράμματος → ἆ).'}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## Ερωτήσεις και απαντήσεις

    **Τίς…; — Ποιος;** → ονομαστική (ὀνομαστική):

    > Τίς ἐστιν ὁ Ἀνδρέας; — ὁ Ἀνδρέας **διδάσκαλός** ἐστιν.
    > Τίς ἐστιν ὁ Δ.; — ὁ Δ. **αὐτουργός** ἐστιν.

    **Ποδαπός…; — Από πού; Τι εθνικότητας;** → ονομαστική:

    > Ποδαπός ἐστιν ὁ Ἀνδρέας; — ὁ Ἀνδρέας **Ῥῶσσός** / **Ἕλλην** / **Ῥωμαῖος** ἐστιν.
    > (Ῥῶσσος ← Ῥωσία, Γερμανός ← Γερμανία, Ἀμερικανός ← Ἀμέρικα…)

    **Ποῦ; — Πού;** → **ἐν** + δοτική (δοτική):

    > Ποῦ οἰκεῖ ὁ Δ.; — ὁ Δ. **ἐν τοῖς ἀγροῖς** οἰκεῖ.

    **Διὰ τί; — Γιατί;** → το μόριο **γάρ** στη δεύτερη θέση:

    > Διὰ τί ὁ Δ. ἐν τοῖς ἀγροῖς οἰκεῖ; — αὐτουργὸς **γάρ** ἐστιν.

    **Ἆρα…; — Άραγε; (ναι/όχι):**

    > Ἆρα Ῥωμαῖός ἐστιν ὁ Δ.;
    > Ναί, αὐτουργός ἐστιν. — Ναι, είναι αγρότης.
    > Οὐδαμῶς, οὐ Ῥωμαῖός ἐστιν, **ἀλλά** Ἀθηναῖος.

    Τα μόρια μπαίνουν **στη δεύτερη θέση** (νόμος του Βάκερναγκελ): γάρ, οὖν.

    *ἡ γὰρ σιωπὴ μαρτυρεῖ τὸ μὴ θελεῖν.* — Επειδή η σιωπή δείχνει την απροθυμία.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": "", "el": fr"""
    ## τὸ δεύτερον προστεταγμένον · Εργασία για το σπίτι

    **1. Ερωτήσεις για Δικαιόπολις** — αρχείο: [κεφ\_Ι(0,5)\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα.pdf)

    Απαντήστε στις ερωτήσεις (και γράψτε ερωτήσεις για τις απαντήσεις):
    - Τίς ἐστιν ὁ Δικαιόπολις;
    - Ποδαπός ἐστιν ὁ Δικαιόπολις;
    - Ποῦ ὁ Δ. οὐκ οἰκεῖ; Ποῦ οἰκεῖ;
    - Διὰ τί οἰκεῖ ὁ Δ. ἐν τοῖς ἀγροῖς;
    - Ἆρα Ῥωμαῖός ἐστιν ὁ Δ.;

    **2. Εγκλιτικές λέξεις** — αρχείο: [εγκλιτικές+λίγα στοιχεία αλφαβήτου και εξάσκηση γραφής.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма.pdf)

    Άσκηση 8: βάλτε την εγκλιτική λέξη και, αν χρειάζεται, διορθώστε τους τόνους.
    - Α) το εγκλιτικό μόριο **τε**
    - Β) η εγκλιτική μορφή του ρήματος **ἐστί**

    Άσκηση αλφαβήτου: βάλτε τις λέξεις σε αλφαβητική σειρά (με μικρά και κεφαλαία γράμματα).

    **3. Λεξιλόγιο** — αρχείο: [Athenaze\_1\_vocabula.pdf]({NB_REMOTE}/Athenaze_1_vocabula.pdf)

    Μάθετε τις λέξεις του Capitulum I (τουλάχιστον τα ρήματα και τα ουσιαστικά).
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": "", "el": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [εργασία για το σπίτι+εγκλιτικές+σημειώσεις.pdf]({NB_REMOTE}/дз+энклитики+заметки.pdf) · [κεφ\\_Ι(0,5)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα.pdf) · [εγκλιτικές+λίγα στοιχεία αλφαβήτου και εξάσκηση γραφής.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма.pdf) · [Athenaze\\_1\\_vocabula.pdf]({NB_REMOTE}/Athenaze_1_vocabula.pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    from eee_project import GreekUtils, ANCIENT_GREEK
    from pathlib import Path as _Path
    gu = GreekUtils(mo_module=mo, config=ANCIENT_GREEK)
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_06_16")
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_06_16/")
    eee_footer(mo, lang=lang_sel.value, prev_url=_prev_url, next_url=_next_url, same_window=True)
    return


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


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
    lang_sel = language_selector(mo, bridge, options={"Ελληνικά": "el"}, default="el")  # eee-split lang=el orig=language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
