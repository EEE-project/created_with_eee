# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "eee-project>=1.28.0",
#     "marimo>=0.25.1",
# ]
# ///

import marimo

__generated_with = "0.23.14"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    from eee_project import ConfigStore
    from eee_project.notebook_utils import parent_back_url
    _ROOT = "https://raw.githubusercontent.com/EEE-project/created_with_eee/main"
    cfg = ConfigStore.from_file_or_url(
        __file__,
        f"{_ROOT}/modern_greek/b1greeklanguageandculture/kavafis_ithaki/index.tsv",
        ga=f"{_ROOT}/ga.json",
    )
    back_url = parent_back_url(f"{_ROOT}/modern_greek/b1greeklanguageandculture/index.tsv")
    return back_url, cfg


@app.cell(hide_code=True)
def _(back_url, cfg, lang_sel, mo):
    from eee_project import eee_topbar
    eee_topbar(mo, back_url=back_url, lang=lang_sel.value, titles={
        "ru": "Καβάφης — Ιθάκη", "el": "Καβάφης — Ιθάκη", "en": "Kavafis — Ithaki",
    }, parent_titles={
        "ru": "B1: Греческий язык и культура", "el": "B1: Ελληνική Γλώσσα και Πολιτισμός", "en": "B1: Greek Language and Culture",
    }, style="index", ga_config=cfg.ga_config(), same_window=True)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project import language_picker
    language_picker(mo, lang_sel)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project.notebook_utils import eee_index_header
    eee_index_header(mo, lang_sel.value, {
        "ru": ("Καβάφης — Ιθάκη", "B1: Греческий язык и культура"),
        "el": ("Καβάφης — Ιθάκη", "B1: Ελληνική Γλώσσα και Πολιτισμός"),
        "en": ("Kavafis — Ithaki", "B1: Greek Language and Culture"),
    })
    return


@app.cell(hide_code=True)
def _(cfg, lang_sel, mo):
    from eee_project.notebook_utils import eee_card_list
    eee_card_list(mo, cfg, lang_sel.value, same_window=True)
    return


@app.cell(hide_code=True)
def _(lang_sel, mo):
    from eee_project.notebook_utils import eee_footer
    eee_footer(mo, lang=lang_sel.value)
    return


@app.cell(hide_code=True)
def _(mo):
    lang_sel = mo.ui.dropdown(
        options={"English": "en", "Русский": "ru", "Ελληνικά": "el"},
        value="Ελληνικά",
        label="🌐",
    )
    return (lang_sel,)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


if __name__ == "__main__":
    app.run()
