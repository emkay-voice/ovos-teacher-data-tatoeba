# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-tatoeba/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> Example sentences from Tatoeba – data for Emkay's teachers

> **Concept** – an idea being tried out: built, but not yet used day to day.

A word in use: *Der Hund ist schwarz.* – *Hunden er sort.* Short sentences
with their translations, in every [Emkay](https://github.com/emkay-voice/emkay)
language, **offline**. Nothing that is said is sent anywhere.

It is **data, not code**: the sentences come from Tatoeba and are licensed
CC BY 2.0 FR, so they live here, apart from the Apache-2.0 code of the teachers
([the rule](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/DATA.md)).
The [language teacher](https://github.com/emkay-voice/ovos-skill-language-teacher)
uses it in its basic course: an example with every new word, then "fill the
gap" and "put the words in order".

[![Build](https://github.com/emkay-voice/ovos-teacher-data-tatoeba/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-teacher-data-tatoeba/actions/workflows/publish.yml)

## Install

```
pip install ovos-teacher-data-tatoeba
```

Teachers find it through teacher-core: `ovos_teacher_core.data.get("tatoeba")`.

## What is in it

A *set* is an English sentence and its translations, so every sentence of a
set says the same thing. For each word of the course and each language, the
best few sets are kept: short (3–8 words), translated into as many of the
languages as possible, and where the sentence really holds the word. Catalan,
Danish, Dutch, English, Basque, French, Galician, German, Italian, Norwegian,
Portuguese, Spanish and Swedish.

```
data/sets.tsv.gz    set id, language, Tatoeba sentence id, sentence
data/words.tsv.gz   language, word (lower case), set ids (comma separated)
```

## Building it again

Download Tatoeba's per-language sentences (`<iso3>_sentences.tsv.bz2`) and
`links.tar.bz2` from https://downloads.tatoeba.org/exports/ into one folder,
and put the words in another, one `<lang>.csv` (`concept,word,gender`) per
language – the language teacher's `locale/<lang>/course_basics.csv`. Then:

```
python tools/build.py <tatoeba folder> <words folder> ovos_teacher_data_tatoeba/data
```

## Questions and ideas

Ask, share an idea or show what you made in [Teachers](https://github.com/orgs/emkay-voice/discussions/categories/teachers) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-teacher-data-tatoeba/issues).

## License

The data: **CC BY 2.0 FR** – see [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
`tools/build.py`: Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
