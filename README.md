# Grounded checker

A small, dependency-free Python checker for support answers against a policy. It returns a verdict and, when available, a reference sentence for each answer sentence.

## Run

Requires Python 3.10 or newer. From this directory:

```sh
python grounded.py demo
python -m unittest -v
```

To check your own UTF-8 files:

```sh
python grounded.py check reference.txt answer.txt
```

Or import `check(reference, answer)` from `grounded.py`. The CLI prints JSON.

## How it works

1. Split text into sentences using punctuation and newlines.
2. Compare lowercase word sequences. An identical sequence is `supported`.
3. Mark a sentence `contradicted` when it differs only by an inserted or removed “not”, or by one number.
4. Otherwise, if at least two non-stopword tokens overlap with a reference sentence, label it `partial` and show the closest sentence. With less overlap, label it `unsupported`.

The three demo cases show an exact match, an invented gift, and a sentence that combines a policy detail with an invented shipping benefit. Tests also cover simple contradictions and empty input.

## Limits

A sentence is the unit of analysis, so a sentence containing multiple claims receives one verdict. `partial` means lexical overlap and is a review hint. It does not establish that any specific part is supported. Paraphrases can be missed, unrelated sentences can share words, and changed numbers may describe different circumstances rather than a true contradiction. Sentence splitting also handles abbreviations poorly. The checker does not detect omitted required facts or reason about exceptions.

## One thing I would change

I would split compound sentences into individual claims and attach evidence to each one. That would make mixed answers easier to review. I would evaluate the change on a labeled set of policy answers before trusting it.
