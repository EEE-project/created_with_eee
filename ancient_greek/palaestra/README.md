# Palaestra — Ancient Greek

Interactive notebooks for an Ancient Greek beginners course, built with [EEE](https://codeberg.org/EEE-project/eee-project) and [Marimo](https://marimo.io).

**Live:**
- [GitHub Pages](https://eee-project.github.io/created_with_eee/ancient_greek/palaestra/ancient_greek.2026.summer/)
- [GitLab Pages](https://eee-project.gitlab.io/created-with-eee-palaestra/) (split into its own project — GitLab's 1GB Pages limit)
- [Codeberg Pages](https://eee-project.codeberg.page/created_with_eee/ancient_greek/palaestra/ancient_greek.2026.summer/)

## Courses

| Directory | Course |
|---|---|
| `ancient_greek.2026.summer/` | Summer 2026 intensive, chapters I–II (Athenaze) |

## Running notebooks

### From the browser (no install)

Open any of the **Live** links above for a clickable card per lesson (icon,
title, description, direct link) — no need to open `index.tsv` directly.

### Locally

```bash
# Clone and enter the lesson directory
cd ancient_greek.2026.summer/2026_06_09

# Run with uv (recommended — resolves deps from PEP 723 metadata)
uv run marimo edit notebook.py

# Or with an existing venv
source ~/.venv/eee/bin/activate
marimo edit notebook.py
```

The notebook opens in your browser. All exercises are interactive.

## Course structure

```
ancient_greek.2026.summer/
  index.tsv          ← lesson index (URLs, titles, descriptions)
  notebook.py          ← course index / lesson selector
  2026_06_09/          ← Занятие 1: Алфавит и повелительное наклонение
  2026_06_12/          ← Занятие 2: Ударения и просодия
  2026_06_16/          ← Занятие 3: Глаголы и синтаксис
  2026_06_19/          ← Занятие 4: Средний залог и II склонение
  2026_06_23/          ← Занятие 5: Спряжение и падежи
  2026_06_26/          ← Занятие 6: II склонение и падежи
  2026_07_01/          ← Занятие 7: Κεφάλαιον II (verbs)
  2026_07_03/          ← Занятие 8: Κεφάλαιον II (nouns)
  2026_07_07/          ← Занятие 9: Κεφάλαιον II (imperative, cases)
  2026_07_10/          ← Занятие 10: Κεφάλαιον II (syntax)
```

Each lesson directory contains:

```
notebook.py            ← main interactive notebook
verbs_ru.tsv, verbs_en.tsv, verbs_el.tsv  ← vocabulary (Word + Translation), one file per language
nouns_ru.tsv, nouns_en.tsv, nouns_el.tsv  ← same format
*.pdf                  ← handouts referenced in the homework cell
```

## Dependencies

- Python ≥ 3.12
- [`eee_project`](https://codeberg.org/EEE-project/eee-project) — quiz framework, utils, navigation
- [`ancient_greek_backend_eee`](https://codeberg.org/EEE-project/ancient-greek-backend-eee) — morphology engine (Pratt + LTRG + Homer lexicons)
- `anywidget` — custom polytonic input widget (ParadigmFormWidget)

Dependencies are declared as PEP 723 metadata in each `notebook.py` — `uv run marimo edit notebook.py` installs them automatically.

## Agent/developer reference

See [`ancient_greek.2026.summer/AGENTS.md`](ancient_greek.2026.summer/AGENTS.md) for cell structure, exercise patterns, TSV format, and how to add new lessons.
