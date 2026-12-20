# Private Credit Data Provenance

> Term extraction from private-credit documents where every value carries the character span it came from, so a wrong number can be found rather than merely suspected.

**Repository:** `3.0-Financial-Ai-Systems` &middot; **Pillar:** Financial Stability

## Status

Working code, **30 passing tests**, and one measured run on real filings.

The reportable run reads the schedule of investments in five **10-K filings of
business development companies from SEC EDGAR** (ARCC, FSK, MAIN, OBDC, PSEC) and
looks for six terms in each.

**The finding.** The extractor returned **18 values** and abstained on 12 fields.
**17 of the 18** cited spans contain the value they are cited for (94.4%).

**Limits.** This is a small sample. The span check shows that a value can be found
at the place cited; it does not show that the value is the right one. For PSEC,
for example, a commitment of `2025.0` looks like a year. Nobody has annotated
these filings, so extraction accuracy is withheld (`accuracy_reported: false`).

Five authored term sheets remain as a test fixture. The same person wrote those
documents and the extractors, so accuracy on them is circular and is not a result.

Last reportable run: `2026-09-07T00:06:16+00:00`

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/ -q     # 30 tests
DATAKIT_UA="Your Name you@example.com" python -m data.fetch   # SEC EDGAR asks for a contact
python -m src.demo --real      # the measured run -> results/latest-real.json
python -m src.demo             # demo on synthetic or authored data -> results/latest.json
```

## Layout

```
data/
  |-- README.md
  |-- __init__.py
  |-- datakit.py
  |-- edgar_api.py
  |-- extractions-real/
  |-- extractions/
  |-- fetch.py
  |-- load.py
  |-- manifests/
  |-- sample/
docs/
  |-- DATA.md
  |-- METHOD.md
README.md
requirements.txt
results/
  |-- README.md
  |-- latest-real.json
  |-- latest.json
src/
  |-- __init__.py
  |-- demo.py
  |-- documents.py
  |-- extract.py
  |-- provenance.py
  |-- site.py
  |-- sitekit.py
tests/
  |-- test_data_layer.py
  |-- test_extraction.py
website/
  |-- README.md
  |-- index.html
  |-- results.json
  |-- vercel.json
```

- `src/` &mdash; the implementation.
- `tests/` &mdash; pytest suite. These guard behaviour, not just imports.
- `results/latest-real.json` &mdash; the measured run on real data. Every figure quoted
  on this page traces back to this file.
- `results/latest.json` &mdash; the demo run on synthetic or authored data, for tests.
- `website/` &mdash; a self-contained static site, deployable to Vercel by copying the
  folder into its own repository. See `website/README.md`.

## The website

`website/` has no build step. To deploy it independently:

```bash
cp -r website/ ../my-3-private-credit-data-provenance-site && cd ../my-3-private-credit-data-provenance-site
git init && git add -A && git commit -m "site"
vercel deploy --prod
```

The page is regenerated from `results.json` by every `src.demo` run (the committed page
uses the `--real` run), so the
figures on the site and the figures the code produces cannot drift apart. Do not edit
numbers on the page by hand.

## Honesty note

Every figure quoted on this page comes from `results/latest-real.json`, a dated run
on real public data, and is explained in [`results/README.md`](results/README.md).
`results/latest.json` holds the demo run on synthetic or authored data; it is for
tests and is not a measured result. What the project does not establish is listed
under **Limits** above.
