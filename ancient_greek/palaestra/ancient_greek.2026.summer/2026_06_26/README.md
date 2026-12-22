# Language files of this folder

`notebook.py` is the source notebook: it holds the text of all languages and a language selector.
`python -m eee_project.split_lesson` made one notebook for each language from it. A language notebook has the same cells in the same order.
It differs from the source in the language selector (fixed to one language), 66 dict values and 0 if-chains: the text of the other languages is empty there.

## Files by language

| Language | Notebook | Other files of this language |
|:--|:--|:--|
| Russian (`ru`) | `notebook_ru.py` | `cap1_adjectives_ru.tsv`, `cap1_nouns_ru.tsv`, `cap1_particles_ru.tsv`, `cap1_verbs_ru.tsv`, `nouns_ru.tsv`, `verbs_ru.tsv` |
| Greek (`el`) | `notebook_el.py` | `cap1_adjectives_el.tsv`, `cap1_nouns_el.tsv`, `cap1_particles_el.tsv`, `cap1_verbs_el.tsv`, `nouns_el.tsv`, `verbs_el.tsv` |
| English (`en`) | `notebook_en.py` | `cap1_adjectives_en.tsv`, `cap1_nouns_en.tsv`, `cap1_particles_en.tsv`, `cap1_verbs_en.tsv`, `nouns_en.tsv`, `verbs_en.tsv` |

The list shows the files that were in the folder when the notebooks were made, without the files that git ignores.

## Files for all languages

`notebook.py`, `Athenaze_1_vocabula.pdf`, `CONSPECTVS GRAMMATICVS I_graecus.pdf`, `κεφ(Ι)_ἀσκήματα.pdf`, `κεφ.I, (3)_ἀσκήματα_τέλος.pdf`, `τόνος+κλίσις β'.pdf`, `заметки_26.06.pdf`

## Rules

- In a language notebook, change only the text of its language.
- To bring the changed texts back into `notebook.py`: run `python -m eee_project.join_lesson notebook.py` (it shows what would change), then `python -m eee_project.join_lesson notebook.py --write`.
- To change any other line: (1) join as above; (2) change `notebook.py`; (3) delete the language notebooks and make them again.
