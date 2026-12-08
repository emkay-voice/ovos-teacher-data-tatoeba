# Credits

The sentences in `ovos_teacher_data_tatoeba/data/` come from
**[Tatoeba](https://tatoeba.org)**, a collection of sentences and translations
written by its contributors and licensed
[CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/) (LICENSE).
Every sentence keeps its Tatoeba id, so its author and history can be found at
`https://tatoeba.org/sentences/show/<id>`.

They were downloaded from Tatoeba's exports (https://downloads.tatoeba.org/exports/):
the sentences of each language and the links between translations.

## What was changed

`tools/build.py` keeps only a small part of it and puts it in another form:

- only Catalan, Danish, Dutch, English, Basque, French, Galician, German,
  Italian, Norwegian Bokmål, Portuguese, Spanish and Swedish;
- only short sentences (3–8 words) that hold one of the words of the language
  teacher's basic course, a few for each word – and none about death,
  violence, drink, drugs or the like, as they are for children;
- grouped in sets: an English sentence and its translations, so every sentence
  of a set says the same thing;
- with an index from each word to the sets that use it.

The sentences themselves are not changed. The data is shared under the same
licence, CC BY 2.0 FR.
