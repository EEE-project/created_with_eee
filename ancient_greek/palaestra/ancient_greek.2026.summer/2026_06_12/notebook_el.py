# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo>=0.25.1",
#     "eee-project>=1.28.0",
#     "ancient-greek-backend-eee>=2.0.0",
# ]
# ///

import marimo

__generated_with = "0.23.13"
app = marimo.App(width="medium", app_title="Ancient Greek, Beginner Level — Lesson 2 · 12.06.2026: Accents and Prosody")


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
               ga_config=cfg.ga_config(), same_window=True, page_titles=cfg.page_titles(_TITLES, "2026_06_12/"))
    return (cfg,)


@app.cell(hide_code=True)
def _(bridge, lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel, bridge)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    # Δίδαγμα 2
    **Αρχαία Ελληνικά, Επίπεδο Αρχαρίων — Παλαίστρα · Καλοκαίρι 2026**
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## ἡ προσῳδία · Το σύστημα των τόνων

    Τρία τονικά σημάδια:

    | Σημάδι | Όνομα | Πότε μπαίνει |
    |:----:|------|-------------------|
    | ´ | τόνος **ὀξύς** / οξεία | σε οποιαδήποτε συλλαβή |
    | \` | τόνος **βαρύς** / βαρεία | αντικαθιστά την οξεία στο ὀξύτονον πριν από άλλον τόνο |
    | ˜ | τόνος **περισπώμενος** / περισπωμένη | μόνο σε **μακρά** συλλαβή |

    Πέντε θέσεις του τόνου (τόποι τοῦ τόνου):

    | Θέση | ρήμα | Παραδείγματα |
    |---------|------|---------|
    | οξεία στην τελευταία συλλαβή | **ὀξύτονον** | ὁ ἀγρ**ό**ς, ὁ γεωργ**ό**ς |
    | οξεία στην παραλήγουσα | **παροξύτονον** | ὁ λ**ί**θος, ὁ π**ό**νος, τὸ δ**έ**νδρον |
    | οξεία στην προπαραλήγουσα | **προπαροξύτονον** | ὁ **ἄ**νθρωπος, τὸ θ**έ**ατρον |
    | περισπωμένη στην τελευταία συλλαβή | **περισπώμενον** | πον**ῶ**, φ**ῶ**ς, π**ῦ**ρ |
    | περισπωμένη στην παραλήγουσα | **προπερισπώμενον** | ὁ κλ**ῆ**ρος, ὁ σ**ῖ**τος, ὁ ο**ἶ**κος |

    **Βαρύτονα** = όλες οι λέξεις με τόνο **όχι στην τελευταία** συλλαβή (παροξύτονον, προπαροξύτονον, περισπώμενον, προπερισπώμενον).
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## μόρα · Η ποσότητα των φωνηέντων

    Βραχέα φωνήεντα — 2: **ε, ο** (1 μόρα).  Μακρά φωνήεντα — 2: **η = εε, ω = οο** (2 μόρες).

    | | Βραχέα (1 μόρα) | Μακρά (2 μόραι) |
    |-|:---:|:---:|
    | σειρά του *o* | ο | ω = οο |
    | σειρά του *e* | ε | η = εε |

    Τα υπόλοιπα (α, ι, υ, δίφθογγοι) — ανάλογα με τα συμφραζόμενα· οι δίφθογγοι = 2 μόρες.

    Σε **μακρό** φωνήεν:
    - **οξεία** (´) = ο τόνος στη **2η μόρα**: ώ = ο**ό** → γεωργ**ό**ς
    - **περισπωμένη** (˜) = ο τόνος αρχίζει από την **1η μόρα**: ῶ = **ό**ὸ → κλ**ῆ**ρος, φ**ῶ**ς
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## τόνος βαρύς · Η βαρεία

    Η βαρεία (`) μπορεί να εμφανιστεί υπό τρεις προϋποθέσεις ταυτόχρονα:

    1. **Μόνο στη θέση της οξείας** — αντικαθιστά την οξεία, αλλά όχι την περισπωμένη
    2. **Μόνο σε λέξεις τύπου ὀξύτονον** — λέξεις με οξεία στην τελευταία συλλαβή
    3. **Μόνο αν η επόμενη λέξη έχει δικό της τόνο**

    | Μεμονωμένα | Μέσα σε πρόταση |
    |:---:|:---:|
    | τ**ό** | τ**ὸ** βιβλίον |

    *Παράδειγμα:* **ἀναγιγνώσκω τὸ βιβλίον** — το άρθρο τό πριν από τη λέξη βιβλίον που έχει τόνο → τ**ὸ** βιβλίον.
    *Μεμονωμένα:* «δώσε μου τ**ό**» — η οξεία μένει.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## Αναδρομικός τόνος · Μετατόπιση πριν από μακρά κατάληξη

    **Στα ρήματα** ο τόνος είναι **αναδρομικός**: τείνει να βρίσκεται όσο γίνεται μακρύτερα από το τέλος.

    | ὁριστική | προστακτική | Εξήγηση |
    |:---:|:---:|:---|
    | ἀκο**ύ**ω | **ἄ**κουε | -ε είναι βραχύ → ο τόνος μπορεί να μείνει στην 3η συλλαβή από το τέλος· -ου είναι μακρό |
    | ἀναγιγν**ώ**σκω | ἀναγ**ί**γνωσκε | -ε είναι βραχύ → η 3η συλλαβή από το τέλος |

    **Κανόνας: ο τόνος ΔΕΝ μπορεί να βρίσκεται στην 3η συλλαβή από το τέλος, όταν η τελική συλλαβή είναι μακρά.**

    | Βραχεία κατάληξη | Μακρά κατάληξη |
    |:---:|:---:|
    | τὸ θ**έ**ατρ**ον** | ἐν τῷ θε**ά**τρ**ῳ** |
    | ὁ κλ**ῆ**ρ**ος** | ἐν τῷ κλ**ή**ρ**ῳ** |

    Επιπλέον: οι καταλήξεις **-οι / -αι στο απόλυτο τέλος της λέξης θεωρούνται βραχείες** (μόνο για τον τόνο):

    | Τύπος | Τόνος |
    |:---:|:---|
    | **ἄ**νθρωπος | στην 3η από το τέλος: -ος είναι βραχύ |
    | **ἄ**νθρωποι | στην 3η από το τέλος: -οι στο τέλος = βραχύ! |
    | ἀνθρώποις | στη 2η από το τέλος: -οις είναι μακρό → δεν γίνεται στην 3η |
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## τὰ προκλιτικά · Οι προκλιτικές λέξεις

    Λέξεις **χωρίς δικό τους τόνο**, που προσκολλώνται στην επόμενη λέξη:

    | Ομάδα | Λέξεις |
    |--------|-------|
    | Άρθρο (ονομ. ενικού και πληθυντικού, αρσ. και θηλ.) | **ὁ**, **οἱ**, **ἡ**, **αἱ** |
    | Προθέσεις | **ἐκ / ἐξ**, **ἐν**, **εἰς** |
    | Μόρια | **οὐ / οὐχ / οὐκ**, **εἰ**, **ὡς** |

    *Όλες οι άλλες μορφές του άρθρου (τοῦ, τῷ, τόν, τήν…) έχουν τόνο.*
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": "", "el": r"""
    ## τὰ ἐγκλιτικά · Εγκλιτικές λέξεις

    **Οι εγκλιτικές λέξεις** χάνουν τον δικό τους τόνο, όταν προσκολλώνται στην προηγούμενη λέξη.

    | εἰμί | τίς / τί |
    |:---:|:---:|
    | εἰμί, **ἐστί**, ἐσμέν, ἐστέ, **εἰσί(ν)** | τίς, τί |

    **αἱ μεταβολαί** — αλλαγές της προηγούμενης λέξης πριν από εγκλιτική λέξη:

    | Τύπος λέξης | + τίς | + ἐστί |
    |-----------|:-----:|:------:|
    | ὀξύτονον: ἀγρός | ἀγρός τις | ἀγρός ἐστι |
    | παροξύτονον: λίθος | λίθος τις | λίθος **ἐστί** |
    | **προπαροξύτονον**: ἄνθρωπος | ἄνθρωπ**ό**ς τις | ἄνθρωπ**ό**ς ἐστι |
    | περισπώμενον: φῶς | φῶς τι | φῶς ἐστι |
    | **προπερισπώμενον**: οἶκος | οἶκ**ό**ς τις | οἶκ**ό**ς ἐστι |

    Στις προπαροξύτονες και στις προπερισπώμενες λέξεις εμφανίζεται **πρόσθετος τόνος** στην τελευταία συλλαβή.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": "", "el": fr"""
    ## τὸ δεύτερον προστεταγμένον · Εργασία για το σπίτι

    Αρχείο: [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)

    1. **Εργασία 1** — βαρύτονα: γράψτε τον τόνο που *μπορεί* να έχει κάθε λέξη και τον τόνο που *πρέπει* να έχει.
    2. **Εργασία 2** — λέξεις με τόνο στην τελευταία συλλαβή: ποιες *πρέπει* να είναι ὀξύτονα και ποιες *μπορούν* να είναι περισπώμενα;
    3. **Εργασία 3** — βάλτε τον τόνο στην υπογραμμισμένη συλλαβή.
    4. **Εργασίες 4–8** — συμπληρώστε τα κενά στα ζεύγη ὁριστική ↔ προστακτική.
    5. **Εργασία 9** — αντώνυμο: δῆλόν ἐστιν ↔ ??? ἐστιν.

    ⚠️ Μην κοιτάτε τα λεξικά — οι ασκήσεις ελέγχουν την κατανόηση των κανόνων, όχι την ορθότητα των τόνων.
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(mo):
    import eee_project as _eee
    gu = _eee.GreekUtils(mo_module=mo, config=_eee.ANCIENT_GREEK)
    return (gu,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": "", "el": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Greek Letter Practice]({NB_REMOTE}/Greek%20Letter%20Practice%20-%20Vanguard%20Education.pdf) · [Ασκήσεις γραφής.pdf]({NB_REMOTE}/Прописи.pdf) · [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)
    """}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, cfg, mo):
    from eee_project import GreekUtils, ANCIENT_GREEK
    from eee_project.notebook_utils import eee_footer
    from pathlib import Path as _Path

    _gu = GreekUtils(mo_module=mo, config=ANCIENT_GREEK)
    NB_REMOTE = cfg.nb_remote("2026_06_12")
    for _pdf in (
        "Greek Letter Practice - Vanguard Education.pdf",
        "Прописи.pdf",
        "τόνος+λέξεις(προλεγόμενον).pdf",
    ):
        _gu.ensure_file(_pdf, nb_dir=_Path(__file__).parent, remote_base=NB_REMOTE)

    _prev_url, _next_url = cfg.adjacent_urls("2026_06_12/")
    eee_footer(mo, lang=lang_sel.value, prev_url=_prev_url, next_url=_next_url, same_window=True)
    return (NB_REMOTE,)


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
