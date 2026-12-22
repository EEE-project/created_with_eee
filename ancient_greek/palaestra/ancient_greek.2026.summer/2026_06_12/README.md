# Language files of this folder

`notebook.py` is the source notebook: it holds the text of all languages and a language selector.
`python -m eee_project.split_lesson` made one notebook for each language from it. A language notebook has the same cells in the same order.
It differs from the source in the language selector (fixed to one language), 27 dict values and 0 if-chains: the text of the other languages is empty there.

## Files by language

| Language | Notebook | Other files of this language |
|:--|:--|:--|
| Russian (`ru`) | `notebook_ru.py` | - |
| Greek (`el`) | `notebook_el.py` | - |
| English (`en`) | `notebook_en.py` | - |

The list shows the files that were in the folder when the notebooks were made, without the files that git ignores.

## Files for all languages

`notebook.py`, `Greek Letter Practice - Vanguard Education.pdf`, `τόνος+λέξεις(προλεγόμενον).pdf`, `Прописи.pdf`

## Rules

- In a language notebook, change only the text of its language.
- To bring the changed texts back into `notebook.py`: run `python -m eee_project.join_lesson notebook.py` (it shows what would change), then `python -m eee_project.join_lesson notebook.py --write`.
- To change any other line: (1) join as above; (2) change `notebook.py`; (3) delete the language notebooks and make them again.
