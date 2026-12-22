# Language files of this folder

`notebook.py` is the source notebook: it holds the text of all languages and a language selector.
`python -m eee_project.split_lesson` made one notebook for each language from it. A language notebook has the same cells in the same order.
It differs from the source in the language selector (fixed to one language), 45 dict values and 0 if-chains: the text of the other languages is empty there.

## Files by language

| Language | Notebook | Other files of this language |
|:--|:--|:--|
| Russian (`ru`) | `notebook_ru.py` | `adjs_ru.tsv`, `verbs_ru.tsv` |
| Greek (`el`) | `notebook_el.py` | `adjs_el.tsv`, `verbs_el.tsv` |
| English (`en`) | `notebook_en.py` | `adjs_en.tsv`, `verbs_en.tsv` |

The list shows the files that were in the folder when the notebooks were made, without the files that git ignores.

## Files for all languages

`notebook.py`, `athenaze_cap1_adjs.yaml`, `athenaze_cap2_adjs.yaml`, `Δίδαγμα α'.pdf`, `ΣΤΟΙΧΕΙΑ.pdf`, `ΤΟ ΠΡΟΛΕΓΟΜΕΝΟΝ ΔΙΔΑΓΜΑ (2).pdf`, `πρῶτον προστεταγμένον.pdf`

## Rules

- In a language notebook, change only the text of its language.
- To bring the changed texts back into `notebook.py`: run `python -m eee_project.join_lesson notebook.py` (it shows what would change), then `python -m eee_project.join_lesson notebook.py --write`.
- To change any other line: (1) join as above; (2) change `notebook.py`; (3) delete the language notebooks and make them again.
