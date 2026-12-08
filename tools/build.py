# SPDX-License-Identifier: Apache-2.0 (the script; the data it writes is CC BY 2.0 FR)
"""Build example sentences from Tatoeba for a list of words.

    python tools/build.py <tatoeba folder> <words folder> ovos_teacher_data_tatoeba/data

<tatoeba folder> has Tatoeba's per-language exports (<iso3>_sentences.tsv.bz2)
and links.tar.bz2 – https://downloads.tatoeba.org/exports/. <words folder> has
one ``<lang>.csv`` per language: ``concept,word,gender`` – for Emkay's language
teacher, its course words (locale/<lang>/course_basics.csv).

A *set* is an English sentence and its translations into our languages, so
every sentence of a set says the same thing. For every concept and language
the best few sets are kept: short (3–8 words), translated into as many of our
languages as possible, and where the sentence holds the word in that language
and the English one holds the English word. Written, gzipped, tab separated:

    sets.tsv.gz    set id, language, Tatoeba sentence id, sentence
    words.tsv.gz   language, word (lower case), set ids (comma separated)
"""
import bz2
import csv
import gzip
import os
import re
import sys
import tarfile
from collections import defaultdict

LANGS = {"cat": "ca", "dan": "da", "deu": "de", "eng": "en", "spa": "es", "eus": "eu", "fra": "fr",
         "glg": "gl", "ita": "it", "nob": "nb", "nld": "nl", "por": "pt", "swe": "sv"}
FILES = {"ca": "ca-ES", "da": "da-DK", "de": "de-DE", "en": "en-US", "es": "es-ES", "eu": "eu-ES", "fr": "fr-FR",
         "gl": "gl-ES", "it": "it-IT", "nb": "nb-NO", "nl": "nl-NL", "pt": "pt-PT", "sv": "sv-SE"}
MIN_WORDS, MAX_WORDS = 3, 8
PER_WORD = 3
# The sentences are for children: none about death, violence, weapons, drink,
# drugs, sex or swearing (checked on the English sentence of a set).
NOT_FOR_KIDS = re.compile(
    r"\b(dead|death|die[sd]?|dying|kill\w*|murder\w*|blood\w*|gun\w*|shoot\w*|shot|knife|knives|"
    r"weapon\w*|war|wars|bomb\w*|hate[sd]?|beer|wine|drunk|alcohol|whisk(e)?y|vodka|cigarette\w*|"
    r"smok\w*|drugs?|sex\w*|naked|kiss\w*|suicide|hell|damn\w*|stupid|idiot|ugly|fat|prison|police|"
    r"steal\w*|stole\w*|thief|crime|hurt|pain|sick|hospital|funeral|grave|hit|beat\w*)\b", re.I)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def word_re(word):
    """The word, or it with a short ending ("dog" in "dogs", "Hund" in "Hunde");
    short words only as themselves."""
    w = re.escape(word.lower())
    return re.compile(rf"(?<!\w){w}(?!\w)" if len(word) <= 3 else rf"(?<!\w){w}\w{{0,3}}(?!\w)")


def main(tatoeba, words_dir, out):
    os.makedirs(out, exist_ok=True)
    sentences = {}                                 # id -> (lang, text)
    for iso3, lang in LANGS.items():
        with bz2.open(os.path.join(tatoeba, f"{iso3}_sentences.tsv.bz2"), "rt", encoding="utf-8") as f:
            for line in f:
                sid, _l, text = (line.rstrip("\n").split("\t") + ["", ""])[:3]
                if MIN_WORDS <= len(text.split()) <= MAX_WORDS:
                    sentences[int(sid)] = (lang, text)
        log(lang, len(sentences))
    trans = defaultdict(dict)                      # English id -> {lang: id}
    with tarfile.open(os.path.join(tatoeba, "links.tar.bz2"), "r:bz2") as tar:
        member = next(m for m in tar if m.name.endswith("links.csv"))
        f = tar.extractfile(member)
        for n, raw in enumerate(f):
            a, _, b = raw.decode().strip().partition("\t")
            if not b:
                continue
            a, b = int(a), int(b)
            sa, sb = sentences.get(a), sentences.get(b)
            if sa and sb and sa[0] == "en" and sb[0] != "en" and not NOT_FOR_KIDS.search(sa[1]):
                trans[a].setdefault(sb[0], b)
            if n % 5_000_000 == 0:
                log("links", n, len(trans))
    words = {}
    for lang, name in FILES.items():
        path = os.path.join(words_dir, f"{name}.csv")
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                words[lang] = {r[0]: r[1] for r in csv.reader(line for line in f if not line.startswith("#")) if len(r) > 1}
    english = words["en"]
    chosen, index = set(), defaultdict(set)
    for concept, en_word in english.items():
        en_re = word_re(en_word)
        sets = [s for s in trans if en_re.search(sentences[s][1].lower())]
        for lang, ws in words.items():
            word = ws.get(concept)
            if not word:
                continue
            w_re = word_re(word)
            if lang == "en":
                fits = sets
            else:
                fits = [s for s in sets if lang in trans[s] and w_re.search(sentences[trans[s][lang]][1].lower())]
            fits.sort(key=lambda s: (-len(trans[s]), len(sentences[s][1])))
            for s in fits[:PER_WORD]:
                chosen.add(s)
                index[(lang, word.lower())].add(s)
    with gzip.open(os.path.join(out, "sets.tsv.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
        for s in sorted(chosen):
            f.write(f"{s}\ten\t{s}\t{sentences[s][1]}\n")
            for lang, tid in sorted(trans[s].items()):
                f.write(f"{s}\t{lang}\t{tid}\t{sentences[tid][1]}\n")
    with gzip.open(os.path.join(out, "words.tsv.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
        for (lang, word), ids in sorted(index.items()):
            f.write(f"{lang}\t{word}\t{','.join(map(str, sorted(ids)))}\n")
    log(f"done: {len(chosen)} sets, {len(index)} words")


if __name__ == "__main__":
    main(*sys.argv[1:4])
