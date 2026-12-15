# Harmonizer Lexicon

Tight, machine-checkable semantic definitions for **Harmonizer Protocol** and **Human AI Cockpit**.

Multi-seat AI workflows break when operational words turn into fuzzy prose (`audit` drifts into polite approval, `flag` gets confused with a write lock, `delta` turns into a full-history recap). This repository pins the exact operational meaning, purpose, non-meaning (`not_this`), and enforcing tool for every core term in one dual-usable source (`lexicon.json` -> `LEXICON.md`).

## Inbound Seat Scale-Up (30-Second Boot)

Feed any fresh AI thread, CLI agent, or human collaborator the ultra-compact (~2 KB) cold-boot card before starting project work (or omit `--terse` for full anti-definitions):

```sh
python -B tools/lexicon.py brief --terse
python -B tools/lexicon.py brief
```

Look up any single term (`seat`, `delta`, `kappa`, `flag`, `freeze`, `audit`, `claim_closure`, `contradoxy`, etc.):

```sh
python -B tools/lexicon.py lookup kappa
python -B tools/lexicon.py lookup delta --json
```

Read the full generated reference in [LEXICON.md](LEXICON.md).

## Verify Offline (Python 3.11+, Zero External Dependencies)

```sh
python -B tools/lexicon.py check
python -B -m unittest discover -s tests -v
```

## Updating Terms

1. Edit `lexicon.json` (never hand-edit `LEXICON.md`).
2. Regenerate `LEXICON.md` with `python -B tools/lexicon.py render`.
3. Verify schema, alias uniqueness, public-hygiene rules, and Markdown parity with `python -B tools/lexicon.py check` and `python -B -m unittest discover -s tests -v`.

## Ecosystem

- [Harmonizer Protocol](https://github.com/kupitzc/harmonizer-protocol) — open specs, Draft 2020-12 JSON Schemas, `hzm check`, and public index.
- [Human AI Cockpit](https://github.com/kupitzc/harmonizer-cockpit) — standalone local coordination tools (`seat_flag.py`, `matrix_freeze.py`, `cross_invoke.py`, `where.py`, `guarded_run.py`).
- [Open Workflow Skills](https://github.com/kupitzc/open-workflow-skills) — portable review, abstraction-trial, and coordination skills.

Licensed under [Apache 2.0](LICENSE).
