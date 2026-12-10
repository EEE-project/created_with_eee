# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "eee-project>=1.28.0",
#     "marimo>=0.25.1",
# ]
# ///

import marimo

__generated_with = "0.23.10"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import ConfigStore, eee_topbar
    from eee_project.notebook_utils import parent_back_url
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(
        __file__,
        f"{_ROOT}/modern_greek/ellinika_b/index.tsv",
        ga=f"{_ROOT}/ga.json",
    )
    back_url = parent_back_url(f"{_ROOT}/modern_greek/index.tsv")
    eee_topbar(mo, back_url=back_url, lang=lang_sel.value, titles={
        "ru": "Ελληνικά Β1", "el": "Ελληνικά Β1", "en": "Ελληνικά Β1",
    }, parent_titles={
        "ru": "Νέα Ελληνικά", "el": "Νέα Ελληνικά", "en": "Modern Greek",
    }, style="index", ga_config=cfg.ga_config(), same_window=True)
    return (cfg,)


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project.notebook_utils import eee_index_header
    eee_index_header(mo, lang_sel.value, {
        "ru": ("Ελληνικά Β1 — Интерактивные конспекты", "Уроки современного греческого языка"),
        "el": ("Ελληνικά Β1 — Διαδραστικά Τετράδια", "Μαθήματα σύγχρονων ελληνικών"),
        "en": ("Ελληνικά Β1 — Interactive Notebooks", "Modern Greek language lessons"),
    }, lang_fallback="en")
    return


@app.cell(hide_code=True)
def _(cfg, lang_sel, mo):
    from eee_project.notebook_utils import eee_card_list
    eee_card_list(mo, cfg, lang_sel.value, lang_fallback="en", same_window=True)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project.notebook_utils import eee_footer
    eee_footer(mo, lang=lang_sel.value)
    return


@app.cell(hide_code=True)
def _(mo):
    lang_sel = mo.ui.dropdown(
        options={"Ελληνικά": "el", "Русский": "ru", "English": "en"},
        value="English",
        label="🌐",
    )
    return (lang_sel,)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


if __name__ == "__main__":
    app.run()
