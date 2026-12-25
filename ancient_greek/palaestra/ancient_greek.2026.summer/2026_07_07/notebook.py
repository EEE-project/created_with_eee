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
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 9 · 07.07.2026: The Imperative and Cases")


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
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_07_07/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    # Δίδαγμα 9 · Κεφάλαιον II
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": r"""
    # Δίδαγμα 9 · Κεφάλαιον II
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": r"""
    # Δίδαγμα 9 · Κεφάλαιον II
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## Проверка домашнего задания · Κεφ. II(2) — μετάφρασις

    Ответы к упражнениям из «Κεφ.II(2)_μετάφρασις.pdf» (задано на прошлом занятии):

    [Κεφ\_II2\_μετάφρασις+ἀσκήματατέλος.pdf]({NB_REMOTE}/Κεφ_II2_μετάφρασις+ἀσκήματατέλος.pdf)
    """, "en": fr"""
    ## Homework check · Κεφ. II(2) — μετάφρασις

    Answers to the exercises from «Κεφ.II(2)_μετάφρασις.pdf» (set at the last lesson):

    [Κεφ\_II2\_μετάφρασις+ἀσκήματατέλος.pdf]({NB_REMOTE}/Κεφ_II2_μετάφρασις+ἀσκήματατέλος.pdf)
    """, "el": fr"""
    ## Έλεγχος της εργασίας για το σπίτι · Κεφ. II(2) — μετάφρασις

    Απαντήσεις στις ασκήσεις από το «Κεφ.II(2)_μετάφρασις.pdf» (δόθηκε στο προηγούμενο μάθημα):

    [Κεφ\_II2\_μετάφρασις+ἀσκήματατέλος.pdf]({NB_REMOTE}/Κεφ_II2_μετάφρασις+ἀσκήματατέλος.pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ προστακτική · Повелительное наклонение

    Два типа спряжения (напоминание):

    | | -ο-основа (тематич.) | ἀ-тематическое |
    |:--|:--:|:--:|
    | 1 мн. | -ο-μεν | ἐσ-μεν |
    | 2 мн. | -ε-τε | ἐσ-τε |

    βαίνω → инф. **βαίνειν** · εἰμί → инф. **εἶναι**

    **Неправильные императивы аориста** (2 л. ед.ч., заучить целиком):
    ἐλθέ (иди!) · ἰδέ (смотри!) · λαβέ (возьми!) · εὑρέ (найди!) · εἰπέ (скажи!)

    **ἴσθι** — императив от εἰμί («будь!»):
    > *γνῶθι σεαυτόν* — «познай самого себя» (nosce te ipsum), от γιγνώσκω (γνω-)
    > *ἵλεως ἴσθι!* — будь милостив! (= φίλος ἴσθι καὶ συλλάμβανε — будь другом и помогай)
    > *ἄργὸς μὴ ἴσθι!* — не будь ленивым!
    """, "en": r"""
    ## ἡ προστακτική · Imperative mood

    Two types of conjugation (reminder):

    | | -ο- stem (thematic) | ἀ-thematic |
    |:--|:--:|:--:|
    | 1 pl. | -ο-μεν | ἐσ-μεν |
    | 2 pl. | -ε-τε | ἐσ-τε |

    βαίνω → infinitive **βαίνειν** · εἰμί → infinitive **εἶναι**

    **Irregular aorist imperatives** (2nd person sg., learn by heart):
    ἐλθέ (go!) · ἰδέ (look!) · λαβέ (take!) · εὑρέ (find!) · εἰπέ (say!)

    **ἴσθι** — imperative of εἰμί (“be!”):
    > *γνῶθι σεαυτόν* — “know yourself” (nosce te ipsum), from γιγνώσκω (γνω-)
    > *ἵλεως ἴσθι!* — be merciful! (= φίλος ἴσθι καὶ συλλάμβανε — be a friend and help!)
    > *ἄργὸς μὴ ἴσθι!* — do not be lazy!
    """, "el": r"""
    ## ἡ προστακτική · Προστακτική έγκλιση

    Δύο τύποι συζυγίας (υπενθύμιση):

    | | -ο- θέμα (θεματικό) | ἀ-θεματικό |
    |:--|:--:|:--:|
    | 1ο πλ. | -ο-μεν | ἐσ-μεν |
    | 2ο πλ. | -ε-τε | ἐσ-τε |

    βαίνω → απαρέμφατο **βαίνειν** · εἰμί → απαρέμφατο **εἶναι**

    **Ανώμαλες προστακτικές του αορίστου** (2ο πρόσωπο ενικού, για απομνημόνευση ολόκληρες):
    ἐλθέ (πήγαινε!) · ἰδέ (κοίταξε!) · λαβέ (πάρε!) · εὑρέ (βρες!) · εἰπέ (πες!)

    **ἴσθι** — προστακτική του εἰμί («να είσαι!»):
    > *γνῶθι σεαυτόν* — «γνώθι τον εαυτό σου» (nosce te ipsum), από το γιγνώσκω (γνω-)
    > *ἵλεως ἴσθι!* — να είσαι ελεήμων! (= φίλος ἴσθι καὶ συλλάμβανε — να είσαι φίλος και βοήθα!)
    > *ἄργὸς μὴ ἴσθι!* — μην είσαι τεμπέλης!
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Προστακτική ἐνεστῶτος · Императив настоящего времени

    **2 лицо:**

    | | ед.ч. | мн.ч. |
    |:--|:--:|:--:|
    | тематич. | -ε | -ε-τε |
    | слитн. (-έω) | -εῖ | -εῖ-τε |

    βάδιζε → βαδίζετε · σκάπτε → σκάπτετε
    σύ πόνει (πόνεε → πόνει) → πονεῖτε · ὁ δοῦλος πονεῖ → πονεῖτε

    **3 лицо** (встречается реже, но нужно узнавать):

    -έ-τω (ед.) / -έ-τωσαν *или* -όντων (мн.)

    > *βαδιζέτω ὁ δοῦλος εἰς τὸν ἀγρόν καὶ πονείτω.* — «Пусть раб идёт в поле и трудится.»
    > *βαδιζέτωσαν οἱ δοῦλοι εἰς τοὺς ἀγρούς καὶ πονείτωσαν.*
    > (= *βαδιζόντων καὶ πονούντων οἱ δοῦλοι*)

    πονέομεν → πονοῦμεν · πονεόντων → πονούντων (стяжение -εο- → -ου-)
    """, "en": r"""
    ## Προστακτική ἐνεστῶτος · Present imperative

    **2nd person:**

    | | sg. | pl. |
    |:--|:--:|:--:|
    | thematic | -ε | -ε-τε |
    | contract (-έω) | -εῖ | -εῖ-τε |

    βάδιζε → βαδίζετε · σκάπτε → σκάπτετε
    σύ πόνει (πόνεε → πόνει) → πονεῖτε · ὁ δοῦλος πονεῖ → πονεῖτε

    **3rd person** (occurs less often, but it must be recognised):

    -έ-τω (sg.) / -έ-τωσαν *or* -όντων (pl.)

    > *βαδιζέτω ὁ δοῦλος εἰς τὸν ἀγρόν καὶ πονείτω.* — “Let the slave go to the field and work.”
    > *βαδιζέτωσαν οἱ δοῦλοι εἰς τοὺς ἀγρούς καὶ πονείτωσαν.*
    > (= *βαδιζόντων καὶ πονούντων οἱ δοῦλοι*)

    πονέομεν → πονοῦμεν · πονεόντων → πονούντων (contraction -εο- → -ου-)
    """, "el": r"""
    ## Προστακτική ἐνεστῶτος · Προστακτική ενεστώτα

    **2ο πρόσωπο:**

    | | ενικός | πληθυντικός |
    |:--|:--:|:--:|
    | θεματικά | -ε | -ε-τε |
    | συναιρετικά (-έω) | -εῖ | -εῖ-τε |

    βάδιζε → βαδίζετε · σκάπτε → σκάπτετε
    σύ πόνει (πόνεε → πόνει) → πονεῖτε · ὁ δοῦλος πονεῖ → πονεῖτε

    **3ο πρόσωπο** (εμφανίζεται πιο σπάνια, αλλά πρέπει να το αναγνωρίζετε):

    -έ-τω (ενικός) / -έ-τωσαν *ή* -όντων (πληθυντικός)

    > *βαδιζέτω ὁ δοῦλος εἰς τὸν ἀγρόν καὶ πονείτω.* — «Ας πάει ο δούλος στο χωράφι και ας δουλέψει.»
    > *βαδιζέτωσαν οἱ δοῦλοι εἰς τοὺς ἀγρούς καὶ πονείτωσαν.*
    > (= *βαδιζόντων καὶ πονούντων οἱ δοῦλοι*)

    πονέομεν → πονοῦμεν · πονεόντων → πονούντων (συναίρεση -εο- → -ου-)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Κλητικὴ πτῶσις · Δοτικὴ τοῦ ὀργάνου

    **Звательный падеж** (κλητική) — обращение к собеседнику:
    λέγομεν *"ὦ δοῦλε"*, ὅτε καλοῦμεν τὸν δοῦλον
    λέγομεν *"ὦ δέσποτα"*, ὅτε καλοῦμεν τὸν δεσπότην

    **Дательный орудия** (δοτικὴ τοῦ ὀργάνου = dat. instrumentalis) — «чем?»:

    τὸ ἄροτρον, ἀρότρου → **ἀροτρεύω** = τὸν ἀγρὸν τῷ ἀρότρῳ σκάπτω
    τὸ κέντρον, -ου → **κεντέω** = τῷ κέντρῳ ἄγω τοὺς βοῦς (κέντρον — орудие, которым погоняют быков)

    *Замечание:* Ξανθίας — имя на **-ας**, но склоняется не по 2-му склонению
    (несмотря на окончание, похожее на -ος-основы), а по 1-му, как и другие
    мужские имена на -ας/-ης.
    """, "en": r"""
    ## Κλητικὴ πτῶσις · Δοτικὴ τοῦ ὀργάνου

    **Vocative case** (κλητική) — addressing the interlocutor:
    λέγομεν *"ὦ δοῦλε"*, ὅτε καλοῦμεν τὸν δοῦλον
    λέγομεν *"ὦ δέσποτα"*, ὅτε καλοῦμεν τὸν δεσπότην

    **Instrumental dative** (δοτικὴ τοῦ ὀργάνου = dat. instrumentalis) — “with what?”:

    τὸ ἄροτρον, ἀρότρου → **ἀροτρεύω** = τὸν ἀγρὸν τῷ ἀρότρῳ σκάπτω
    τὸ κέντρον, -ου → **κεντέω** = τῷ κέντρῳ ἄγω τοὺς βοῦς (κέντρον — the tool with which oxen are driven)

    *Note:* Ξανθίας — a name ending in **-ας**, but it is declined not by the second declension
    (in spite of an ending similar to the -ος- stem), but by the first, like other
    masculine names in -ας/-ης.
    """, "el": r"""
    ## Κλητικὴ πτῶσις · Δοτικὴ τοῦ ὀργάνου

    **Κλητική πτώση** (κλητική) — προσφώνηση του συνομιλητή:
    λέγομεν *"ὦ δοῦλε"*, ὅτε καλοῦμεν τὸν δοῦλον
    λέγομεν *"ὦ δέσποτα"*, ὅτε καλοῦμεν τὸν δεσπότην

    **Δοτική του οργάνου** (δοτικὴ τοῦ ὀργάνου = dat. instrumentalis) — «με τι;»:

    τὸ ἄροτρον, ἀρότρου → **ἀροτρεύω** = τὸν ἀγρὸν τῷ ἀρότρῳ σκάπτω
    τὸ κέντρον, -ου → **κεντέω** = τῷ κέντρῳ ἄγω τοὺς βοῦς (κέντρον — το εργαλείο με το οποίο οδηγούν τα βόδια)

    *Παρατήρηση:* Ξανθίας — όνομα σε **-ας**, όμως κλίνεται όχι κατά τη 2η κλίση
    (παρά την κατάληξη που μοιάζει με το -ος- θέμα), αλλά κατά την 1η, όπως και άλλα
    αρσενικά ονόματα σε -ας/-ης.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Πόθεν; Ποῦ; Ποῖ; · Наречия места и предлоги

    | | ἐκ + γεν. | ἐν + δοτ. | εἰς + αἰτ. |
    |:--|:--:|:--:|:--:|
    | | **πόθεν;** — откуда? | **ποῦ;** — где? | **ποῖ;** — куда? |
    | дом | οἴκο**θεν** | οἴκ**οι** | οἴκα**δε** |
    | Афины | Ἀθήνη**θεν** | Ἀθήνη**σι** | Ἀθήνα**ζε** |

    **ἕωθεν** = ἡ ἕως + -θεν («с рассвета»): *ἐπεὶ ὁ ἥλιος ἀνατέλλει* (ἀνατέλλω ↔ καταδύνω)
    -θεν = ἐκ + γεν.: Ἀθήνηθεν = ἐκ τῶν Ἀθηνῶν

    **ὄπισθεν ↔ πρόσθεν** (позади / впереди):
    *ὁ γεωργὸς ὄπισθέν ἐστιν, οἱ βόες πρόσθεν εἰσίν, τὸ ἄροτρον ἐν μέσῳ ἐστίν.*

    **ὑπό + δοτ.** (ποῦ; — где?) *vs* **ὑπό + αἰτ.** (ποῖ; — куда?):
    *ποῦ καθίζει ὁ Δικαιόπολις; — ὑπὸ τῷ δένδρῳ.*
    *ποῖ ἄγει ὁ Δ. τοὺς βοῦς; — ὑπὸ τὸ ζυγόν.*

    **προσάπτω** = πρός + ἅπτω (= прикрепляю), сочетается и с πρός + αἰτ., и просто с dat.:
    *ὁ Δ. προσάπτει τὸ ἄροτρον πρὸς τὸ ζυγόν* = *ὁ Δ. προσάπτει τὸ ἄροτρον τῷ ζυγῷ.*
    """, "en": r"""
    ## Πόθεν; Ποῦ; Ποῖ; · Adverbs of place and prepositions

    | | ἐκ + γεν. | ἐν + δοτ. | εἰς + αἰτ. |
    |:--|:--:|:--:|:--:|
    | | **πόθεν;** — from where? | **ποῦ;** — where? | **ποῖ;** — where to? |
    | house | οἴκο**θεν** | οἴκ**οι** | οἴκα**δε** |
    | Athens | Ἀθήνη**θεν** | Ἀθήνη**σι** | Ἀθήνα**ζε** |

    **ἕωθεν** = ἡ ἕως + -θεν (“from dawn”): *ἐπεὶ ὁ ἥλιος ἀνατέλλει* (ἀνατέλλω ↔ καταδύνω)
    -θεν = ἐκ + γεν.: Ἀθήνηθεν = ἐκ τῶν Ἀθηνῶν

    **ὄπισθεν ↔ πρόσθεν** (behind / in front):
    *ὁ γεωργὸς ὄπισθέν ἐστιν, οἱ βόες πρόσθεν εἰσίν, τὸ ἄροτρον ἐν μέσῳ ἐστίν.*

    **ὑπό + δοτ.** (ποῦ; — where?) *vs* **ὑπό + αἰτ.** (ποῖ; — where to?):
    *ποῦ καθίζει ὁ Δικαιόπολις; — ὑπὸ τῷ δένδρῳ.*
    *ποῖ ἄγει ὁ Δ. τοὺς βοῦς; — ὑπὸ τὸ ζυγόν.*

    **προσάπτω** = πρός + ἅπτω (= I attach), it also combines with πρός + αἰτ., and simply with the dat.:
    *ὁ Δ. προσάπτει τὸ ἄροτρον πρὸς τὸ ζυγόν* = *ὁ Δ. προσάπτει τὸ ἄροτρον τῷ ζυγῷ.*
    """, "el": r"""
    ## Πόθεν; Ποῦ; Ποῖ; · Επιρρήματα τόπου και προθέσεις

    | | ἐκ + γεν. | ἐν + δοτ. | εἰς + αἰτ. |
    |:--|:--:|:--:|:--:|
    | | **πόθεν;** — από πού; | **ποῦ;** — πού; | **ποῖ;** — προς πού; |
    | σπίτι | οἴκο**θεν** | οἴκ**οι** | οἴκα**δε** |
    | Αθήνα | Ἀθήνη**θεν** | Ἀθήνη**σι** | Ἀθήνα**ζε** |

    **ἕωθεν** = ἡ ἕως + -θεν («από την αυγή»): *ἐπεὶ ὁ ἥλιος ἀνατέλλει* (ἀνατέλλω ↔ καταδύνω)
    -θεν = ἐκ + γεν.: Ἀθήνηθεν = ἐκ τῶν Ἀθηνῶν

    **ὄπισθεν ↔ πρόσθεν** (πίσω / μπροστά):
    *ὁ γεωργὸς ὄπισθέν ἐστιν, οἱ βόες πρόσθεν εἰσίν, τὸ ἄροτρον ἐν μέσῳ ἐστίν.*

    **ὑπό + δοτ.** (ποῦ; — πού;) *έναντι* **ὑπό + αἰτ.** (ποῖ; — προς πού;):
    *ποῦ καθίζει ὁ Δικαιόπολις; — ὑπὸ τῷ δένδρῳ.*
    *ποῖ ἄγει ὁ Δ. τοὺς βοῦς; — ὑπὸ τὸ ζυγόν.*

    **προσάπτω** = πρός + ἅπτω (= προσαρτώ), συνδυάζεται και με πρός + αἰτ., και απλώς με τη δοτική:
    *ὁ Δ. προσάπτει τὸ ἄροτρον πρὸς τὸ ζυγόν* = *ὁ Δ. προσάπτει τὸ ἄροτρον τῷ ζυγῷ.*
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Λέξεις · Words, words

    **πληθύνω** = ἐκ ὀλίγου πολὺν ποιῶ — умножаю (делаю из малого многое)
    **ἕλκω** = ὄπισθεν φέρω, ἄγω — тащу, волоку: *οἱ βόες ἕλκουσιν τὸ ἄροτρον.*
    **ἀκολουθέω + δοτ.** = ὄπισθεν + γεν. βαδίζω — следую (за кем-л.): *ὁ γεωργὸς ἀκολουθεῖ.*
    **καθίζω** — сажусь · **ἡσυχάζω** — отдыхаю, затихаю · **ἐπαίρω ἐμαυτόν** — встаю, поднимаюсь
    **τύπτω** — бью, ударяю: *ἄνθρωπός τις τύπτει ἄλλον τινὰ ἄνθρωπον.*
    **ἡ ὑστεραία (ἡμέρα)** — следующий день: *ὑστεραῖος* 1, 2, 3, 4… — считаем по порядку

    **ὁ κατάρατος ἄνθρωπος** = ὁ μάλα κακὸς ἄνθρωπος — проклятый человек = очень плохой человек
    """, "en": r"""
    ## Λέξεις · Words, words

    **πληθύνω** = ἐκ ὀλίγου πολὺν ποιῶ — I multiply (I make much out of little)
    **ἕλκω** = ὄπισθεν φέρω, ἄγω — I drag, haul: *οἱ βόες ἕλκουσιν τὸ ἄροτρον.*
    **ἀκολουθέω + δοτ.** = ὄπισθεν + γεν. βαδίζω — I follow (someone): *ὁ γεωργὸς ἀκολουθεῖ.*
    **καθίζω** — I sit down · **ἡσυχάζω** — I rest, I become quiet · **ἐπαίρω ἐμαυτόν** — I stand up, I rise
    **τύπτω** — I hit, I strike: *ἄνθρωπός τις τύπτει ἄλλον τινὰ ἄνθρωπον.*
    **ἡ ὑστεραία (ἡμέρα)** — the next day: *ὑστεραῖος* 1, 2, 3, 4… — we count in order

    **ὁ κατάρατος ἄνθρωπος** = ὁ μάλα κακὸς ἄνθρωπος — a cursed man = a very bad man
    """, "el": r"""
    ## Λέξεις · Λόγια, λόγια

    **πληθύνω** = ἐκ ὀλίγου πολὺν ποιῶ — πολλαπλασιάζω (κάνω πολλά από λίγα)
    **ἕλκω** = ὄπισθεν φέρω, ἄγω — σέρνω, τραβώ: *οἱ βόες ἕλκουσιν τὸ ἄροτρον.*
    **ἀκολουθέω + δοτ.** = ὄπισθεν + γεν. βαδίζω — ακολουθώ (κάποιον): *ὁ γεωργὸς ἀκολουθεῖ.*
    **καθίζω** — κάθομαι · **ἡσυχάζω** — ξεκουράζομαι, ησυχάζω · **ἐπαίρω ἐμαυτόν** — σηκώνομαι, ανορθώνομαι
    **τύπτω** — χτυπώ, πλήττω: *ἄνθρωπός τις τύπτει ἄλλον τινὰ ἄνθρωπον.*
    **ἡ ὑστεραία (ἡμέρα)** — η επόμενη μέρα: *ὑστεραῖος* 1, 2, 3, 4… — μετράμε με τη σειρά

    **ὁ κατάρατος ἄνθρωπος** = ὁ μάλα κακὸς ἄνθρωπος — καταραμένος άνθρωπος = πολύ κακός άνθρωπος
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_DIR, NB_REMOTE, gu):
    for _pdf in (
        'κεφΙΙ(1,5).pdf',
        'κεφΙΙ(1,5)_λέξεις.pdf',
        'κεφΙΙ(2,5)_ἀσκήματα.pdf',
        'Κεφ_II2_μετάφρασις+ἀσκήματατέλος.pdf',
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
    _prev_remote = NB_REMOTE.replace("/2026_07_07", "/2026_07_03")
    mo.md({"ru": f"""
    ## τὸ προστεταγμένον · Домашнее задание

    1. **αὖθις ἀναγιγνώσκετε** — ещё раз перечитайте начало второй главы (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), упражнения ко второму уроку:
       - **2.1 + 2.2** — заполните (γεμίζετε)
       - **2.3 + 2.4** — впишите правильные окончания (склонение и спряжение)

    3. **ἀσκήματα ποιεῖτε** из файла [Κεφ.II(2)\\_μετάφρασις.pdf]({_prev_remote}/Κεφ.II(2)_μετάφρασις.pdf)
    """, "en": f"""
    ## τὸ προστεταγμένον · Homework

    1. **αὖθις ἀναγιγνώσκετε** — reread the beginning of the second chapter once more (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), exercises for the second lesson:
       - **2.1 + 2.2** — fill in (γεμίζετε)
       - **2.3 + 2.4** — write the correct endings (declension and conjugation)

    3. **ἀσκήματα ποιεῖτε** from the file [Κεφ.II(2)\\_μετάφρασις.pdf]({_prev_remote}/Κεφ.II(2)_μετάφρασις.pdf)
    """, "el": f"""
    ## τὸ προστεταγμένον · Εργασία για το σπίτι

    1. **αὖθις ἀναγιγνώσκετε** — ξαναδιαβάστε την αρχή του δεύτερου κεφαλαίου (Κεφ. II).

    2. **Μελετήματα** (Carmelo Consoli), ασκήσεις για το δεύτερο μάθημα:
       - **2.1 + 2.2** — συμπληρώστε (γεμίζετε)
       - **2.3 + 2.4** — γράψτε τις σωστές καταλήξεις (κλίση και συζυγία)

    3. **ἀσκήματα ποιεῖτε** από το αρχείο [Κεφ.II(2)\\_μετάφρασις.pdf]({_prev_remote}/Κεφ.II(2)_μετάφρασις.pdf)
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
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [κεφΙΙ(1,5).pdf]({NB_REMOTE}/κεφΙΙ(1,5).pdf) · [κεφΙΙ(1,5)\\_λέξεις.pdf]({NB_REMOTE}/κεφΙΙ(1,5)_λέξεις.pdf) · [κεφΙΙ(2,5)\\_ἀσκήματα.pdf]({NB_REMOTE}/κεφΙΙ(2,5)_ἀσκήματα.pdf) · [Athenaze\\_2\\_vocabula.pdf]({NB_REMOTE}/Athenaze_2_vocabula.pdf) · [CONSPECTVS GRAMMATICVS II.pdf]({NB_REMOTE}/CONSPECTVS GRAMMATICVS II_graecus.pdf)
    """)
    return


@app.cell(hide_code=True)
def _(cfg, mo):
    import eee_project as eee
    from ancient_greek_backend_eee import AncientGreekBackend
    from eee_project import GreekUtils, ANCIENT_GREEK, setup_ancient_greek
    from pathlib import Path as _Path
    NB_DIR = _Path(__file__).parent
    NB_REMOTE = cfg.nb_remote("2026_07_07")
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
    _prev_url, _next_url = cfg.adjacent_urls("2026_07_07/")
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
