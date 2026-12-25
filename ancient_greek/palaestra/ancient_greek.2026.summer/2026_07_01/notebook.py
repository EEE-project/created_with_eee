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
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 7 · 01.07.2026: The Imperative and Ch. II Verbs")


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
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_07_01/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    # Δίδαγμα 7 · Κεφάλαιον II
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": r"""
    # Δίδαγμα 7 · Κεφάλαιον II
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": r"""
    # Δίδαγμα 7 · Κεφάλαιον II
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## Проверка домашнего задания · Κεφ. I — τέλος

    Завершение упражнений по I главе (Μελετήματα) — ответы в файле:

    [κεφ(Ι)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα(τέλος).pdf)
    """, "en": fr"""
    ## Homework check · Κεφ. I — τέλος

    Completing the exercises for chapter I (Μελετήματα) — the answers are in the file:

    [κεφ(Ι)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα(τέλος).pdf)
    """, "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · Κεφ. I — τέλος

    Ολοκλήρωση των ασκήσεων του κεφαλαίου I (Μελετήματα) — οι απαντήσεις βρίσκονται στο αρχείο:

    [κεφ(Ι)\_ἀσκήματα(τέλος).pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα(τέλος).pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ὀνόματα γραμματικά · Грамматические термины

    | ὄνομα | значение | пример |
    |:------|:---------|:-------|
    | τὸ **ῥῆμα** | глагол (verbum) | λέγω, ἀκούω, παύω, ἀναγιγνώσκω, κτλ. |
    | τὸ **οὐσιαστικόν** [ὄνομα] | существительное | ὁ ἄνθρωπος, ἡ κόρη, τὸ πρόβλημα, κτλ. |
    | τὸ **ἐπίθετον** [ὄνομα] | прилагательное | καλός, ἀγαθός, κακός, μικρός, κτλ. |
    | τὸ **ἐπίρρημα** | наречие (ad-verbium) | καλῶς, ἀγαθῶς, ὀρθῶς, κτλ. |

    *Полезные сокращения:* **κτλ.** = καὶ τὰ λοιπά = etc. · **π.χ.** = παραδείγματος χάριν = н-р · **διό** = ergo
    """, "en": r"""
    ## ὀνόματα γραμματικά · Grammatical terms

    | ὄνομα | meaning | example |
    |:------|:---------|:-------|
    | τὸ **ῥῆμα** | verb (verbum) | λέγω, ἀκούω, παύω, ἀναγιγνώσκω, κτλ. |
    | τὸ **οὐσιαστικόν** [ὄνομα] | noun | ὁ ἄνθρωπος, ἡ κόρη, τὸ πρόβλημα, κτλ. |
    | τὸ **ἐπίθετον** [ὄνομα] | adjective | καλός, ἀγαθός, κακός, μικρός, κτλ. |
    | τὸ **ἐπίρρημα** | adverb (ad-verbium) | καλῶς, ἀγαθῶς, ὀρθῶς, κτλ. |

    *Useful abbreviations:* **κτλ.** = καὶ τὰ λοιπά = etc. · **π.χ.** = παραδείγματος χάριν = e.g. · **διό** = ergo
    """, "el": r"""
    ## ὀνόματα γραμματικά · Γραμματικοί όροι

    | ὄνομα | σημασία | παράδειγμα |
    |:------|:---------|:-------|
    | τὸ **ῥῆμα** | ρήμα (verbum) | λέγω, ἀκούω, παύω, ἀναγιγνώσκω, κτλ. |
    | τὸ **οὐσιαστικόν** [ὄνομα] | ουσιαστικό | ὁ ἄνθρωπος, ἡ κόρη, τὸ πρόβλημα, κτλ. |
    | τὸ **ἐπίθετον** [ὄνομα] | επίθετο | καλός, ἀγαθός, κακός, μικρός, κτλ. |
    | τὸ **ἐπίρρημα** | επίρρημα (ad-verbium) | καλῶς, ἀγαθῶς, ὀρθῶς, κτλ. |

    *Χρήσιμες συντομογραφίες:* **κτλ.** = καὶ τὰ λοιπά = etc. · **π.χ.** = παραδείγματος χάριν = για παράδειγμα · **διό** = ergo
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ συζυγία · Спряжение в настоящем времени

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
    """, "en": r"""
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
    """, "el": r"""
    ## ἡ συζυγία · Στον ενεστώτα

    ### εἶναι

    | | ὁ ἑνικὸς ἀριθμός | ὁ πληθυντικὸς ἀριθμός |
    |:--|:--:|:--:|
    | Πρῶτον πρόσωπον | ἐγώ **εἰμί** | ἡμεῖς **ἐσμέν** |
    | Δεύτερον πρόσωπον | σὺ **εἶ** | ὑμεῖς **ἐστέ** |
    | Τρίτον πρόσωπον | ὁ γεωργός **ἐστί(ν)** | οἱ γεωργοί **εἰσί(ν)** |

    > *Τίς εἰμι ἐγώ;* — σὺ **διδάσκαλος** εἶ.
    > *Τίνες ὑμεῖς ἐστε;* — ἡμεῖς **μαθηταί** ἐσμεν.

    ### λέγ-ειν · ἀκού-ειν (θεματικά ρήματα)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | λέγ**-ω** / ἀκού**-ω** | λέγ**-ομεν** / ἀκού**-ομεν** |
    | 2 | λέγ**-εις** / ἀκού**-εις** | λέγ**-ετε** / ἀκού**-ετε** |
    | 3 | λέγ**-ει** / ἀκού**-ει** | λέγ**-ουσι(ν)** / ἀκού**-ουσι(ν)** |

    ### φιλ-εῖν (συνηρημένο ρήμα σε -έω)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | ἐγὼ φιλ**ῶ** (φιλέ**-ω**) | ἡμεῖς φιλ**οῦμεν** (φιλέ**-ομεν**) |
    | 2 | σὺ φιλ**εῖς** (φιλέ**-εις**) | ὑμεῖς φιλ**εῖτε** (φιλέ**-ετε**) |
    | 3 | φιλ**εῖ** (φιλέ**-ει**) | φιλ**οῦσι(ν)** (φιλέ**-ουσι**) |

    > *Ἆρα φιλεῖς τὴν ἑλληνικὴν γλῶτταν;* — **φιλέω** ↔ **μισέω**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ αἰτιατικὴ πτῶσις · Винительный падеж

    Прямое дополнение глагола (отвечает на вопрос *τίνα; / τί;*):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | ὁ οἶκος | ἔχω τ**ὸν** οἶκ**ον** |
    | ὁ ἀγρός | ἔχω τ**ὸν** ἀγρ**όν** |
    | ὁ κλῆρος | γεωργεῖ τ**ὸν** κλῆρ**ον** |

    > *Τί σκάπτει ὁ Δικαιόπολις;* — ὁ Δ. σκάπτει **τὸν ἀγρόν**.
    > *Τίνα φιλεῖ ὁ Ἀνδρέας;* — ὁ Ἀνδρέας φιλεῖ **τὸν γεωργόν**.
    """, "en": r"""
    ## ἡ αἰτιατικὴ πτῶσις · Accusative case

    Direct object of the verb (answers the question *τίνα; / τί;*):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | ὁ οἶκος | ἔχω τ**ὸν** οἶκ**ον** |
    | ὁ ἀγρός | ἔχω τ**ὸν** ἀγρ**όν** |
    | ὁ κλῆρος | γεωργεῖ τ**ὸν** κλῆρ**ον** |

    > *Τί σκάπτει ὁ Δικαιόπολις;* — ὁ Δ. σκάπτει **τὸν ἀγρόν**.
    > *Τίνα φιλεῖ ὁ Ἀνδρέας;* — ὁ Ἀνδρέας φιλεῖ **τὸν γεωργόν**.
    """, "el": r"""
    ## ἡ αἰτιατικὴ πτῶσις · Αιτιατική πτώση

    Άμεσο αντικείμενο του ρήματος (απαντά στην ερώτηση *τίνα; / τί;*):

    | ὀνομαστική | αἰτιατική |
    |:----------:|:---------:|
    | ὁ οἶκος | ἔχω τ**ὸν** οἶκ**ον** |
    | ὁ ἀγρός | ἔχω τ**ὸν** ἀγρ**όν** |
    | ὁ κλῆρος | γεωργεῖ τ**ὸν** κλῆρ**ον** |

    > *Τί σκάπτει ὁ Δικαιόπολις;* — ὁ Δ. σκάπτει **τὸν ἀγρόν**.
    > *Τίνα φιλεῖ ὁ Ἀνδρέας;* — ὁ Ἀνδρέας φιλεῖ **τὸν γεωργόν**.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Ποῦ; / Πόθεν; / Ποῖ; · Вопросы о месте

    | вопрос | падеж | предлог | пример |
    |:-------|:-----:|:-------:|:-------|
    | **Ποῦ;** — где? | δοτική | ἐν | ἐν τῷ ἀγρ**ῷ** |
    | **Πόθεν;** — откуда? | γενική | ἐκ | ἐκ τοῦ ἀγρ**οῦ** |
    | **Ποῖ;** — куда? | αἰτιατική | πρός | πρὸς τὸν ἀγρ**όν** |
    """, "en": r"""
    ## Ποῦ; / Πόθεν; / Ποῖ; · Questions about place

    | question | case | preposition | example |
    |:-------|:-----:|:-------:|:-------|
    | **Ποῦ;** — where? | δοτική | ἐν | ἐν τῷ ἀγρ**ῷ** |
    | **Πόθεν;** — from where? | γενική | ἐκ | ἐκ τοῦ ἀγρ**οῦ** |
    | **Ποῖ;** — where to? | αἰτιατική | πρός | πρὸς τὸν ἀγρ**όν** |
    """, "el": r"""
    ## Ποῦ; / Πόθεν; / Ποῖ; · Ερωτήσεις για τον τόπο

    | ερώτηση | πτώση | πρόθεση | παράδειγμα |
    |:-------|:-----:|:-------:|:-------|
    | **Ποῦ;** — πού; | δοτική | ἐν | ἐν τῷ ἀγρ**ῷ** |
    | **Πόθεν;** — από πού; | γενική | ἐκ | ἐκ τοῦ ἀγρ**οῦ** |
    | **Ποῖ;** — προς πού; | αἰτιατική | πρός | πρὸς τὸν ἀγρ**όν** |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Заметки

    - **ν подвижное ([ν ἐφελκυστικόν](https://en.wiktionary.org/wiki/ephelcystic_nu)):** ἐστι(ν) может принимать конечное **ν** перед гласным и в конце предложения.
    - **[εἰμί](https://mysite.du.edu/~etuttle/classics/nugreek/lesson6.htm):** большинство форм настоящего времени — энклитические (кроме εἶ).
    - **[Стяжение](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%8F%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5) (συναίρεσις):** слияние двух соседних гласных в один долгий гласный или дифтонг ([φιλέω](https://www.greek-language.gr/digitalResources/ancient_greek/tools/liddel-scott/search.html?lq=%CF%86%CE%B9%CE%BB%CE%B5%CF%89) → φιλῶ, ε + ω → ω). [См. про класс стяжённых глаголов, где сама основа заканчивается на гласную, и происходит стяжение гласного с начальным (тематическим) гласным окончаний.](http://www.languagreek.ru/glagoly.html)
    """, "en": r"""
    ## Notes

    - **ν movable ([ν ἐφελκυστικόν](https://en.wiktionary.org/wiki/ephelcystic_nu)):** ἐστι(ν) can take a final **ν** before a vowel and at the end of a sentence.
    - **[εἰμί](https://mysite.du.edu/~etuttle/classics/nugreek/lesson6.htm):** most forms of the present tense are enclitic (except εἶ).
    - **[Contraction](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%8F%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5) (συναίρεσις):** the merging of two adjacent vowels into one long vowel or a diphthong ([φιλέω](https://www.greek-language.gr/digitalResources/ancient_greek/tools/liddel-scott/search.html?lq=%CF%86%CE%B9%CE%BB%CE%B5%CF%89) → φιλῶ, ε + ω → ω). [See the class of contract verbs, where the stem itself ends in a vowel, and this vowel contracts with the initial (thematic) vowel of the endings.](http://www.languagreek.ru/glagoly.html)
    """, "el": r"""
    ## Σημειώσεις

    - **ν κινητό ([ν ἐφελκυστικόν](https://en.wiktionary.org/wiki/ephelcystic_nu)):** ἐστι(ν) μπορεί να παίρνει τελικό **ν** πριν από φωνήεν και στο τέλος της πρότασης.
    - **[εἰμί](https://mysite.du.edu/~etuttle/classics/nugreek/lesson6.htm):** οι περισσότεροι τύποι του ενεστώτα είναι εγκλιτικοί (εκτός από εἶ).
    - **[Συναίρεση](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%8F%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5) (συναίρεσις):** η ένωση δύο διπλανών φωνηέντων σε ένα μακρό φωνήεν ή δίφθογγο ([φιλέω](https://www.greek-language.gr/digitalResources/ancient_greek/tools/liddel-scott/search.html?lq=%CF%86%CE%B9%CE%BB%CE%B5%CF%89) → φιλῶ, ε + ω → ω). [Βλ. για την κατηγορία των συναιρετικών ρημάτων, όπου η ίδια η βάση τελειώνει σε φωνήεν και το φωνήεν συναιρείται με το αρχικό (θεματικό) φωνήεν των καταλήξεων.](http://www.languagreek.ru/glagoly.html)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ προστακτική · Повелительное наклонение (императив)

    Приказ или просьба. Настоящее время, 2-е лицо:

    | | ἑνικός (ты) | πληθυντικός (вы) |
    |:--|:--:|:--:|
    | тематические | λέγ**-ε** · ἄκου**-ε** | λέγ**-ετε** · ἀκού**-ετε** |
    | ε-слитные | φίλ**-ει** (φίλε-ε) | φιλ**-εῖτε** |

    > *Запрет* — с частицей **μή**: **μὴ** λέγε! · **μὴ** οὕτω ἀργὸς ἴσθι!

    Особые формы: **ἐλθέ / ἔλθετε** (приди! — от ἔρχομαι), **ἴσθι / ἔστε** (будь! — от εἰμί).

    ## πάρ-ειμι · присутствовать (εἰμί + приставка)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | ἐγὼ **πάρειμι** | ἡμεῖς **πάρεσμεν** |
    | 2 | σὺ **πάρει** | ὑμεῖς **πάρεστε** |
    | 3 | αὐτὸς **πάρεστι(ν)** | αὐτοὶ **πάρεισι(ν)** |

    ## εἰ / εἰ μή · Условие (ἡ πρότασις)

    > **εἰ μὴ** πάρεστιν ὁ δεσπότης, ὁ δοῦλος οὐ πονεῖ. — *Если хозяина нет, раб не работает.*

    В придаточном отрицание — **μή** (= οὐ).
    """, "en": r"""
    ## ἡ προστακτική · Imperative mood

    A command or a request. Present tense, 2nd person:

    | | ἑνικός (you, sg.) | πληθυντικός (you, pl.) |
    |:--|:--:|:--:|
    | thematic | λέγ**-ε** · ἄκου**-ε** | λέγ**-ετε** · ἀκού**-ετε** |
    | ε-contract | φίλ**-ει** (φίλε-ε) | φιλ**-εῖτε** |

    > *Prohibition* — with the particle **μή**: **μὴ** λέγε! · **μὴ** οὕτω ἀργὸς ἴσθι!

    Special forms: **ἐλθέ / ἔλθετε** (come! — from ἔρχομαι), **ἴσθι / ἔστε** (be! — from εἰμί).

    ## πάρ-ειμι · to be present (εἰμί + prefix)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | ἐγὼ **πάρειμι** | ἡμεῖς **πάρεσμεν** |
    | 2 | σὺ **πάρει** | ὑμεῖς **πάρεστε** |
    | 3 | αὐτὸς **πάρεστι(ν)** | αὐτοὶ **πάρεισι(ν)** |

    ## εἰ / εἰ μή · Condition (ἡ πρότασις)

    > **εἰ μὴ** πάρεστιν ὁ δεσπότης, ὁ δοῦλος οὐ πονεῖ. — *If the master is absent, the slave does not work.*

    In a subordinate clause the negation is **μή** (= οὐ).
    """, "el": r"""
    ## ἡ προστακτική · Προστακτική έγκλιση

    Εντολή ή παράκληση. Ενεστώτας, 2ο πρόσωπο:

    | | ἑνικός (εσύ) | πληθυντικός (εσείς) |
    |:--|:--:|:--:|
    | θεματικά | λέγ**-ε** · ἄκου**-ε** | λέγ**-ετε** · ἀκού**-ετε** |
    | ε-συναιρετικά | φίλ**-ει** (φίλε-ε) | φιλ**-εῖτε** |

    > *Απαγόρευση* — με το μόριο **μή**: **μὴ** λέγε! · **μὴ** οὕτω ἀργὸς ἴσθι!

    Ειδικοί τύποι: **ἐλθέ / ἔλθετε** (έλα! — από το ρήμα ἔρχομαι), **ἴσθι / ἔστε** (να είσαι! — από το ρήμα εἰμί).

    ## πάρ-ειμι · παρευρίσκομαι (εἰμί + πρόθημα)

    | | ἑνικός | πληθυντικός |
    |:--|:--:|:--:|
    | 1 | ἐγὼ **πάρειμι** | ἡμεῖς **πάρεσμεν** |
    | 2 | σὺ **πάρει** | ὑμεῖς **πάρεστε** |
    | 3 | αὐτὸς **πάρεστι(ν)** | αὐτοὶ **πάρεισι(ν)** |

    ## εἰ / εἰ μή · Συνθήκη (ἡ πρότασις)

    > **εἰ μὴ** πάρεστιν ὁ δεσπότης, ὁ δοῦλος οὐ πονεῖ. — *Αν λείπει ο κύριος, ο δούλος δεν δουλεύει.*

    Στη δευτερεύουσα πρόταση η άρνηση είναι **μή** (= οὐ).
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    for _pdf in (
        'κεφΙΙ(0,5).pdf',
        'Κεφ.II(1)_μετάφρασις.pdf',
        'κεφ(Ι)_ἀσκήματα(τέλος).pdf',
        'Athenaze_2_vocabula.pdf',
        'CONSPECTVS GRAMMATICVS II_graecus.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    for _f in (f"cap2_verbs_{lang_sel.value}.tsv", f"nouns_{lang_sel.value}.tsv", f"adjectives_{lang_sel.value}.tsv"):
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
        mo.md({"ru": "**Nomina adjectiva (прилагательные):**", "en": "**Nomina adjectiva (adjectives):**", "el": "**Nomina adjectiva (επίθετα):**"}[lang_sel.value]),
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
    ## Спряжение глаголов · Present Active Indicative
    """, "en": """
    ## Verb conjugation · Present Active Indicative
    """, "el": """
    ## Κλίση των ρημάτων · Ενεστώτας, ενεργητική φωνή, οριστική έγκλιση
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    _PAI = {"VerbForm": "Fin", "Tense": "Pres", "Voice": "Act", "Mood": "Ind"}
    _raw_v3 = gu.load_slot_drill(
        gu.ensure_file(f"cap2_verbs_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE),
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
        meaning_label=gu.ui_label('trans_selector_label', lang_sel.value),
        title={"ru": "## Упражнение 3 · Спряжение в настоящем времени", "en": "## Exercise 3 · Conjugation in the present tense", "el": "## Άσκηση 3 · Κλίση στον ενεστώτα"}[lang_sel.value],
        done_message=gu.ui_label('test2_done', lang_sel.value),
        get_errors=errors_v3, set_errors=set_errors_v3,
        get_retry_cnt=retry_cnt_v3, set_retry_cnt=set_retry_cnt_v3,
        retry_btn=retry_btn_v3,
        lang=lang_sel.value,
    )
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## τὸ προστεταγμένον · Домашнее задание

    1. **αὖθις ἀναγιγνώσκετε** — перечитайте прочитанную на занятии часть второй главы (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), упражнения ко второму уроку:
       - **2.2** — впишите подходящие по смыслу слова в нужной форме (до 8-го предложения включительно)
       - **2.3 + 2.4** — впишите правильные окончания (склонение и спряжение)

    3. **μεταφράζετε ἑλληνιστί** — переведите предложения из файла [Κεφ.II(1)\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(1)_μετάφρασις.pdf)
    """, "en": fr"""
    ## τὸ προστεταγμένον · Homework

    1. **αὖθις ἀναγιγνώσκετε** — reread the part of chapter II that we read in class (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), exercises for the second lesson:
       - **2.2** — write the words that fit the meaning, in the correct form (up to and including the 8th sentence)
       - **2.3 + 2.4** — write the correct endings (declension and conjugation)

    3. **μεταφράζετε ἑλληνιστί** — translate the sentences from the file [Κεφ.II(1)\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(1)_μετάφρασις.pdf)
    """, "el": fr"""
    ## τὸ προστεταγμένον · Εργασία για το σπίτι

    1. **αὖθις ἀναγιγνώσκετε** — ξαναδιαβάστε το μέρος του δεύτερου κεφαλαίου που διαβάσαμε στο μάθημα (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), ασκήσεις για το δεύτερο μάθημα:
       - **2.2** — γράψτε τις λέξεις που ταιριάζουν στο νόημα, στη σωστή μορφή (μέχρι και την 8η πρόταση)
       - **2.3 + 2.4** — γράψτε τις σωστές καταλήξεις (κλίση και συζυγία)

    3. **μεταφράζετε ἑλληνιστί** — μεταφράστε τις προτάσεις από το αρχείο [Κεφ.II(1)\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(1)_μετάφρασις.pdf)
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
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    VOCAB_ALL = gu.load_vocab_tsv(
        f"cap2_verbs_{lang_sel.value}.tsv", f"nouns_{lang_sel.value}.tsv", f"adjectives_{lang_sel.value}.tsv",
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
        title={"ru": '## Упражнение 4 · Выбрать слово', "en": '## Exercise 4 · Choose the word', "el": '## Άσκηση 4 · Επιλέξτε τη λέξη'}[lang_sel.value],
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
        title={"ru": '## Упражнение 5 · Написать греческое слово', "en": '## Exercise 5 · Write the Greek word', "el": '## Άσκηση 5 · Γράψτε την ελληνική λέξη'}[lang_sel.value],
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
    mo.md(f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [κεφΙΙ(0,5).pdf]({NB_REMOTE}/κεφΙΙ(0,5).pdf) · [Κεφ.II(1)\\_μετάφρασις.pdf]({NB_REMOTE}/Κεφ.II(1)_μετάφρασις.pdf) · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf) · [CONSPECTVS GRAMMATICVS II.pdf]({NB_REMOTE}/CONSPECTVS GRAMMATICVS II_graecus.pdf)
    """)
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from eee_project import GreekUtils, ANCIENT_GREEK, setup_ancient_greek
    from pathlib import Path as _Path
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_07_01")
    _yamls = [NB_DIR.parent / f"athenaze_{_c}_verbs.yaml" for _c in ("cap1", "cap2")]
    for _y in _yamls:
        GreekUtils.ensure_file(_y.name, nb_dir=_y.parent, remote_base=cfg.raw_base)
    ag = AncientGreekBackend(lexicons=["pratt", "ltrg", *[str(_y.resolve()) for _y in _yamls]])
    setup_ancient_greek(ag)
    gu = GreekUtils(ag, mo, eee_module=eee, config=ANCIENT_GREEK)
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_07_01/")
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
    lang_sel = language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
