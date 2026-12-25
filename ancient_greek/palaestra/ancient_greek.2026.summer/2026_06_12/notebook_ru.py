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
    _TITLES = {"ru": "Древнегреческий язык, начальный уровень", "en": "", "el": ""}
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
    mo.md({"ru": r"""
    # Δίδαγμα 2
    **Древнегреческий язык, начальный уровень — Palaestra · Лето 2026**
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## ἡ προσῳδία · Система ударений

    Три знака ударения:

    | Знак | Название | Когда ставится |
    |:----:|----------|----------------|
    | ´ | τόνος **ὀξύς** / острое | на любом слоге |
    | \` | τόνος **βαρύς** / тупое | заменяет острое у ὀξύτονον перед другим ударением |
    | ˜ | τόνος **περισπώμενος** / облегчённое | только на **долгом** слоге |

    Пять позиций ударения (τόποι τοῦ τόνου):

    | Позиция | ῥῆμα | Примеры |
    |---------|------|---------|
    | острое на последнем слоге | **ὀξύτονον** | ὁ ἀγρ**ό**ς, ὁ γεωργ**ό**ς |
    | острое на предпоследнем | **παροξύτονον** | ὁ λ**ί**θος, ὁ π**ό**νος, τὸ δ**έ**νδρον |
    | острое на 3-м от конца | **προπαροξύτονον** | ὁ **ἄ**νθρωπος, τὸ θ**έ**ατρον |
    | облегч. на последнем | **περισπώμενον** | πον**ῶ**, φ**ῶ**ς, π**ῦ**ρ |
    | облегч. на предпоследнем | **προπερισπώμενον** | ὁ κλ**ῆ**ρος, ὁ σ**ῖ**τος, ὁ ο**ἶ**κος |

    **Barytona** = все слова, у которых ударение **не на последнем** слоге (παροξύτονον, προπαροξύτονον, περισπώμενον, προπερισπώμενον).
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## μόρα · Количество звуков

    Кратких гласных — 2: **ε, ο** (1 мора).  Долгих — 2: **η = εε, ω = οο** (2 моры).

    | | Краткие (1 μόρα) | Долгие (2 μόραι) |
    |-|:---:|:---:|
    | *o*-ряд | ο | ω = οο |
    | *e*-ряд | ε | η = εε |

    Остальные (α, ι, υ, дифтонги) — по ситуации; дифтонги = 2 моры.

    На **долгой** гласной:
    - **острое** (´) = акцент на **2-й море**: ώ = ο**ό** → γεωργ**ό**ς
    - **облегчённое** (˜) = акцент начинается с **1-й моры**: ῶ = **ό**ὸ → κλ**ῆ**ρος, φ**ῶ**ς
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## τόνος βαρύς · Тупое ударение

    Тупое ударение (`) может появиться при трёх условиях одновременно:

    1. **Только на месте острого** — оно заменяет острое, но не облегчённое
    2. **Только у слов ὀξύτονον** — у которых острое стоит на последнем слоге
    3. **Только если следующее слово имеет собственное ударение**

    | Изолированно | В контексте |
    |:---:|:---:|
    | τ**ό** | τ**ὸ** βιβλίον |

    *Пример:* **ἀναγιγνώσκω τὸ βιβλίον** — артикль τό перед ударным βιβλίον → τ**ὸ** βιβλίον.
    *Изолированно:* «дай мне τ**ό**» — острое остаётся.
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## Рецессивное ударение · Смещение при долгом окончании

    **У глаголов** ударение **рецессивное**: стремится стоять как можно дальше от конца.

    | ὁριστική | προστακτική | Пояснение |
    |:---:|:---:|:---|
    | ἀκο**ύ**ω | **ἄ**κουε | -ε краткое → можно на 3-м; -ου долгое |
    | ἀναγιγν**ώ**σκω | ἀναγ**ί**γνωσκε | -ε краткое → 3-й от конца |

    **Правило: ударение НЕ может стоять на 3-м слоге от конца, если конечный долгий.**

    | Краткое окончание | Долгое окончание |
    |:---:|:---:|
    | τὸ θ**έ**ατρ**ον** | ἐν τῷ θε**ά**τρ**ῳ** |
    | ὁ κλ**ῆ**ρ**ος** | ἐν τῷ κλ**ή**ρ**ῳ** |

    Кроме того: **-οι / -αι в абсолютном конце слова считаются краткими** (только для ударения):

    | Форма | Ударение |
    |:---:|:---|
    | **ἄ**νθρωπος | на 3-м: -ος краткое |
    | **ἄ**νθρωποι | на 3-м: -οι в конце = краткое! |
    | ἀνθρώποις | на 2-м: -οις долгое → нельзя на 3-м |
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## τὰ προκλιτικά · Проклитики

    Слова **без собственного ударения**, примыкающие к следующему:

    | Группа | Слова |
    |--------|-------|
    | Артикль (им. п. ед. и мн. ч., м. и ж. р.) | **ὁ**, **οἱ**, **ἡ**, **αἱ** |
    | Предлоги | **ἐκ / ἐξ**, **ἐν**, **εἰς** |
    | Частицы | **οὐ / οὐχ / οὐκ**, **εἰ**, **ὡς** |

    *Все остальные формы артикля (τοῦ, τῷ, τόν, τήν…) — с ударением.*
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    mo.md({"ru": r"""
    ## τὰ ἐγκλιτικά · Энклитики

    **Энклитики** теряют своё ударение, примыкая к предыдущему слову.

    | εἰμί | τίς / τί |
    |:---:|:---:|
    | εἰμί, **ἐστί**, ἐσμέν, ἐστέ, **εἰσί(ν)** | τίς, τί |

    **αἱ μεταβολαί** — изменение предшествующего слова перед энклитиком:

    | Тип слова | + τίς | + ἐστί |
    |-----------|:-----:|:------:|
    | ὀξύτονον: ἀγρός | ἀγρός τις | ἀγρός ἐστι |
    | παροξύτονον: λίθος | λίθος τις | λίθος **ἐστί** |
    | **προπαροξύτονον**: ἄνθρωπος | ἄνθρωπ**ό**ς τις | ἄνθρωπ**ό**ς ἐστι |
    | περισπώμενον: φῶς | φῶς τι | φῶς ἐστι |
    | **προπερισπώμενον**: οἶκος | οἶκ**ό**ς τις | οἶκ**ό**ς ἐστι |

    У проп.-оксит. и проперисп. слов появляется **дополнительное ударение** на последнем слоге.
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(lang_sel, NB_REMOTE, mo):
    mo.md({"ru": fr"""
    ## τὸ δεύτερον προστεταγμένον · Домашнее задание

    Файл: [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)

    1. **Задание 1** — barytona: укажите, какое ударение *может* иметь и какое *должно* иметь каждое слово.
    2. **Задание 2** — слова с ударением на последнем слоге: какие *должны* быть ὀξύτονα, а какие *могут* быть περισπώμενα?
    3. **Задание 3** — поставьте ударение на подчёркнутый слог.
    4. **Задания 4–8** — заполните пропуски в парах ὁριστική ↔ προστακτική.
    5. **Задание 9** — антоним: δῆλόν ἐστιν ↔ ??? ἐστιν.

    ⚠️ Не подглядывайте в словари — задания проверяют понимание правил, а не правильность акцентов.
    """, "en": "", "el": ""}[lang_sel.value])
    return


@app.cell(hide_code=True)
def _(mo):
    import eee_project as _eee
    gu = _eee.GreekUtils(mo_module=mo, config=_eee.ANCIENT_GREEK)
    return (gu,)


@app.cell(hide_code=True)
def _(gu, lang_sel, NB_REMOTE, mo):
    mo.md({"ru": f"""
    {gu.ui_label('lesson_materials_label', lang_sel.value)} [Greek Letter Practice]({NB_REMOTE}/Greek%20Letter%20Practice%20-%20Vanguard%20Education.pdf) · [Прописи.pdf]({NB_REMOTE}/Прописи.pdf) · [τόνος+λέξεις(προλεγόμενον).pdf]({NB_REMOTE}/τόνος+λέξεις(προλεγόμενον).pdf)
    """, "en": "", "el": ""}[lang_sel.value])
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
    lang_sel = language_selector(mo, bridge, options={"Русский": "ru"}, default="ru")  # eee-split lang=ru orig=language_selector(mo, bridge)
    return (lang_sel,)


if __name__ == "__main__":
    app.run()
