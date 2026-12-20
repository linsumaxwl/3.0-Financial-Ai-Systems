# Contagion Observatory

> Which crypto-equity links actually TRANSMIT stress, separated from the much larger set that merely move together — and what a shock to one asset does to the rest.

**Repository:** `3.0-Financial-Ai-Systems` &middot; **Pillar:** Financial Stability

## Status

Working code, **41 passing tests**, and one measured run on real market data.

Built from the daily value-weighted returns of the **Fama-French 10 industry
portfolios** (Kenneth R. French Data Library): 756 trading days, 27 Jul 2023 to
31 Jul 2026, 90 candidate pairs, 76 stress days.

**The finding.** Between unlinked industry pairs, joint tail moves look elevated in raw
returns (tail lift **3.167**, mean of 60 pairs) and fall to **1.807** once the
common factor is removed. Much of what looks like
contagion in raw returns is a shared shock.

**Limits.** The true transmission graph of a real market is unknown, so the real
run reports ranked candidate links and withholds precision, recall and shock
recovery (`recovery_reported: false`). This run contains no crypto assets.

A second, synthetic market (`src/market.py`) has a known set of transmitting
edges. It exists to score the method where the right answer is known; its figures
describe that constructed panel, not any real market.

Last reportable run: `2026-09-07T00:11:33+00:00`

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/ -q     # 41 tests
python -m data.fetch           # downloads the public source data
python -m src.demo --real      # the measured run -> results/latest-real.json
python -m src.demo             # demo on synthetic or authored data -> results/latest.json
```

## Layout

```
data/
  |-- README.md
  |-- __init__.py
  |-- datakit.py
  |-- fetch.py
  |-- load.py
  |-- manifests/
  |-- marketdata.py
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
  |-- contagion.py
  |-- demo.py
  |-- market.py
  |-- site.py
  |-- sitekit.py
tests/
  |-- test_contagion.py
  |-- test_data_layer.py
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
cp -r website/ ../my-1-contagion-observatory-site && cd ../my-1-contagion-observatory-site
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
