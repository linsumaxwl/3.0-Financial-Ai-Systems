# Filing Intelligence

> What CHANGED in a company's SEC risk disclosures since its prior filing — matched risk by risk, so reordering is not reported as change.

**Repository:** `3.0-Financial-Ai-Systems` &middot; **Pillar:** Financial Stability

## Status

Working code, **33 passing tests**, and one measured run on real filings.

The reportable run compares consecutive **10-K filings retrieved from SEC EDGAR**
for five companies (AAPL, BA, KO, MSFT, PFE) and counts which risk-factor items
were added, removed, reworded or left unchanged. The per-company table is in
[`results/README.md`](results/README.md).

**Limits.** Real filing pairs carry no human-annotated list of changes, so
precision and recall are withheld (`accuracy_reported: false`). No time saving is
claimed, because no human baseline was measured. For AAPL the risk-factor section
was not located correctly, so that row should not be read as a comparison.

Three authored filing pairs with labelled changes remain as a test fixture, where
the right answer is known. Their scores are not results about real filings.

Last reportable run: `2026-09-07T00:04:56+00:00`

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/ -q     # 33 tests
DATAKIT_UA="Your Name you@example.com" python -m data.fetch   # SEC EDGAR asks for a contact
python -m src.demo --real      # the measured run -> results/latest-real.json
python -m src.demo             # demo on synthetic or authored data -> results/latest.json
```

## Layout

```
data/
  |-- .gitignore
  |-- README.md
  |-- __init__.py
  |-- datakit.py
  |-- edgar_api.py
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
  |-- corpus.py
  |-- demo.py
  |-- diff.py
  |-- edgar.py
  |-- score.py
  |-- sections.py
  |-- site.py
  |-- sitekit.py
tests/
  |-- test_data_layer.py
  |-- test_filing.py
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
cp -r website/ ../my-2-filing-intelligence-site && cd ../my-2-filing-intelligence-site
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
