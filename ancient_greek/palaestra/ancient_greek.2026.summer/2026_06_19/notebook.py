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
    _TITLES = {"ru": "Древнегреческий язык, начальный уровень", "en": "Ancient Greek, Beginner Level", "el": "Αρχαία Ελληνικά, Επίπεδο Αρχαρίων"}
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
    mo.md({"ru": r"""
    # Δίδαγμα 4
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": r"""
    # Δίδαγμα 4
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": r"""
    # Δίδαγμα 4
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## Проверка домашнего задания · τὸ δεύτερον προστεταγμένον

    ### 1. Вопросы о Δικαιόπολις · [κεφ\_Ι(0,5)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf)

    | Вопрос | Ответ |
    |:-------|:------|
    | Τίς ἐστιν ὁ Δικαιόπολις; | ὁ Δικαιόπολις **αὐτουργός** ἐστιν |
    | Ποδαπός ἐστιν ὁ Δ.; | ὁ Δ. **Ἀθηναῖος** ἐστιν |
    | Ποῦ ὁ Δ. οὐκ οἰκεῖ; Ποῦ οἰκεῖ; | ὁ Δ. οὐκ ἐν ταῖς Ἀθήναις, ἀλλὰ **ἐν τοῖς ἀγροῖς** οἰκεῖ |
    | Διὰ τί οἰκεῖ ἐν τοῖς ἀγροῖς; | αὐτουργὸς **γάρ** ἐστιν |
    | Ἆρα Ῥωμαῖός ἐστιν ὁ Δ.; | οὐδαμῶς — οὐ Ῥωμαῖος, ἀλλὰ **Ἀθηναῖος** ἐστιν |

    ### 2. Энклитики · [энклитики+немного\_алфавита\_и\_практики\_письма\_τέλος.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)

    Файл с ответами на упражнение 8 и задание на алфавит.
    """, "en": fr"""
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
    """, "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · τὸ δεύτερον προστεταγμένον

    ### 1. Ερωτήσεις για Δικαιόπολις · [κεφ\_Ι(0,5)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf)

    | Ερώτηση | Απάντηση |
    |:-------|:------|
    | Τίς ἐστιν ὁ Δικαιόπολις; | ὁ Δικαιόπολις **αὐτουργός** ἐστιν |
    | Ποδαπός ἐστιν ὁ Δ.; | ὁ Δ. **Ἀθηναῖος** ἐστιν |
    | Ποῦ ὁ Δ. οὐκ οἰκεῖ; Ποῦ οἰκεῖ; | ὁ Δ. οὐκ ἐν ταῖς Ἀθήναις, ἀλλὰ **ἐν τοῖς ἀγροῖς** οἰκεῖ |
    | Διὰ τί οἰκεῖ ἐν τοῖς ἀγροῖς; | αὐτουργὸς **γάρ** ἐστιν |
    | Ἆρα Ῥωμαῖός ἐστιν ὁ Δ.; | οὐδαμῶς — οὐ Ῥωμαῖος, ἀλλὰ **Ἀθηναῖος** ἐστιν |

    ### 2. Εγκλιτικές λέξεις · [εγκλιτικές+λίγα στοιχεία αλφαβήτου και εξάσκηση γραφής+τελικό.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)

    Αρχείο με τις απαντήσεις της άσκησης 8 και της άσκησης αλφαβήτου.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Ο ΔΙΚΑΙΟΠΟΛΙΣ (α) · Athenaze, Capitolo I, стр. 3

    Δικαιόπολις Ἀθηναῖός ἐστιν· οἰκεῖ δὲ ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις ἀλλὰ
    ἐν τοῖς ἀγροῖς· αὐτουργὸς γάρ ἐστιν.

    Γεωργεῖ οὖν τὸν κλῆρον καὶ πονεῖ ἐν τοῖς ἀγροῖς. Χαλεπὸς δέ ἐστιν ὁ βίος· ὁ
    γὰρ κλῆρός ἐστι μικρός, μακρὸς δὲ ὁ πόνος. Ἀεὶ οὖν πονεῖ ὁ Δικαιόπολις καὶ
    πολλάκις στενάζει καὶ λέγει· «Ὦ Ζεῦ, χαλεπὸς ἐστιν ὁ βίος· ἀπέραντος γάρ
    ἐστιν ὁ πόνος, μικρὸς δὲ ὁ κλῆρος καὶ οὐ πολὺν σῖτον παρέχει.»

    Ἀλλὰ ἰσχυρός ἐστιν ὁ ἄνθρωπος καὶ ἄοκνος· πολλάκις οὖν χαίρει· ἐλεύθερος
    γάρ ἐστι καὶ αὐτουργός· φιλεῖ δὲ τὸν οἶκον. Καλὸς γάρ ἐστιν ὁ κλῆρος καὶ
    σῖτον παρέχει οὐ πολὺν ἀλλὰ ἱκανόν.
    """, "en": r"""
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
    """, "el": r"""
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
    mo.md({"ru": r"""
    ## ἐρωτῶ · Стяжённый глагол (-άω)

    Глагол **ἐρωτάω** («спрашивать») в настоящем времени стягивает -ά- + окончание:

    | | ὁριστική | προστακτική |
    |:--|:--:|:--:|
    | (σύ) | ἐρωτ**ᾷς** | ἐρ**ώ**τα |
    | (ὑμεῖς) | ἐρωτ**ᾶ**τε | ἐρωτ**ᾶ**τε |

    Ударение при стяжении: ἐρ**ώ**ταε → ἐρ**ώ**τα (σύ) — острое; ἐρωτ**ά**ετε → ἐρωτ**ᾶ**τε (ὑμεῖς) — облегчённое.
    """, "en": r"""
    ## ἐρωτῶ · Contracted verb (-άω)

    The verb **ἐρωτάω** (“to ask”) in the present tense contracts -ά- + ending:

    | | ὁριστική | προστακτική |
    |:--|:--:|:--:|
    | (σύ) | ἐρωτ**ᾷς** | ἐρ**ώ**τα |
    | (ὑμεῖς) | ἐρωτ**ᾶ**τε | ἐρωτ**ᾶ**τε |

    Accent in contraction: ἐρ**ώ**ταε → ἐρ**ώ**τα (σύ) — acute; ἐρωτ**ά**ετε → ἐρωτ**ᾶ**τε (ὑμεῖς) — circumflex.
    """, "el": r"""
    ## ἐρωτῶ · Συναιρετικό ρήμα (-άω)

    Το ρήμα **ἐρωτάω** («ρωτώ») στον ενεστώτα συναιρεί -ά- + κατάληξη:

    | | ὁριστική | προστακτική |
    |:--|:--:|:--:|
    | (σύ) | ἐρωτ**ᾷς** | ἐρ**ώ**τα |
    | (ὑμεῖς) | ἐρωτ**ᾶ**τε | ἐρωτ**ᾶ**τε |

    Ο τόνος στη συναίρεση: ἐρ**ώ**ταε → ἐρ**ώ**τα (σύ) — οξεία· ἐρωτ**ά**ετε → ἐρωτ**ᾶ**τε (ὑμεῖς) — περισπωμένη.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἀποκρίνομαι · γίγνομαι · Повелительное среднего залога

    Глаголы **среднего залога** оканчиваются на **-μαι**. Их повелительное наклонение:

    | ὁριστική | (σύ) | (ὑμεῖς) |
    |:---------|:----:|:-------:|
    | ἀποκρίνο**μαι** | ἀποκρίν**ου** | ἀποκρίν**εσθε** |
    | γίγνο**μαι** | γίγν**ου** | γίγν**εσθε** |

    > **γίγνεσθε καλοὶ μαθηταί!** — Будьте хорошими учениками!
    """, "en": r"""
    ## ἀποκρίνομαι · γίγνομαι · Imperative of the middle voice

    Verbs of the **middle voice** end in **-μαι**. Their imperative mood:

    | ὁριστική | (σύ) | (ὑμεῖς) |
    |:---------|:----:|:-------:|
    | ἀποκρίνο**μαι** | ἀποκρίν**ου** | ἀποκρίν**εσθε** |
    | γίγνο**μαι** | γίγν**ου** | γίγν**εσθε** |

    > **γίγνεσθε καλοὶ μαθηταί!** — Be good students!
    """, "el": r"""
    ## ἀποκρίνομαι · γίγνομαι · Προστακτική μέσης φωνής

    Τα ρήματα της **μέσης φωνής** καταλήγουν σε **-μαι**. Η προστακτική τους:

    | ὁριστική | (σύ) | (ὑμεῖς) |
    |:---------|:----:|:-------:|
    | ἀποκρίνο**μαι** | ἀποκρίν**ου** | ἀποκρίν**εσθε** |
    | γίγνο**μαι** | γίγν**ου** | γίγν**εσθε** |

    > **γίγνεσθε καλοὶ μαθηταί!** — Γίνετε καλοί μαθητές!
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἐν τῇ παλαίστρᾳ · В классе

    | | |
    |:--|:--|
    | διδάσκαλος λέγει: | **ἀποκρίνεσθε, ὦ μαθηταί** |
    | οἱ μαθηταὶ λέγουσιν: | **πρῶτον ἐρώτα, ὦ διδάσκαλε!** |

    | Выражение | Перевод |
    |:----------|:--------|
    | συγνώμην ἔχε! | Извини! / Прости! |
    | σύγνωθι! | Прости! (аорист) |
    | τίς μέμνηται; | Кто помнит? |
    | ἐγὼ μέμνημαι! | Я помню! |
    | τίς οἶδε; | Кто знает? |
    | ἐγὼ οἶδα! | Я знаю! |
    """, "en": r"""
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
    """, "el": r"""
    ## ἐν τῇ παλαίστρᾳ · Στην τάξη

    | | |
    |:--|:--|
    | διδάσκαλος λέγει: | **ἀποκρίνεσθε, ὦ μαθηταί** |
    | οἱ μαθηταὶ λέγουσιν: | **πρῶτον ἐρώτα, ὦ διδάσκαλε!** |

    | Έκφραση | Μετάφραση |
    |:----------|:--------|
    | συγνώμην ἔχε! | Συγγνώμη! / Συγχώρεσέ με! |
    | σύγνωθι! | Συγχώρεσε! (αόριστος) |
    | τίς μέμνηται; | Ποιος θυμάται; |
    | ἐγὼ μέμνημαι! | Θυμάμαι! |
    | τίς οἶδε; | Ποιος ξέρει; |
    | ἐγὼ οἶδα! | Ξέρω! |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ὁ αὐτουργός · Гражданин и воин

    Афинский αὐτουργός совмещал три роли:

    - **γεωργός** — земледелец (обрабатывал свой κλῆρος — надел)
    - **πολίτης** — участник политических процессов
    - **στρατιώτης** — солдат-гоплит народного ополчения
    """, "en": r"""
    ## ὁ αὐτουργός · Citizen and soldier

    The Athenian αὐτουργός combined three roles:

    - **γεωργός** — farmer (worked his own κλῆρος — allotment)
    - **πολίτης** — participant in political affairs
    - **στρατιώτης** — hoplite soldier of the citizen militia
    """, "el": r"""
    ## ὁ αὐτουργός · Πολίτης και πολεμιστής

    Ο Αθηναίος αὐτουργός συνδύαζε τρεις ρόλους:

    - **γεωργός** — γεωργός (καλλιεργούσε τον δικό του κλῆρος — το αγροτεμάχιο)
    - **πολίτης** — συμμετέχων στην πολιτική ζωή
    - **στρατιώτης** — στρατιώτης-οπλίτης της λαϊκής πολιτοφυλακής
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ ἀρετή, -ῆς

    «превосходство, доблесть» (Hom. Il.)

    > **Ил. XIII. 275, 277** (Идоменей — Мериону):
    >
    > *οἶδʼ ἀρετὴν οἷός ἐσσι· τί σε χρὴ ταῦτα λέγεσθαι;*
    > *…ἔνθα μάλιστʼ ἀρετὴ διαείδεται ἀνδρῶν*
    >
    > «Ведаю доблесть твою, и об ней говоришь ты напрасно» —
    > «…в засадах опасных мужей открывается доблесть» (Н. И. Гнедич)
    >
    > «Знаю я доблесть твою. Зачем мне о ней говоришь ты? —
    > …Доблесть мужей ведь всего проявляется больше в засадах» (В. В. Вересаев)

    Словообразовательное гнездо (Beekes, *EDG* p. 128):

    | слово | значение | примечание |
    |:------|:---------|:-----------|
    | **ἀρείων** | «лучше, благороднее, доблестнее» | сравнительная степень (Hom. Il.); микен. *a-rjo-a* /arjoha/ |
    | **ἄριστος** | «наилучший» | превосходная степень |
    | **ἀρός** | «польза, выгода» | ἀρός· ὄφελος (Hesych.) |

    И.-е. корень: предположительно *\*h₂erh₁-*.

    Этимология спорна: связь с **ἀρείων** семантически привлекательна, но формально неясна
    (Beekes p. 128). Nikolaev (2005) реконструирует *\*h₂nr-etéh₂-* — от слова «мужчина, герой».
    """, "en": r"""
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
    """, "el": r"""
    ## ἡ ἀρετή, -ῆς

    «υπεροχή, ανδρεία» (Hom. Il.)

    > **Il. XIII. 275, 277** (ο Ιδομενέας προς τον Μηριόνη):
    >
    > *οἶδʼ ἀρετὴν οἷός ἐσσι· τί σε χρὴ ταῦτα λέγεσθαι;*
    > *…ἔνθα μάλιστʼ ἀρετὴ διαείδεται ἀνδρῶν*
    >
    > «Ξέρω την ανδρεία σου και μάταια μιλάς γι' αυτήν» —
    > «…στις επικίνδυνες ενέδρες φανερώνεται η ανδρεία των ανδρών» (N. I. Gnedich)
    >
    > «Ξέρω την ανδρεία σου. Γιατί μου μιλάς για αυτήν; —
    > …η ανδρεία των ανδρών φανερώνεται περισσότερο από όλα στις ενέδρες» (V. V. Veresaev)

    Οικογένεια λέξεων (Beekes, *EDG* p. 128):

    | λέξη | σημασία | παρατήρηση |
    |:------|:---------|:-----------|
    | **ἀρείων** | «καλύτερος, ευγενέστερος, γενναιότερος» | συγκριτικός βαθμός (Hom. Il.)· μυκηναϊκό *a-rjo-a* /arjoha/ |
    | **ἄριστος** | «ο καλύτερος» | υπερθετικός βαθμός |
    | **ἀρός** | «όφελος, πλεονέκτημα» | ἀρός· ὄφελος (Hesych.) |

    Ινδοευρωπαϊκή ρίζα: πιθανώς *\*h₂erh₁-*.

    Η ετυμολογία είναι αμφισβητούμενη: η σύνδεση με **ἀρείων** είναι σημασιολογικά ελκυστική, αλλά μορφολογικά ασαφής
    (Beekes σ. 128). Nikolaev (2005) ανασυνθέτει *\*h₂nr-etéh₂-* — από τη λέξη «άνδρας, ήρωας».
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## II склонение · ὁ κλῆρος (о-основа)

    | πτῶσις | ἄρθρον | κλῆρος |
    |:-------|:------:|:------:|
    | ὀνομαστική | ὁ | κλῆρ**ος** |
    | γενική | τοῦ | κλήρ**ου** |
    | δοτική | τῷ | κλήρ**ῳ** |
    | αἰτιατική | τόν | κλῆρ**ον** |
    | κλητική | ὦ | κλῆρ**ε** |

    *βλέπω τὸν κλῆρον* — вижу надел (αἰτιατική = прямое дополнение).

    Ударение: перед длинным окончанием (-ου, -ῳ) περισπώμενον → ὀξύ: κλ**ῆ**ρος, но κλ**ή**ρου, κλ**ή**ρῳ.
    """, "en": r"""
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
    """, "el": r"""
    ## 2η κλίση · ὁ κλῆρος (ο-θέμα)

    | πτῶσις | ἄρθρον | κλῆρος |
    |:-------|:------:|:------:|
    | ὀνομαστική | ὁ | κλῆρ**ος** |
    | γενική | τοῦ | κλήρ**ου** |
    | δοτική | τῷ | κλήρ**ῳ** |
    | αἰτιατική | τόν | κλῆρ**ον** |
    | κλητική | ὦ | κλῆρ**ε** |

    *βλέπω τὸν κλῆρον* — βλέπω το αγροτεμάχιο (αἰτιατική = άμεσο αντικείμενο).

    Τόνος: πριν από μακρά κατάληξη (-ου, -ῳ) περισπώμενον → ὀξύ: κλ**ῆ**ρος, αλλά κλ**ή**ρου, κλ**ή**ρῳ.
    """}[lang_sel.value])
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
        mo.md({"ru": "## Capitulum I · Словарь Athenaze", "en": "## Capitulum I · Athenaze vocabulary", "el": "## Capitulum I · Λεξιλόγιο του Athenaze"}[lang_sel.value]),
        mo.md({"ru": "**Verba (глаголы):**", "en": "**Verba (verbs):**", "el": "**Verba (ρήματα):**"}[lang_sel.value]),
        mo.ui.table(_verbs, selection=None),
        mo.md({"ru": "**Nomina substantiva (существительные, 2-е скл.):**", "en": "**Nomina substantiva (nouns, 2nd declension):**", "el": "**Nomina substantiva (ουσιαστικά, 2η κλίση):**"}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
        mo.md({"ru": "**Nomina adjectiva (прилагательные):**", "en": "**Nomina adjectiva (adjectives):**", "el": "**Nomina adjectiva (επίθετα):**"}[lang_sel.value]),
        mo.ui.table(_adj, selection=None),
        mo.md({"ru": r"""
    **Praepositiones · Adverbia · Coniunctiones:**

    | | | |
    |:--|:--|:--|
    | πρός + acc. — к (ad) | ἀεί — всегда (semper) | ἀλλά — но (sed) |
    | ἐκ + gen. — из (ex) | μάλα — очень (valde) | γάρ — потому что, ведь (nam) |
    | ἐν + dat. — в, где? (in) | οὐ/οὐκ/οὐχ — не (non) | οὖν — поэтому (ergo) |
    | | οὐκέτι — уже не (iam non) | καί — и (et) |
    | | πολλάκις — часто (saepe) | ὦ — о! (o!) |
    | | τέλος — наконец (tandem) | |

    *Locutiones:* δι'ὀλίγου — спустя недолгое время · ἐν ταῖς Ἀθήναις — в Афинах
        """, "en": r"""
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
        """, "el": r"""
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
        comment={"ru": 'Для ввода используйте **polytonic Greek keyboard** или кнопки диакритики ниже (нажмите «Кнопки диакритики», чтобы их показать).<br>**Как пользоваться:** нажмите кнопку знака диакритики → введите гласную → знак применится. Нажмите повторно или введите согласную — снимается. Можно **совмещать несколько знаков диакритики** (например, придыхание + ударение перед вводом буквы → ἆ).', "en": 'To type, use the **polytonic Greek keyboard** or the diacritic buttons below (press «Diacritics buttons» to show them).<br>**How to use it:** press a diacritic button → type a vowel → the mark is applied. Press it again, or type a consonant, and the mark is removed. You can **combine several diacritic marks** (for example, a breathing mark + the accent before typing the letter → ἆ).', "el": 'Για να γράψετε, χρησιμοποιήστε το **πολυτονικό πληκτρολόγιο** ή τα κουμπιά των διακριτικών παρακάτω (πατήστε «Κουμπιά διακριτικών» για να εμφανιστούν).<br>**Πώς χρησιμοποιείται:** πατήστε ένα κουμπί διακριτικού → γράψτε φωνήεν → εφαρμόζεται το σημάδι. Πατήστε ξανά ή γράψτε σύμφωνο — το σημάδι αφαιρείται. Μπορείτε να **συνδυάζετε πολλά διακριτικά** (για παράδειγμα, πνεύμα + τόνος πριν από την πληκτρολόγηση του γράμματος → ἆ).'}[lang_sel.value],
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## τὸ τρίτον προστεταγμένον · Домашнее задание

    **Μελετήματα** (Carmelo Consoli), Capitolo I, стр. 7–8 — упражнения после первого чтения (linee 1–16):

    **1.1.** Дополните предложения, добавив нужные окончания и артикли:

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

    **1.2.** Вставьте подходящее слово из списка (форма может меняться):
    *(αὐτουργός, βίος, κλῆρος, σῖτος, ἱκανός, ἰσχυρός, μακρός, γεωργεῖ, οἰκεῖ, πονεῖ, χαίρει)*

    1. Ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις _________, ἀλλὰ ἐν τοῖς ἀγροῖς.
    2. Ὁ Δικαιόπολις _________ ἐστιν, οἰκεῖ γάρ ἐν τοῖς ἀγροῖς.
    3. Ὁ αὐτουργὸς _________ τὸν ἀγρόν· καὶ ἐν τοῖς ἀγροῖς _________· _________ ἐστιν ὁ πόνος, ἀλλ' ὁ ἄνθρωπος _________ ἐστιν.
    4. Χαλεπός ἐστιν ὁ _________, ἀλλ' ὁ ἄνθρωπος _________, ἐλεύθερος γάρ ἐστιν.
    5. Ὁ _________ παρέχει _________ οὐ πολὺν ἀλλ' _________.

    **1.3.** Заполните таблицу (ὀνομαστική ↔ αἰτιατική):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | βίος | |
    | | αὐτουργόν |
    | μικρός | |
    | ἐλεύθερος | |
    | | τόν |
    | | πολύν |
    | κλῆρος | |
    """, "en": r"""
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
    """, "el": r"""
    ## τὸ τρίτον προστεταγμένον · Εργασία για το σπίτι

    **Μελετήματα** (Carmelo Consoli), Capitolo I, σ. 7–8 — ασκήσεις μετά την πρώτη ανάγνωση (linee 1–16):

    **1.1.** Συμπληρώστε τις προτάσεις, προσθέτοντας τις απαιτούμενες καταλήξεις και άρθρα:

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

    **1.2.** Βάλτε την κατάλληλη λέξη από τον κατάλογο (ο τύπος μπορεί να αλλάζει):
    *(αὐτουργός, βίος, κλῆρος, σῖτος, ἱκανός, ἰσχυρός, μακρός, γεωργεῖ, οἰκεῖ, πονεῖ, χαίρει)*

    1. Ὁ Δικαιόπολις οὐκ ἐν ταῖς Ἀθήναις _________, ἀλλὰ ἐν τοῖς ἀγροῖς.
    2. Ὁ Δικαιόπολις _________ ἐστιν, οἰκεῖ γάρ ἐν τοῖς ἀγροῖς.
    3. Ὁ αὐτουργὸς _________ τὸν ἀγρόν· καὶ ἐν τοῖς ἀγροῖς _________· _________ ἐστιν ὁ πόνος, ἀλλ' ὁ ἄνθρωπος _________ ἐστιν.
    4. Χαλεπός ἐστιν ὁ _________, ἀλλ' ὁ ἄνθρωπος _________, ἐλεύθερος γάρ ἐστιν.
    5. Ὁ _________ παρέχει _________ οὐ πολὺν ἀλλ' _________.

    **1.3.** Συμπληρώστε τον πίνακα (ὀνομαστική ↔ αἰτιατική):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | βίος | |
    | | αὐτουργόν |
    | μικρός | |
    | ἐλεύθερος | |
    | | τόν |
    | | πολύν |
    | κλῆρος | |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ### [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf)

    ### 1. Τί οὐκ ἔστι τούτου αὐλίου καὶ διὰ τί; · Что лишнее?

    Ἰσχυρός · καλός · ἄοκνος · **σῖτος** · μικρός · πολύς

    ### 2. προσάπτετε τὰς περιόδους (1) · Соедините предложения

    - Μικρὸς μὲν ὁ ἀγρός ἐστιν, ὁ δὲ πόνος ἀπέραντος.
    - ὁ βίος χαλεπός ἐστιν.

    *Выберите подходящую частицу — возможно несколько вариантов.*

    ### 3. Τί ἐστι; · Что это?

    > Μικρὸς μέν ἐστι, σῖτον δὲ παρέχει οὐ πολὺν, ἀλλὰ ἱκανόν.

    ### 4. Γεμίζετε (1) · *ἀεί / οὖν / αὐτουργός / γάρ / δέ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_\_ ἐστιν· τὸν \_\_\_ κλῆρον \_\_\_ γεωργεῖ·
    μικρὸς μὲν \_\_\_\_\_ ὁ ἀγρός ἐστι, πολὺν \_\_\_ σῖτον παρέχει.

    ### 5. προσάπτετε τὰς περιόδους (2) · Соедините предложения

    - ὁ Δικαιόπολις τὸν οἶκον φιλεῖ.
    - Μικρὸς μέν ἐστι, καλός δέ.

    *Выберите подходящую частицу — возможно несколько вариантов.*

    ### 6. Τί ἐστι; (ἐπίθετον) · Какое прилагательное?

    > ἀεὶ πονεῖ καὶ φιλεῖ τὸν πόνον

    ### 7. Γεμίζετε (2) · *ἀεί / πολλάκις / ἐλεύθερος / ἰσχυρός / χαίρει / πονεῖ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_ ἐστι καὶ ἐν τοῖς ἀγροῖς ἀεὶ \_\_\_\_\_\_\_\_\_·
    στενάζει δὲ \_\_\_\_\_\_\_\_\_· ὁ γὰρ πόνος μακρὸς καὶ χαλεπός ἐστιν.
    Ἀλλ' \_\_\_\_ ὁ αὐτουργὸς \_\_\_\_\_\_\_\_\_· ἄνθρωπος γὰρ \_\_\_\_\_\_\_\_\_ ἐστιν.
    """, "en": fr"""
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
    """, "el": fr"""
    ### [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf)

    ### 1. Τί οὐκ ἔστι τούτου αὐλίου καὶ διὰ τί; · Τι δεν ταιριάζει;

    Ἰσχυρός · καλός · ἄοκνος · **σῖτος** · μικρός · πολύς

    ### 2. προσάπτετε τὰς περιόδους (1) · Ενώστε τις προτάσεις

    - Μικρὸς μὲν ὁ ἀγρός ἐστιν, ὁ δὲ πόνος ἀπέραντος.
    - ὁ βίος χαλεπός ἐστιν.

    *Επιλέξτε το κατάλληλο μόριο — μπορεί να υπάρχουν περισσότερες από μία επιλογές.*

    ### 3. Τί ἐστι; · Τι είναι;

    > Μικρὸς μέν ἐστι, σῖτον δὲ παρέχει οὐ πολὺν, ἀλλὰ ἱκανόν.

    ### 4. Γεμίζετε (1) · *ἀεί / οὖν / αὐτουργός / γάρ / δέ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_\_ ἐστιν· τὸν \_\_\_ κλῆρον \_\_\_ γεωργεῖ·
    μικρὸς μὲν \_\_\_\_\_ ὁ ἀγρός ἐστι, πολὺν \_\_\_ σῖτον παρέχει.

    ### 5. προσάπτετε τὰς περιόδους (2) · Ενώστε τις προτάσεις

    - ὁ Δικαιόπολις τὸν οἶκον φιλεῖ.
    - Μικρὸς μέν ἐστι, καλός δέ.

    *Επιλέξτε το κατάλληλο μόριο — μπορεί να υπάρχουν περισσότερες από μία επιλογές.*

    ### 6. Τί ἐστι; (ἐπίθετον) · Ποιο επίθετο;

    > ἀεὶ πονεῖ καὶ φιλεῖ τὸν πόνον

    ### 7. Γεμίζετε (2) · *ἀεί / πολλάκις / ἐλεύθερος / ἰσχυρός / χαίρει / πονεῖ*

    Ὁ Δικαιόπολις \_\_\_\_\_\_\_\_ ἐστι καὶ ἐν τοῖς ἀγροῖς ἀεὶ \_\_\_\_\_\_\_\_\_·
    στενάζει δὲ \_\_\_\_\_\_\_\_\_· ὁ γὰρ πόνος μακρὸς καὶ χαλεπός ἐστιν.
    Ἀλλ' \_\_\_\_ ὁ αὐτουργὸς \_\_\_\_\_\_\_\_\_· ἄνθρωπος γὰρ \_\_\_\_\_\_\_\_\_ ἐστιν.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf) · [заметки\\_19.06.pdf]({NB_REMOTE}/заметки_19.06.pdf) · [κεφ\\_Ι(0,5)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf) · [энклитики+немного\\_алфавита\\_и\\_практики\\_письма\\_τέλος.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)
    """, "en": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf) · [notes 19.06.pdf]({NB_REMOTE}/заметки_19.06.pdf) · [κεφ\\_Ι(0,5)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf) · [enclitics+a little alphabet and writing practice+final.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)
    """, "el": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Κεφ.I(1).pdf]({NB_REMOTE}/Κεφ.I(1).pdf) · [σημειώσεις 19.06.pdf]({NB_REMOTE}/заметки_19.06.pdf) · [κεφ\\_Ι(0,5)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ_Ι(0,5)_ἀσκήματα_τέλος.pdf) · [εγκλιτικές+λίγα στοιχεία αλφαβήτου και εξάσκηση γραφής+τελικό.pdf]({NB_REMOTE}/энклитики+немного_алфавита_и_практики_письма_τέλος.pdf)
    """}[lang_sel.value])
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
    lang_sel = language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
