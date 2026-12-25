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

__generated_with = "0.23.14"
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 8 · 03.07.2026: Ch. II Nouns")


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import ConfigStore, eee_topbar
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(
        __file__,
        f"{_ROOT}/ancient_greek/palaestra/ancient_greek.2026.summer/index.tsv",
        ga=f"{_ROOT}/ga.json",
    )
    _TITLES = {"ru": "Древнегреческий язык, начальный уровень", "en": "Ancient Greek, Beginner Level", "el": "Αρχαία Ελληνικά, Επίπεδο Αρχαρίων"}
    eee_topbar(mo, back_url=cfg.index_url(), lang=lang_sel.value, titles=_TITLES,
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_07_03/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    # Δίδαγμα 8 · Κεφάλαιον II
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": r"""
    # Δίδαγμα 8 · Κεφάλαιον II
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": r"""
    # Δίδαγμα 8 · Κεφάλαιον II
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## Проверка домашнего задания · Κεφ. II — τέλος

    Ответы к упражнениям начала II главы:

    [κεφΙΙ(0)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφΙΙ(0)_ἀσκήματα(τέλος).pdf)
    """, "en": fr"""
    ## Homework check · Κεφ. II — τέλος

    Answers to the exercises at the beginning of chapter II:

    [κεφΙΙ(0)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφΙΙ(0)_ἀσκήματα(τέλος).pdf)
    """, "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · Κεφ. II — τέλος

    Απαντήσεις στις ασκήσεις της αρχής του δεύτερου κεφαλαίου:

    [κεφΙΙ(0)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφΙΙ(0)_ἀσκήματα(τέλος).pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ δευτέρα κλίσις · II склонение (о-основа)

    | ἡ πτῶσις | τὸ ἄρθρον | ὁ ἀγρός | τὰ ἄρθρα | οἱ ἀγροί |
    |:---------|:---------:|:-------:|:--------:|:--------:|
    | ὀνομαστική | ὁ | ἀγρ**ός** | οἱ | ἀγρ**οί** |
    | αἰτιατική *(ποῖ; πρός)* | τόν | ἀγρ**όν** | τούς | ἀγρ**ούς** |
    | γενική *(πόθεν; ἐκ/ἐξ)* | τοῦ | ἀγρ**οῦ** | τῶν | ἀγρ**ῶν** |
    | δοτική *(ποῦ; ἐν + ὑπό)* | τῷ | ἀγρ**ῷ** | τοῖς | ἀγρ**οῖς** |

    > *ὁ Δ. βαδίζει πρὸς τὸν ἀγρόν.* (ποῖ → αἰτιατική)
    > *ὁ δοῦλος μένει πρὸς τῷ ἀγρῷ.* (ποῦ → δοτική)
    """, "en": r"""
    ## ἡ δευτέρα κλίσις · Second declension (o-stem)

    | ἡ πτῶσις | τὸ ἄρθρον | ὁ ἀγρός | τὰ ἄρθρα | οἱ ἀγροί |
    |:---------|:---------:|:-------:|:--------:|:--------:|
    | ὀνομαστική | ὁ | ἀγρ**ός** | οἱ | ἀγρ**οί** |
    | αἰτιατική *(ποῖ; πρός)* | τόν | ἀγρ**όν** | τούς | ἀγρ**ούς** |
    | γενική *(πόθεν; ἐκ/ἐξ)* | τοῦ | ἀγρ**οῦ** | τῶν | ἀγρ**ῶν** |
    | δοτική *(ποῦ; ἐν + ὑπό)* | τῷ | ἀγρ**ῷ** | τοῖς | ἀγρ**οῖς** |

    > *ὁ Δ. βαδίζει πρὸς τὸν ἀγρόν.* (ποῖ → αἰτιατική)
    > *ὁ δοῦλος μένει πρὸς τῷ ἀγρῷ.* (ποῦ → δοτική)
    """, "el": r"""
    ## ἡ δευτέρα κλίσις · 2η κλίση (ο-θέμα)

    | ἡ πτῶσις | τὸ ἄρθρον | ὁ ἀγρός | τὰ ἄρθρα | οἱ ἀγροί |
    |:---------|:---------:|:-------:|:--------:|:--------:|
    | ὀνομαστική | ὁ | ἀγρ**ός** | οἱ | ἀγρ**οί** |
    | αἰτιατική *(ποῖ; πρός)* | τόν | ἀγρ**όν** | τούς | ἀγρ**ούς** |
    | γενική *(πόθεν; ἐκ/ἐξ)* | τοῦ | ἀγρ**οῦ** | τῶν | ἀγρ**ῶν** |
    | δοτική *(ποῦ; ἐν + ὑπό)* | τῷ | ἀγρ**ῷ** | τοῖς | ἀγρ**οῖς** |

    > *ὁ Δ. βαδίζει πρὸς τὸν ἀγρόν.* (ποῖ → αἰτιατική)
    > *ὁ δοῦλος μένει πρὸς τῷ ἀγρῷ.* (ποῦ → δοτική)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## πολύς · μέγας · Неправильные формы

    | | ὀνομαστική | αἰτιατική |
    |:--|:--:|:--:|
    | **πολύς** | πολύς | **πολύν** / (ἱκανόν) |
    | **μέγας** | μέγας | **μέγαν** |

    > *φέρει **μέγαν** λίθον ἐκ τοῦ ἀγροῦ* — несёт большой камень с поля.
    > *παρέχει σῖτον οὐ **πολύν**, ἀλλὰ **ἱκανόν*** — даёт зерна не много, но достаточно.

    ## Ποῦ; / Πόθεν; / Ποῖ; · Сводная таблица

    | вопрос | семантика | падеж | предлог |
    |:-------|:----------|:-----:|:-------:|
    | **Ποῦ;** — где? | место (τόπος) | δοτική | ἐν, ὑπό, πρός |
    | **Πόθεν;** — откуда? | происхождение (γένεσις) | γενική | ἐκ, ἀπό |
    | **Ποῖ;** — куда? | движение (κίνησις) | αἰτιατική | πρός, εἰς |
    """, "en": r"""
    ## πολύς · μέγας · Irregular forms

    | | ὀνομαστική | αἰτιατική |
    |:--|:--:|:--:|
    | **πολύς** | πολύς | **πολύν** / (ἱκανόν) |
    | **μέγας** | μέγας | **μέγαν** |

    > *φέρει **μέγαν** λίθον ἐκ τοῦ ἀγροῦ* — carries a large stone from the field.
    > *παρέχει σῖτον οὐ **πολύν**, ἀλλὰ **ἱκανόν*** — gives not many grains, but enough.

    ## Ποῦ; / Πόθεν; / Ποῖ; · Summary table

    | question | semantics | case | preposition |
    |:-------|:----------|:-----:|:-------:|
    | **Ποῦ;** — where? | place (τόπος) | δοτική | ἐν, ὑπό, πρός |
    | **Πόθεν;** — from where? | origin (γένεσις) | γενική | ἐκ, ἀπό |
    | **Ποῖ;** — where to? | motion (κίνησις) | αἰτιατική | πρός, εἰς |
    """, "el": r"""
    ## πολύς · μέγας · Ανώμαλοι τύποι

    | | ὀνομαστική | αἰτιατική |
    |:--|:--:|:--:|
    | **πολύς** | πολύς | **πολύν** / (ἱκανόν) |
    | **μέγας** | μέγας | **μέγαν** |

    > *φέρει **μέγαν** λίθον ἐκ τοῦ ἀγροῦ* — κουβαλά μια μεγάλη πέτρα από το χωράφι.
    > *παρέχει σῖτον οὐ **πολύν**, ἀλλὰ **ἱκανόν*** — δίνει όχι πολλά σιτηρά, αλλά αρκετά.

    ## Ποῦ; / Πόθεν; / Ποῖ; · Συνοπτικός πίνακας

    | ερώτηση | σημασιολογία | πτώση | πρόθεση |
    |:-------|:----------|:-----:|:-------:|
    | **Ποῦ;** — πού; | χώρος (τόπος) | δοτική | ἐν, ὑπό, πρός |
    | **Πόθεν;** — από πού; | προέλευση (γένεσις) | γενική | ἐκ, ἀπό |
    | **Ποῖ;** — προς πού; | κίνηση (κίνησις) | αἰτιατική | πρός, εἰς |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ὅς, ἥ, ὅ · Относительное местоимение

    Вводит придаточное определительное:

    > *ὁ ἥλιος = σῶμα ἐν τῷ οὐρανῷ, **ὃ** φλέγει καὶ τοὺς γεωργοὺς κατατρίβει.*
    > «Солнце — небесное тело, **которое** жжёт и изнуряет земледельцев.»

    Согласуется с антецедентом в роде и числе, падеж определяется ролью в придаточном.
    """, "en": r"""
    ## ὅς, ἥ, ὅ · Relative pronoun

    Introduces a relative clause:

    > *ὁ ἥλιος = σῶμα ἐν τῷ οὐρανῷ, **ὃ** φλέγει καὶ τοὺς γεωργοὺς κατατρίβει.*
    > “The sun is a heavenly body **which** burns and wears out the farmers.”

    It agrees with its antecedent in gender and number; its case is determined by its role in the relative clause.
    """, "el": r"""
    ## ὅς, ἥ, ὅ · Αναφορική αντωνυμία

    Εισάγει δευτερεύουσα αναφορική πρόταση:

    > *ὁ ἥλιος = σῶμα ἐν τῷ οὐρανῷ, **ὃ** φλέγει καὶ τοὺς γεωργοὺς κατατρίβει.*
    > «Ο ήλιος είναι ουράνιο σώμα, **το οποίο** καίει και εξαντλεί τους γεωργούς.»

    Συμφωνεί στο γένος και στον αριθμό με τον όρο στον οποίο αναφέρεται· η πτώση καθορίζεται από τον ρόλο του στη δευτερεύουσα πρόταση.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## μέν · δέ · Противопоставление

    **μέν … δέ** — «с одной стороны … с другой / а»:

    > *ὁ **μὲν** δεσπότης πονεῖ, ὁ **δὲ** δοῦλος ἡσυχάζει.*
    > «Хозяин трудится, а раб отдыхает.»

    > *μικρὸς **μὲν** ὁ ἀγρός ἐστιν, **ἀλλ'** ὁ ἄνθρωπος ἰσχυρός.*

    **μέν** и **δέ** не обязаны стоять в одном предложении: ответное **δέ** может
    прийти и в следующей фразе.

    **Ἥλιος:**

    | | глагол |
    |:--|:--|
    | πρῶτον μέν | **ἀνατέλλει** — восходит |
    | ἔπειτα δέ | **φλέγει καὶ κατατρίβει** — жжёт и изнуряет |
    | τέλος δέ | **καταδύνει** — заходит |

    *ἡ ἀνατολή, -ῆς* (восход, восток) ↔ *ἡ δύσις, -εως* (закат, запад)
    """, "en": r"""
    ## μέν · δέ · Contrast

    **μέν … δέ** — “on the one hand … on the other / but”:

    > *ὁ **μὲν** δεσπότης πονεῖ, ὁ **δὲ** δοῦλος ἡσυχάζει.*
    > “The master works, while the slave rests.”

    > *μικρὸς **μὲν** ὁ ἀγρός ἐστιν, **ἀλλ'** ὁ ἄνθρωπος ἰσχυρός.*

    **μέν** and **δέ** do not have to stand in one sentence: the answering **δέ** can
    come in the next phrase.

    **Ἥλιος:**

    | | verb |
    |:--|:--|
    | πρῶτον μέν | **ἀνατέλλει** — rises |
    | ἔπειτα δέ | **φλέγει καὶ κατατρίβει** — burns and wears out |
    | τέλος δέ | **καταδύνει** — sets |

    *ἡ ἀνατολή, -ῆς* (sunrise, east) ↔ *ἡ δύσις, -εως* (sunset, west)
    """, "el": r"""
    ## μέν · δέ · Αντίθεση

    **μέν … δέ** — «από τη μία μεριά … από την άλλη / αλλά»:

    > *ὁ **μὲν** δεσπότης πονεῖ, ὁ **δὲ** δοῦλος ἡσυχάζει.*
    > «Ο κύριος δουλεύει, ενώ ο δούλος ξεκουράζεται.»

    > *μικρὸς **μὲν** ὁ ἀγρός ἐστιν, **ἀλλ'** ὁ ἄνθρωπος ἰσχυρός.*

    Το **μέν** και το **δέ** δεν χρειάζεται να είναι στην ίδια πρόταση: το απαντητικό **δέ** μπορεί
    να έρθει στην επόμενη φράση.

    **Ἥλιος:**

    | | ρήμα |
    |:--|:--|
    | πρῶτον μέν | **ἀνατέλλει** — ανατέλλει |
    | ἔπειτα δέ | **φλέγει καὶ κατατρίβει** — καίει και εξαντλεί |
    | τέλος δέ | **καταδύνει** — δύει |

    *ἡ ἀνατολή, -ῆς* (ανατολή, ανατολικά) ↔ *ἡ δύσις, -εως* (δύση, δυτικά)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Связки, причина, слитные глаголы

    **Ударение у слитных глаголов** — не на привычном месте:
    обычные *ἐκβαίνει, καθεύδει*, но слитные *καλεῖ, πονεῖ*.

    **Связки** (перечисление): *Α, Β, Γ* или *Α καὶ Β καὶ Γ*.
    Как по-русски («папа, мама и я») — нельзя.

    **Причинно-следственная связь:** *γάρ … οὖν*.
    """, "en": r"""
    ## Connectives, cause, contract verbs

    **Accent of contract verbs** — not in the usual place:
    the regular ones *ἐκβαίνει, καθεύδει*, but the contract verbs *καλεῖ, πονεῖ*.

    **Connectives** (enumeration): *Α, Β, Γ* or *Α καὶ Β καὶ Γ*.
    Not as in Russian (“papa, mama and I”) — not allowed.

    **Cause and effect:** *γάρ … οὖν*.
    """, "el": r"""
    ## Σύνδεσμοι, αιτία, συναιρετικά ρήματα

    **Ο τόνος των συναιρετικών ρημάτων** — δεν βρίσκεται στη συνηθισμένη θέση:
    τα κανονικά *ἐκβαίνει, καθεύδει*, αλλά τα συναιρετικά *καλεῖ, πονεῖ*.

    **Σύνδεσμοι** (απαρίθμηση): *Α, Β, Γ* ή *Α καὶ Β καὶ Γ*.
    Όχι όπως στα ρωσικά («μπαμπάς, μαμά και εγώ») — δεν επιτρέπεται.

    **Αιτιώδης σχέση:** *γάρ … οὖν*.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Λέξεις · Words, words

    **οὕτω** — так (наречие): *μὴ οὕτω χαλεπός! · μὴ οὕτω ἀργός!*

    **οὐ μόνον …, ἀλλὰ καὶ …** — не только …, но и …

    **ἔτι** — ещё (сплю) · **οὐκέτι** — уже не (*no longer*) · **οὔπω** — ещё не

    Энклитики — ударение на втором слоге.
    """, "en": r"""
    ## Λέξεις · Words, words

    **οὕτω** — so (adverb): *μὴ οὕτω χαλεπός! · μὴ οὕτω ἀργός!*

    **οὐ μόνον …, ἀλλὰ καὶ …** — not only …, but also …

    **ἔτι** — still (I am sleeping) · **οὐκέτι** — *no longer* · **οὔπω** — not yet

    Enclitics — the accent falls on the second syllable.
    """, "el": r"""
    ## Λέξεις · Λόγια, λόγια

    **οὕτω** — έτσι (επίρρημα): *μὴ οὕτω χαλεπός! · μὴ οὕτω ἀργός!*

    **οὐ μόνον …, ἀλλὰ καὶ …** — όχι μόνο …, αλλά και …

    **ἔτι** — ακόμη (κοιμάμαι) · **οὐκέτι** — *όχι πια* · **οὔπω** — όχι ακόμη

    Εγκλιτικές — ο τόνος στη δεύτερη συλλαβή.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    for _pdf in (
        'κεφΙΙ(1).pdf',
        'Κεφ.II(2)_μετάφρασις.pdf',
        'Κεφ.II(1)_μετάφρασις_τέλος.pdf',
        'κεφΙΙ(0)_ἀσκήματα(τέλος).pdf',
        'Athenaze_2_vocabula.pdf',
        'CONSPECTVS GRAMMATICVS II_graecus.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    for _f in (f"cap2_nouns_{lang_sel.value}.tsv", f"cap2_adjectives_{lang_sel.value}.tsv", f"nouns_{lang_sel.value}.tsv", f"adjectives_{lang_sel.value}.tsv"):
        gu.ensure_file(_f, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu, mo):
    _nouns = gu.load_vocab_table(f"nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _adj = gu.load_vocab_table(f"adjectives_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    mo.vstack([
        mo.md({"ru": "## Νέαι λέξεις · Новые слова", "en": "## Νέαι λέξεις · New words", "el": "## Νέαι λέξεις · Νέες λέξεις"}[lang_sel.value]),
        mo.md({"ru": "**Nomina substantiva (существительные):**", "en": "**Nomina substantiva (nouns):**", "el": "**Nomina substantiva (ουσιαστικά):**"}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
        mo.md({"ru": "**Nomina adiectiva (прилагательные):**", "en": "**Nomina adiectiva (adjectives):**", "el": "**Nomina adiectiva (επίθετα):**"}[lang_sel.value]),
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
def _(lang_sel, set_cv_c, set_remaining_c, set_history_c, set_future_c, set_restore_entry_c, set_cv_w, set_remaining_w, set_history_w, set_future_w, set_restore_entry_w, set_w4t_n3, WORDS_NOUN_N3, set_hist_n3, set_msg_n3, set_cap_n3, set_entered_n3, set_errors_n3, set_w4t_adj6, WORDS_ADJ_ADJ6, set_hist_adj6, set_msg_adj6, set_cap_adj6, set_entered_adj6, set_errors_adj6, set_cv_a, set_remaining_a, set_history_a, set_future_a, set_restore_entry_a, set_cv_aw, set_remaining_aw, set_history_aw, set_future_aw, set_restore_entry_aw):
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
    set_w4t_n3(list(WORDS_NOUN_N3))
    set_hist_n3([])
    set_msg_n3("")
    set_cap_n3(None)
    set_entered_n3({})
    set_errors_n3({})
    set_w4t_adj6(list(WORDS_ADJ_ADJ6))
    set_hist_adj6([])
    set_msg_adj6("")
    set_cap_adj6(None)
    set_entered_adj6({})
    set_errors_adj6({})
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
        title={"ru": '## Упражнение 1 · Выбрать слово', "en": '## Exercise 1 · Choose the word', "el": '## Άσκηση 1 · Επιλέξτε τη λέξη'}[lang_sel.value],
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
        title={"ru": '## Упражнение 2 · Написать греческое слово', "en": '## Exercise 2 · Write the Greek word', "el": '## Άσκηση 2 · Γράψτε την ελληνική λέξη'}[lang_sel.value],
        comment={"ru": 'Для ввода используйте **polytonic Greek keyboard** или кнопки диакритики ниже (нажмите «Кнопки диакритики», чтобы их показать).<br>**Как пользоваться:** нажмите кнопку знака диакритики → введите гласную → знак применится. Нажмите повторно или введите согласную — снимается.', "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed.', "el": 'Για να γράψετε, χρησιμοποιήστε το **πολυτονικό πληκτρολόγιο** ή τα κουμπιά των διακριτικών παρακάτω (πατήστε «Κουμπιά διακριτικών» για να εμφανιστούν).<br>**Πώς χρησιμοποιείται:** πατήστε ένα κουμπί διακριτικού → γράψτε φωνήεν → εφαρμόζεται το σημάδι. Πατήστε ξανά ή γράψτε σύμφωνο — το σημάδι αφαιρείται.'}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": """
    ## Склонение существительных · II-е склонение (о-основа)
    """, "en": """
    ## Noun declension · Second declension (o-stem)
    """, "el": """
    ## Κλίση των ουσιαστικών · 2η κλίση (ο-θέμα)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    WORDS_NOUN_N3 = [
        {"Word": w["form"], "Translation": w["meaning"]}
        for w in gu.load_vocab_tsv(f"cap2_nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    ]
    return (WORDS_NOUN_N3,)


@app.cell(hide_code=True)
def _(lang_sel, WORDS_NOUN_N3, mo):
    w4t_n3, set_w4t_n3 = mo.state(list(WORDS_NOUN_N3))
    hist_n3, set_hist_n3 = mo.state([])
    msg_n3, set_msg_n3 = mo.state("")
    cap_n3, set_cap_n3 = mo.state(None)
    entered_n3, set_entered_n3 = mo.state({})
    sub_cnt_n3, set_sub_cnt_n3 = mo.state(0)
    prev_cnt_n3, set_prev_cnt_n3 = mo.state(0)
    nxt_cnt_n3, set_nxt_cnt_n3 = mo.state(0)
    restart_cnt_n3, set_restart_cnt_n3 = mo.state(0)
    entercnt_n3, set_entercnt_n3 = mo.state(0)
    errors_n3, set_errors_n3 = mo.state({})
    retry_cnt_n3, set_retry_cnt_n3 = mo.state(0)
    return (
        cap_n3,
        entercnt_n3,
        entered_n3,
        errors_n3,
        hist_n3,
        msg_n3,
        nxt_cnt_n3,
        prev_cnt_n3,
        restart_cnt_n3,
        retry_cnt_n3,
        set_cap_n3,
        set_entercnt_n3,
        set_entered_n3,
        set_errors_n3,
        set_hist_n3,
        set_msg_n3,
        set_nxt_cnt_n3,
        set_prev_cnt_n3,
        set_restart_cnt_n3,
        set_retry_cnt_n3,
        set_sub_cnt_n3,
        set_w4t_n3,
        sub_cnt_n3,
        w4t_n3,
    )


@app.cell(hide_code=True)
def _(lang_sel, 
    entered_n3,
    gu,
    hist_n3,
    set_entercnt_n3,
    set_nxt_cnt_n3,
    set_prev_cnt_n3,
    w4t_n3,
):
    cv_n3 = w4t_n3()[0] if w4t_n3() else None
    _, _, noun_meta_n3 = gu.create_noun_test_ui([cv_n3] if cv_n3 else [], lang=lang_sel.value)
    _ac_n3 = getattr(noun_meta_n3, "active_cases", [])
    _entered_form_n3 = entered_n3().get(cv_n3["Word"]) if cv_n3 else None
    noun_form_n3, prev_btn_n3, nxt_btn_n3, restart_btn_n3 = gu.paradigm_drill_widgets(
        labels=[f"{n} {c}:" for n, c in _ac_n3],
        values=_entered_form_n3,
        history_len=len(hist_n3()),
        remaining_len=len(w4t_n3()),
        next_label=gu.ui_label('next_label', lang_sel.value),
        prev_label=gu.ui_label('prev_label', lang_sel.value),
        lang=lang_sel.value,
    )
    set_prev_cnt_n3(0)
    set_nxt_cnt_n3(0)
    set_entercnt_n3(0)
    return (
        cv_n3,
        noun_form_n3,
        noun_meta_n3,
        nxt_btn_n3,
        prev_btn_n3,
        restart_btn_n3,
    )


@app.cell(hide_code=True)
def _(lang_sel, 
    WORDS_NOUN_N3,
    cap_n3,
    check_btn_n3,
    cv_n3,
    entercnt_n3,
    entered_n3,
    errors_n3,
    gu,
    hist_n3,
    msg_n3,
    noun_form_n3,
    noun_meta_n3,
    nxt_btn_n3,
    nxt_cnt_n3,
    prev_btn_n3,
    prev_cnt_n3,
    restart_btn_n3,
    restart_cnt_n3,
    retry_btn_n3,
    retry_cnt_n3,
    set_cap_n3,
    set_entercnt_n3,
    set_entered_n3,
    set_errors_n3,
    set_hist_n3,
    set_msg_n3,
    set_nxt_cnt_n3,
    set_prev_cnt_n3,
    set_restart_cnt_n3,
    set_retry_cnt_n3,
    set_sub_cnt_n3,
    set_w4t_n3,
    sub_cnt_n3,
    w4t_n3,
):
    gu.noun_paradigm_drill_form(
        w4t_n3, set_w4t_n3, hist_n3, set_hist_n3, msg_n3, set_msg_n3,
        cap_n3, set_cap_n3, entered_n3, set_entered_n3,
        sub_cnt_n3, set_sub_cnt_n3, prev_cnt_n3, set_prev_cnt_n3,
        nxt_cnt_n3, set_nxt_cnt_n3, entercnt_n3, set_entercnt_n3,
        restart_cnt_n3, set_restart_cnt_n3,
        cv_n3, noun_form_n3, check_btn_n3, prev_btn_n3, nxt_btn_n3, restart_btn_n3,
        vocab=WORDS_NOUN_N3,
        noun_meta=noun_meta_n3,
        word_key="Word",
        meaning_key="Translation",
        meaning_label=gu.ui_label('trans_selector_label', lang_sel.value),
        title={"ru": "## Упражнение 3 · Склонение существительных", "en": "## Exercise 3 · Noun declension", "el": "## Άσκηση 3 · Κλίση των ουσιαστικών"}[lang_sel.value],
        done_message=gu.ui_label('test1_done', lang_sel.value),
        get_errors=errors_n3, set_errors=set_errors_n3,
        get_retry_cnt=retry_cnt_n3, set_retry_cnt=set_retry_cnt_n3,
        retry_btn=retry_btn_n3,
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": """
    ## Склонение прилагательных
    """, "en": """
    ## Adjective declension
    """, "el": """
    ## Κλίση των επιθέτων
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    WORDS_ADJ_ADJ6 = [
        {"Word": w["form"], "Translation": w["meaning"]}
        for w in gu.load_vocab_tsv(f"cap2_adjectives_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    ]
    return (WORDS_ADJ_ADJ6,)


@app.cell(hide_code=True)
def _(lang_sel, WORDS_ADJ_ADJ6, mo):
    w4t_adj6, set_w4t_adj6 = mo.state(list(WORDS_ADJ_ADJ6))
    hist_adj6, set_hist_adj6 = mo.state([])
    msg_adj6, set_msg_adj6 = mo.state("")
    cap_adj6, set_cap_adj6 = mo.state(None)
    entered_adj6, set_entered_adj6 = mo.state({})
    sub_cnt_adj6, set_sub_cnt_adj6 = mo.state(0)
    prev_cnt_adj6, set_prev_cnt_adj6 = mo.state(0)
    nxt_cnt_adj6, set_nxt_cnt_adj6 = mo.state(0)
    restart_cnt_adj6, set_restart_cnt_adj6 = mo.state(0)
    entercnt_adj6, set_entercnt_adj6 = mo.state(0)
    errors_adj6, set_errors_adj6 = mo.state({})
    retry_cnt_adj6, set_retry_cnt_adj6 = mo.state(0)
    return (
        cap_adj6,
        entercnt_adj6,
        entered_adj6,
        errors_adj6,
        hist_adj6,
        msg_adj6,
        nxt_cnt_adj6,
        prev_cnt_adj6,
        restart_cnt_adj6,
        retry_cnt_adj6,
        set_cap_adj6,
        set_entercnt_adj6,
        set_entered_adj6,
        set_errors_adj6,
        set_hist_adj6,
        set_msg_adj6,
        set_nxt_cnt_adj6,
        set_prev_cnt_adj6,
        set_restart_cnt_adj6,
        set_retry_cnt_adj6,
        set_sub_cnt_adj6,
        set_w4t_adj6,
        sub_cnt_adj6,
        w4t_adj6,
    )


@app.cell(hide_code=True)
def _(lang_sel, 
    entered_adj6,
    gu,
    hist_adj6,
    set_entercnt_adj6,
    set_nxt_cnt_adj6,
    set_prev_cnt_adj6,
    w4t_adj6,
):
    cv_adj6 = w4t_adj6()[0] if w4t_adj6() else None
    adj_meta_adj6 = gu.adjective_drill_meta(cv_adj6["Word"], "simple") if cv_adj6 else None
    _adj_labels_adj6 = gu.adjective_slot_labels("simple", lang=lang_sel.value, active_slots=adj_meta_adj6.active_slots if adj_meta_adj6 else None)
    _entered_form_adj6 = entered_adj6().get(cv_adj6["Word"]) if cv_adj6 else None
    adj_form_adj6, prev_btn_adj6, nxt_btn_adj6, restart_btn_adj6 = gu.paradigm_drill_widgets(
        labels=_adj_labels_adj6,
        values=_entered_form_adj6,
        history_len=len(hist_adj6()),
        remaining_len=len(w4t_adj6()),
        next_label=gu.ui_label('next_label', lang_sel.value),
        prev_label=gu.ui_label('prev_label', lang_sel.value),
        lang=lang_sel.value,
    )
    set_prev_cnt_adj6(0)
    set_nxt_cnt_adj6(0)
    set_entercnt_adj6(0)
    return (
        adj_form_adj6,
        adj_meta_adj6,
        cv_adj6,
        nxt_btn_adj6,
        prev_btn_adj6,
        restart_btn_adj6,
    )


@app.cell(hide_code=True)
def _(lang_sel, 
    WORDS_ADJ_ADJ6,
    adj_form_adj6,
    adj_meta_adj6,
    cap_adj6,
    check_btn_adj6,
    cv_adj6,
    entercnt_adj6,
    entered_adj6,
    errors_adj6,
    gu,
    hist_adj6,
    msg_adj6,
    nxt_btn_adj6,
    nxt_cnt_adj6,
    prev_btn_adj6,
    prev_cnt_adj6,
    restart_btn_adj6,
    restart_cnt_adj6,
    retry_btn_adj6,
    retry_cnt_adj6,
    set_cap_adj6,
    set_entercnt_adj6,
    set_entered_adj6,
    set_errors_adj6,
    set_hist_adj6,
    set_msg_adj6,
    set_nxt_cnt_adj6,
    set_prev_cnt_adj6,
    set_restart_cnt_adj6,
    set_retry_cnt_adj6,
    set_sub_cnt_adj6,
    set_w4t_adj6,
    sub_cnt_adj6,
    w4t_adj6,
):
    gu.adjective_paradigm_drill_form(
        w4t_adj6, set_w4t_adj6, hist_adj6, set_hist_adj6, msg_adj6, set_msg_adj6,
        cap_adj6, set_cap_adj6, entered_adj6, set_entered_adj6,
        sub_cnt_adj6, set_sub_cnt_adj6, prev_cnt_adj6, set_prev_cnt_adj6,
        nxt_cnt_adj6, set_nxt_cnt_adj6, entercnt_adj6, set_entercnt_adj6,
        restart_cnt_adj6, set_restart_cnt_adj6,
        cv_adj6, adj_form_adj6, check_btn_adj6, prev_btn_adj6, nxt_btn_adj6, restart_btn_adj6,
        vocab=WORDS_ADJ_ADJ6,
        adj_meta=adj_meta_adj6,
        mode="simple",
        word_key="Word",
        meaning_key="Translation",
        meaning_label=gu.ui_label('trans_selector_label', lang_sel.value),
        title={"ru": "## Упражнение 4 · Склонение прилагательных", "en": "## Exercise 4 · Adjective declension", "el": "## Άσκηση 4 · Κλίση των επιθέτων"}[lang_sel.value],
        done_message=gu.ui_label('test3_done', lang_sel.value),
        get_errors=errors_adj6, set_errors=set_errors_adj6,
        get_retry_cnt=retry_cnt_adj6, set_retry_cnt=set_retry_cnt_adj6,
        retry_btn=retry_btn_adj6,
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": f"""
    ## τὸ προστεταγμένον · Домашнее задание

    1. **αὖθις ἀναγιγνώσκετε** — ещё раз перечитайте начало второй главы (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), упражнения ко второму уроку:
       - **2.1 + 2.2** — заполните (γεμίζετε)
       - **2.3 + 2.4** — впишите правильные окончания (склонение и спряжение)

    3. **ἀσκήματα ποιεῖτε** из файла [Κεφ.II(2)\\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(2)_μετάφρασις.pdf)
    """, "en": f"""
    ## τὸ προστεταγμένον · Homework

    1. **αὖθις ἀναγιγνώσκετε** — reread the beginning of the second chapter once more (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), exercises for the second lesson:
       - **2.1 + 2.2** — fill in (γεμίζετε)
       - **2.3 + 2.4** — write the correct endings (declension and conjugation)

    3. **ἀσκήματα ποιεῖτε** from the file [Κεφ.II(2)\\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(2)_μετάφρασις.pdf)
    """, "el": f"""
    ## τὸ προστεταγμένον · Εργασία για το σπίτι

    1. **αὖθις ἀναγιγνώσκετε** — ξαναδιαβάστε την αρχή του δεύτερου κεφαλαίου (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), ασκήσεις για το δεύτερο μάθημα:
       - **2.1 + 2.2** — συμπληρώστε (γεμίζετε)
       - **2.3 + 2.4** — γράψτε τις σωστές καταλήξεις (κλίση και συζυγία)

    3. **ἀσκήματα ποιεῖτε** από το αρχείο [Κεφ.II(2)\\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(2)_μετάφρασις.pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": f"""
    ## Весь словарь Athenaze II · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf)
    """, "en": f"""
    ## Full Athenaze II vocabulary · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf)
    """, "el": f"""
    ## Ολόκληρο το λεξιλόγιο του Athenaze II · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf)
    """}[lang_sel.value])
    return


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
def _(lang_sel, VOCAB_WORDS, cv_a, gu, history_a, remaining_a, restore_entry_a):
    _ = cv_a()
    answer_radio_a, next_btn_a, prev_btn_a = gu.word_quiz_widgets(
        cv=cv_a(),
        remaining=remaining_a(),
        vocab=VOCAB_WORDS,
        restore_entry=restore_entry_a(),
        history_len=len(history_a()),
        lang=lang_sel.value,
    )
    return answer_radio_a, next_btn_a, prev_btn_a


@app.cell(hide_code=True)
def _(lang_sel, 
    VOCAB_WORDS,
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
        vocab=VOCAB_WORDS,
        title={"ru": '## Упражнение 5 · Выбрать слово', "en": '## Exercise 5 · Choose the word', "el": '## Άσκηση 5 · Επιλέξτε τη λέξη'}[lang_sel.value],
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
    VOCAB_WORDS,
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
        vocab=VOCAB_WORDS,
        title={"ru": '## Упражнение 6 · Написать греческое слово', "en": '## Exercise 6 · Write the Greek word', "el": '## Άσκηση 6 · Γράψτε την ελληνική λέξη'}[lang_sel.value],
        comment={"ru": 'Для ввода используйте **polytonic Greek keyboard** или кнопки диакритики ниже (нажмите «Кнопки диакритики», чтобы их показать).<br>**Как пользоваться:** нажмите кнопку знака диакритики → введите гласную → знак применится. Нажмите повторно или введите согласную — снимается.', "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed.', "el": 'Για να γράψετε, χρησιμοποιήστε το **πολυτονικό πληκτρολόγιο** ή τα κουμπιά των διακριτικών παρακάτω (πατήστε «Κουμπιά διακριτικών» για να εμφανιστούν).<br>**Πώς χρησιμοποιείται:** πατήστε ένα κουμπί διακριτικού → γράψτε φωνήεν → εφαρμόζεται το σημάδι. Πατήστε ξανά ή γράψτε σύμφωνο — το σημάδι αφαιρείται.'}[lang_sel.value],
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
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md(f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [κεφΙΙ(1).pdf]({NB_REMOTE}/κεφΙΙ(1).pdf) · [Κεφ.II(2)\\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(2)_μετάφρασις.pdf) · [Κεφ.II(1)\\_μετάφρασις\\_τέλος.pdf]({NB_REMOTE}/Κεφ.II(1)_μετάφρασις_τέλος.pdf) · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf) · [CONSPECTVS GRAMMATICVS II.pdf]({NB_REMOTE}/CONSPECTVS GRAMMATICVS II_graecus.pdf)
    """)
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from eee_project import GreekUtils, ANCIENT_GREEK, setup_ancient_greek
    from pathlib import Path as _Path
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_07_03")
    _yamls = [NB_DIR.parent / f"athenaze_{_c}_nouns.yaml" for _c in ("cap1", "cap2")]
    _yamls.append(NB_DIR.parent / "athenaze_cap2_adjs.yaml")
    for _y in _yamls:
        GreekUtils.ensure_file(_y.name, nb_dir=_y.parent, remote_base=cfg.raw_base)
    ag = AncientGreekBackend(lexicons=["pratt", "ltrg", *[str(_y.resolve()) for _y in _yamls]])
    setup_ancient_greek(ag)
    gu = GreekUtils(ag, mo, eee_module=eee, config=ANCIENT_GREEK)
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_07_03/")
    eee_footer(mo, lang=lang_sel.value, prev_url=_prev_url, next_url=_next_url, same_window=True)
    return


@app.cell(hide_code=True)
def _(lang_sel, cap_n3, cv_n3, gu, noun_form_n3, set_sub_cnt_n3):
    check_btn_n3 = gu.dirty_check_button(
        noun_form_n3, cap_n3, cv_n3, "test_word", word_key="Word", label=gu.ui_label('check_label', lang_sel.value)
    )
    set_sub_cnt_n3(0)
    return (check_btn_n3,)


@app.cell(hide_code=True)
def _(lang_sel, errors_n3, gu):
    # Noun retry-mistakes button
    retry_btn_n3 = gu.retry_mistakes_button(errors_n3(), lang=lang_sel.value)
    return (retry_btn_n3,)


@app.cell(hide_code=True)
def _(lang_sel, adj_form_adj6, cap_adj6, cv_adj6, gu, set_sub_cnt_adj6):
    check_btn_adj6 = gu.dirty_check_button(
        adj_form_adj6, cap_adj6, cv_adj6, "adj_word", word_key="Word", label=gu.ui_label('check_label', lang_sel.value)
    )
    set_sub_cnt_adj6(0)
    return (check_btn_adj6,)


@app.cell(hide_code=True)
def _(lang_sel, errors_adj6, gu):
    # Adjective retry-mistakes button
    retry_btn_adj6 = gu.retry_mistakes_button(errors_adj6(), lang=lang_sel.value)
    return (retry_btn_adj6,)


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
