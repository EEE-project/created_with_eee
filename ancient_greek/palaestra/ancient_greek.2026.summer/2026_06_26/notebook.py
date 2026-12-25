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
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 6 · 26.06.2026: 2nd Declension and Cases")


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
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_06_26/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    # Δίδαγμα 6
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": r"""
    # Δίδαγμα 6
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": r"""
    # Δίδαγμα 6
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## Проверка домашнего задания · τὸ τέταρτον προστεταγμένον

    [κεφ.I, (3)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) — файл с ответами.
    """, "en": fr"""
    ## Homework check · τὸ τέταρτον προστεταγμένον

    [κεφ.I, (3)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) — file with the answers.
    """, "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · τὸ τέταρτον προστεταγμένον

    [κεφ.I, (3)\_ἀσκήματα\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) — αρχείο με τις απαντήσεις.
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
    ## Про порядок падежей

    **Откуда порядок Nom–Gen–Dat–Acc–Voc?**
    Александрийская традиция — [Дионисий Фракийский](https://www.academia.edu/52422942/The_Origin_of_the_Opposition_%CF%80%CF%84%CF%89%CE%B9%CF%83%CF%82_%D0%BE%CF%81%CE%B8%CE%AE_%CE%B5%CF%85%CE%B8%CE%B5%CE%AF%CE%B1_%CF%80%CF%84%CF%8E%CF%83%CE%B5%CE%B9%CF%82_%CF%80%CE%BB%CE%AC%CE%B3%CE%B9%CE%B1%CE%B9_i_Casus_Rectus_Casus_Obliqui_i_in_the_Linguistics_of_Ancient_Greece) (II–I вв. до н.э.) кодифицировал его для нужд школы (чтение Гомера). Он унаследовал стоический приоритет генитива, но лишил его философского содержания: порядок стал просто каноном парадигм.

    **Почему стоики ставили генитив первым?**
    Для стоиков падеж — логико-семантическая категория ([λεκτόν](https://www.degruyterbrill.com/document/doi/10.1515/apeiron-2023-0115/html)), не морфологическая. Генитив выражает *отношение* одной вещи к другой (Σωκράτους = Сократ, рассматриваемый через связь), а это согласуется с их учением о взаимосвязи вещей в космосе. Аккузатив выражает объект *действия* — он появляется уже внутри события, потому вторичен.

    **Почему в практике аккузатив?**
    Синтаксически самый частотный: прямое дополнение + большинство предлогов. У Аполлония Дискола (II в. н.э., теория управления глагола) выходит на первый план.

    | Эпоха | Что такое падеж |
    |:---|:---|
    | [Аристотель](https://classics.washington.edu/events/2024-02-22/two-notions-case-aristotle), IV в. до н.э. | πτῶσις = любое отклонение от основной формы (*Поэтика*, гл. 20) |
    | Стоики, III–II вв. до н.э. | логическое отношение предмета (λεκτόν) |
    | Дионисий Фракийский, II–I вв. до н.э. | морфологическая парадигма для школы |
    | Аполлоний Дискол, II в. н.э. | синтаксическое управление |
    | Византия, V–XV вв. → сегодня | школьный канон |
    """, "en": r"""
    ## On the order of cases

    **Where does the order Nom–Gen–Dat–Acc–Voc come from?**
    The Alexandrian tradition — [Dionysius Thrax](https://www.academia.edu/52422942/The_Origin_of_the_Opposition_%CF%80%CF%84%CF%89%CE%B9%CF%83%CF%82_%D0%BE%CF%81%CE%B8%CE%AE_%CE%B5%CF%85%CE%B8%CE%B5%CE%AF%CE%B1_%CF%80%CF%84%CF%8E%CF%83%CE%B5%CE%B9%CF%82_%CF%80%CE%BB%CE%AC%CE%B3%CE%B9%CE%B1%CE%B9_i_Casus_Rectus_Casus_Obliqui_i_in_the_Linguistics_of_Ancient_Greece) (2nd–1st c. BCE) codified it for the needs of the school (the reading of Homer). He inherited the Stoic priority of the genitive, but stripped it of its philosophical content: the order simply became a canon of paradigms.

    **Why did the Stoics put the genitive first?**
    For the Stoics, the case was a logical-semantic category ([λεκτόν](https://www.degruyterbrill.com/document/doi/10.1515/apeiron-2023-0115/html)), not a morphological one. The genitive expresses the *relation* of one thing to another (Σωκράτους = Socrates, considered through a connection), and this agrees with their doctrine of the interconnection of things in the cosmos. The accusative expresses the object of an *action*: it appears already within the event, therefore it is secondary.

    **Why the accusative in practice?**
    Syntactically it is the most frequent: the direct object + most prepositions. In Apollonius Dyscolus (2nd c. CE, the theory of verb government) it comes to the fore.

    | Epoch | What a case is |
    |:---|:---|
    | [Aristotle](https://classics.washington.edu/events/2024-02-22/two-notions-case-aristotle), 4th c. BCE | πτῶσις = any deviation from the basic form (*Poetics*, ch. 20) |
    | Stoics, 3rd–2nd c. BCE | a logical relation of the thing (λεκτόν) |
    | Dionysius Thrax, 2nd–1st c. BCE | a morphological paradigm for the school |
    | Apollonius Dyscolus, 2nd c. CE | syntactic government |
    | Byzantium, 5th–15th c. → today | the school canon |
    """, "el": r"""
    ## Για τη σειρά των πτώσεων

    **Από πού προέρχεται η σειρά Nom–Gen–Dat–Acc–Voc;**
    Η αλεξανδρινή παράδοση — ο [Διονύσιος ο Θράκας](https://www.academia.edu/52422942/The_Origin_of_the_Opposition_%CF%80%CF%84%CF%89%CE%B9%CF%83%CF%82_%D0%BE%CF%81%CE%B8%CE%AE_%CE%B5%CF%85%CE%B8%CE%B5%CE%AF%CE%B1_%CF%80%CF%84%CF%8E%CF%83%CE%B5%CE%B9%CF%82_%CF%80%CE%BB%CE%AC%CE%B3%CE%B9%CE%B1%CE%B9_i_Casus_Rectus_Casus_Obliqui_i_in_the_Linguistics_of_Ancient_Greece) (2ος–1ος αι. π.Χ.) την κωδικοποίησε για τις ανάγκες του σχολείου (η ανάγνωση του Ομήρου). Κληρονόμησε τη στωική προτεραιότητα της γενικής, αλλά την αποστέρησε από το φιλοσοφικό της περιεχόμενο: η σειρά έγινε απλώς κανόνας των παραδειγμάτων.

    **Γιατί οι Στωικοί έβαζαν πρώτη τη γενική;**
    Για τους Στωικούς, η πτώση ήταν λογικοσημασιολογική κατηγορία ([λεκτόν](https://www.degruyterbrill.com/document/doi/10.1515/apeiron-2023-0115/html)), όχι μορφολογική. Η γενική εκφράζει τη *σχέση* ενός πράγματος με ένα άλλο (Σωκράτους = ο Σωκράτης, θεωρούμενος μέσα από μια σύνδεση), και αυτό συμφωνεί με τη διδασκαλία τους για την αλληλεξάρτηση των πραγμάτων στον κόσμο. Η αιτιατική εκφράζει το αντικείμενο της *ενέργειας*· εμφανίζεται ήδη μέσα στο γεγονός, γι' αυτό είναι δευτερεύουσα.

    **Γιατί η αιτιατική στην πράξη;**
    Συντακτικά είναι η πιο συχνή: το άμεσο αντικείμενο και οι περισσότερες προθέσεις. Στον Απολλώνιο τον Δύσκολο (2ος αι. μ.Χ., θεωρία της συντακτικής εξάρτησης από το ρήμα) προβάλλει στο προσκήνιο.

    | Εποχή | Τι είναι η πτώση |
    |:---|:---|
    | [Αριστοτέλης](https://classics.washington.edu/events/2024-02-22/two-notions-case-aristotle), 4ος αι. π.Χ. | πτῶσις = κάθε απόκλιση από τη βασική μορφή (*Ποιητική*, κεφ. 20) |
    | Στωικοί, 3ος–2ος αι. π.Χ. | λογική σχέση του πράγματος (λεκτόν) |
    | Διονύσιος ο Θράκας, 2ος–1ος αι. π.Χ. | μορφολογικό παράδειγμα για το σχολείο |
    | Απολλώνιος ο Δύσκολος, 2ος αι. μ.Χ. | συντακτική εξάρτηση |
    | Βυζάντιο, 5ος–15ος αι. → σήμερα | σχολικός κανόνας |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    _course_remote = NB_REMOTE.replace("/2026_06_26", "")
    _cap1_remote = NB_REMOTE.replace("/2026_06_26", "/2026_06_16")
    gu.ensure_file('CONSPECTVS GRAMMATICVS I_graecus.pdf', nb_dir=NB_DIR, remote_base=_course_remote)
    gu.ensure_file('Athenaze_1_vocabula.pdf', nb_dir=NB_DIR, remote_base=_cap1_remote)
    for _pdf in (
        'заметки_26.06.pdf',
        'τόνος+κλίσις β\'.pdf',
        'κεφ(Ι)_ἀσκήματα.pdf',
        'κεφ.I, (3)_ἀσκήματα_τέλος.pdf',
    ):
        gu.ensure_file(_pdf, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    for _f in (f"cap1_verbs_{lang_sel.value}.tsv", f"cap1_nouns_{lang_sel.value}.tsv", f"cap1_adjectives_{lang_sel.value}.tsv", f"cap1_particles_{lang_sel.value}.tsv"):
        gu.ensure_file(_f, nb_dir=NB_DIR, remote_base=NB_REMOTE)
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu, mo):
    _verbs = gu.load_vocab_table(f"verbs_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    _nouns = gu.load_vocab_table(f"nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
    mo.vstack([
        mo.md({"ru": "## Νέαι λέξεις · Новые слова", "en": "## Νέαι λέξεις · New words", "el": "## Νέαι λέξεις · Νέες λέξεις"}[lang_sel.value]),
        mo.md({"ru": "**Verba (глаголы):**", "en": "**Verba (verbs):**", "el": "**Verba (ρήματα):**"}[lang_sel.value]),
        mo.ui.table(_verbs, selection=None),
        mo.md({"ru": "**Nomina substantiva (существительные):**", "en": "**Nomina substantiva (nouns):**", "el": "**Nomina substantiva (ουσιαστικά):**"}[lang_sel.value]),
        mo.ui.table(_nouns, selection=None),
    ])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    VOCAB_WORDS = gu.load_vocab_tsv(
        f"verbs_{lang_sel.value}.tsv", f"nouns_{lang_sel.value}.tsv",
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
def _(lang_sel, set_cv_c, set_remaining_c, set_history_c, set_future_c, set_restore_entry_c, set_cv_w, set_remaining_w, set_history_w, set_future_w, set_restore_entry_w, set_w4t_n3, WORDS_NOUN_N3, set_hist_n3, set_msg_n3, set_cap_n3, set_entered_n3, set_errors_n3, set_cv_a, set_remaining_a, set_history_a, set_future_a, set_restore_entry_a, set_cv_aw, set_remaining_aw, set_history_aw, set_future_aw, set_restore_entry_aw):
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
        for w in gu.load_vocab_tsv(f"cap1_nouns_{lang_sel.value}.tsv", nb_dir=NB_DIR, remote_base=NB_REMOTE)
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
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": f"""
    ## τὸ πέμπτον προστεταγμένον · Домашнее задание

    1. **αὖθις ἀναγιγνώσκετε ὅλον τὸ πρῶτον κεφάλαιον** — ещё раз перечитайте всю первую главу.

    2. **ἀσκήματα ποιεῖτε** из [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf).
    """, "en": f"""
    ## τὸ πέμπτον προστεταγμένον · Homework

    1. **αὖθις ἀναγιγνώσκετε ὅλον τὸ πρῶτον κεφάλαιον** — read the whole first chapter once more.

    2. **ἀσκήματα ποιεῖτε** from [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf).
    """, "el": f"""
    ## τὸ πέμπτον προστεταγμένον · Εργασία για το σπίτι

    1. **αὖθις ἀναγιγνώσκετε ὅλον τὸ πρῶτον κεφάλαιον** — διαβάστε ξανά ολόκληρο το πρώτο κεφάλαιο.

    2. **ἀσκήματα ποιεῖτε** από το [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf).
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    _cap1_remote = NB_REMOTE.replace("/2026_06_26", "/2026_06_16")
    mo.md({"ru": f"""## Весь словарь Athenaze I · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf)""", "en": f"""## Full Athenaze I vocabulary · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf)""", "el": f"""## Ολόκληρο το λεξιλόγιο του Athenaze I · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf)"""}[lang_sel.value])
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
    _cap1_remote = NB_REMOTE.replace("/2026_06_26", "/2026_06_16")
    _course_remote = NB_REMOTE.replace("/2026_06_26", "")
    mo.md({"ru": f"{gu.ui_label('lesson_materials_label', lang_sel.value)} [заметки\\_26.06.pdf]({NB_REMOTE}/заметки_26.06.pdf) · [τόνος+κλίσις β'.pdf]({NB_REMOTE}/τόνος+κλίσις β'.pdf) · [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf) · [κεφ.I, (3)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf) · [CONSPECTVS GRAMMATICVS I\\_graecus.pdf]({_course_remote}/CONSPECTVS GRAMMATICVS I_graecus.pdf)", "en": f"{gu.ui_label('lesson_materials_label', lang_sel.value)} [notes 26.06.pdf]({NB_REMOTE}/заметки_26.06.pdf) · [τόνος+κλίσις β'.pdf]({NB_REMOTE}/τόνος+κλίσις β'.pdf) · [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf) · [κεφ.I, (3)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf) · [CONSPECTVS GRAMMATICVS I\\_graecus.pdf]({_course_remote}/CONSPECTVS GRAMMATICVS I_graecus.pdf)", "el": f"{gu.ui_label('lesson_materials_label', lang_sel.value)} [σημειώσεις 26.06.pdf]({NB_REMOTE}/заметки_26.06.pdf) · [τόνος+κλίσις β'.pdf]({NB_REMOTE}/τόνος+κλίσις β'.pdf) · [κεφ(Ι)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφ(Ι)_ἀσκήματα.pdf) · [κεφ.I, (3)\\_ἀσκήματα\\_τέλος.pdf]({NB_REMOTE}/κεφ.I, (3)_ἀσκήματα_τέλος.pdf) · [Athenaze\\_1\\_vocabula.pdf]({_cap1_remote}/Athenaze_1_vocabula.pdf) · [CONSPECTVS GRAMMATICVS I\\_graecus.pdf]({_course_remote}/CONSPECTVS GRAMMATICVS I_graecus.pdf)"}[lang_sel.value])
    return


@app.cell(hide_code=True)
async def _(cfg, mo):
    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from eee_project import GreekUtils, ANCIENT_GREEK, setup_ancient_greek
    from pathlib import Path as _Path
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_06_26")
    _noun_yaml = NB_DIR.parent / "athenaze_cap1_nouns.yaml"
    _verb_yaml = NB_DIR.parent / "athenaze_cap1_verbs.yaml"
    await GreekUtils.ensure_files(
        _noun_yaml.name, _verb_yaml.name, nb_dir=NB_DIR.parent, remote_base=cfg.raw_base,
    )
    ag = AncientGreekBackend(lexicons=["pratt", "ltrg", str(_verb_yaml.resolve()), str(_noun_yaml.resolve())])
    setup_ancient_greek(ag)
    gu = GreekUtils(ag, mo, eee_module=eee, config=ANCIENT_GREEK)
    return NB_DIR, NB_REMOTE, gu


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project.notebook_utils import eee_footer
    _prev_url, _next_url = cfg.adjacent_urls("2026_06_26/")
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
