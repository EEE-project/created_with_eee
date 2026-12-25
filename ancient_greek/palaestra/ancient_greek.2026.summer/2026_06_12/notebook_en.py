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
    _TITLES = {"ru": "", "en": "Ancient Greek, Beginner Level", "el": ""}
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
    mo.md({"ru": "", "en": r"""
    # Δίδαγμα 2
    **Ancient Greek, Beginner Level — Palaestra · Summer 2026**
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## ἡ προσῳδία · The accent system

    Three accent signs:

    | Sign | Name | When it is placed |
    |:----:|------|-------------------|
    | ´ | τόνος **ὀξύς** / acute | on any syllable |
    | \` | τόνος **βαρύς** / grave | replaces the acute in ὀξύτονον before another accent |
    | ˜ | τόνος **περισπώμενος** / circumflex | only on a **long** syllable |

    Five accent positions (τόποι τοῦ τόνου):

    | Position | ῥῆμα | Examples |
    |---------|------|---------|
    | acute on the last syllable | **ὀξύτονον** | ὁ ἀγρ**ό**ς, ὁ γεωργ**ό**ς |
    | acute on the penultimate syllable | **παροξύτονον** | ὁ λ**ί**θος, ὁ π**ό**νος, τὸ δ**έ**νδρον |
    | acute on the third syllable from the end | **προπαροξύτονον** | ὁ **ἄ**νθρωπος, τὸ θ**έ**ατρον |
    | circumflex on the last syllable | **περισπώμενον** | πον**ῶ**, φ**ῶ**ς, π**ῦ**ρ |
    | circumflex on the penultimate syllable | **προπερισπώμενον** | ὁ κλ**ῆ**ρος, ὁ σ**ῖ**τος, ὁ ο**ἶ**κος |

    **Barytona** = all words whose accent is **not on the last** syllable (παροξύτονον, προπαροξύτονον, περισπώμενον, προπερισπώμενον).
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## μόρα · Vowel quantity

    Short vowels — 2: **ε, ο** (1 mora).  Long vowels — 2: **η = εε, ω = οο** (2 morae).

    | | Short (1 μόρα) | Long (2 μόραι) |
    |-|:---:|:---:|
    | *o*-series | ο | ω = οο |
    | *e*-series | ε | η = εε |

    The others (α, ι, υ, diphthongs) — depending on the context; diphthongs = 2 morae.

    On a **long** vowel:
    - **acute** (´) = the accent on the **2nd mora**: ώ = ο**ό** → γεωργ**ό**ς
    - **circumflex** (˜) = the accent starts on the **1st mora**: ῶ = **ό**ὸ → κλ**ῆ**ρος, φ**ῶ**ς
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## τόνος βαρύς · Grave accent

    The grave accent (`) can appear under three conditions at the same time:

    1. **Only in place of the acute** — it replaces the acute, but not the circumflex
    2. **Only in words of the type ὀξύτονον** — words that have the acute on the last syllable
    3. **Only if the next word has its own accent**

    | In isolation | In context |
    |:---:|:---:|
    | τ**ό** | τ**ὸ** βιβλίον |

    *Example:* **ἀναγιγνώσκω τὸ βιβλίον** — the article τό before the accented word βιβλίον → τ**ὸ** βιβλίον.
    *In isolation:* “give me τ**ό**” — the acute stays.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## Recessive accent · Shift with a long ending

    **In verbs** the accent is **recessive**: it tends to stand as far from the end as possible.

    | ὁριστική | προστακτική | Explanation |
    |:---:|:---:|:---|
    | ἀκο**ύ**ω | **ἄ**κουε | -ε is short → the accent can stand on the 3rd syllable from the end; -ου is long |
    | ἀναγιγν**ώ**σκω | ἀναγ**ί**γνωσκε | -ε is short → the 3rd syllable from the end |

    **Rule: the accent CANNOT stand on the 3rd syllable from the end when the final syllable is long.**

    | Short ending | Long ending |
    |:---:|:---:|
    | τὸ θ**έ**ατρ**ον** | ἐν τῷ θε**ά**τρ**ῳ** |
    | ὁ κλ**ῆ**ρ**ος** | ἐν τῷ κλ**ή**ρ**ῳ** |

    In addition: **-οι / -αι at the very end of a word count as short** (for the accent only):

    | Form | Accent |
    |:---:|:---|
    | **ἄ**νθρωπος | on the 3rd from the end: -ος is short |
    | **ἄ**νθρωποι | on the 3rd from the end: -οι at the end = short! |
    | ἀνθρώποις | on the 2nd from the end: -οις is long → not possible on the 3rd |
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## τὰ προκλιτικά · Proclitics

    Words **without their own accent** that attach to the next word:

    | Group | Words |
    |--------|-------|
    | Article (nom. sg. and pl., masc. and fem.) | **ὁ**, **οἱ**, **ἡ**, **αἱ** |
    | Prepositions | **ἐκ / ἐξ**, **ἐν**, **εἰς** |
    | Particles | **οὐ / οὐχ / οὐκ**, **εἰ**, **ὡς** |

    *All the other forms of the article (τοῦ, τῷ, τόν, τήν…) have an accent.*
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": "", "en": r"""
    ## τὰ ἐγκλιτικά · Enclitics

    **Enclitics** lose their own accent when they attach to the previous word.

    | εἰμί | τίς / τί |
    |:---:|:---:|
    | εἰμί, **ἐστί**, ἐσμέν, ἐστέ, **εἰσί(ν)** | τίς, τί |

    **αἱ μεταβολαί** — the preceding word changes before an enclitic:

    | Type of word | + τίς | + ἐστί |
    |-----------|:-----:|:------:|
    | ὀξύτονον: ἀγρός | ἀγρός τις | ἀγρός ἐστι |
    | παροξύτονον: λίθος | λίθος τις | λίθος **ἐστί** |
    | **προπαροξύτονον**: ἄνθρωπος | ἄνθρωπ**ό**ς τις | ἄνθρωπ**ό**ς ἐστι |
    | περισπώμενον: φῶς | φῶς τι | φῶς ἐστι |
    | **προπερισπώμενον**: οἶκος | οἶκ**ό**ς τις | οἶκ**ό**ς ἐστι |

    In proparoxytone and properispomenon words, an **additional accent** appears on the last syllable.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": fr"""
    ## τὸ δεύτερον προστεταγμένον · Homework

    File: [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)

    1. **Task 1** — barytona: state which accent each word *can* have and which accent it *must* have.
    2. **Task 2** — words with the accent on the last syllable: which *must* be ὀξύτονα, and which *can* be περισπώμενα?
    3. **Task 3** — put the accent on the underlined syllable.
    4. **Tasks 4–8** — fill in the gaps in the pairs ὁριστική ↔ προστακτική.
    5. **Task 9** — antonym: δῆλόν ἐστιν ↔ ??? ἐστιν.

    ⚠️ Do not look in dictionaries — the tasks check your understanding of the rules, not the correctness of the accents.
    """, "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(mo):
    import eee_project as _eee
    gu = _eee.GreekUtils(mo_module=mo, config=_eee.ANCIENT_GREEK)
    return (gu,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": "", "en": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Greek Letter Practice]({NB_REMOTE}/Greek%20Letter%20Practice%20-%20Vanguard%20Education.pdf) · [Writing practice.pdf]({NB_REMOTE}/Прописи.pdf) · [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)
    """, "el": ""}[lang_sel.value])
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
    lang_sel = language_selector(mo, bridge, options={"English": "en"}, default="en")  # eee-split lang=en orig=language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
