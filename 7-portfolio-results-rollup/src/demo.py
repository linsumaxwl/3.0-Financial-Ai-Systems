"""Build the portfolio roll-up."""
from __future__ import annotations
import json, pathlib, sys
from datetime import datetime, timezone
from .collect import discover
from .rollup import headline_with_error, portfolio_summary, withheld
from .report import render as render_readme

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run() -> dict:
    projects = discover()
    summary = portfolio_summary(projects)
    rows = []
    for p in projects:
        figures, err = headline_with_error(p.project, p.payload)
        rows.append({**p.as_dict(),
                     "headline": [{"metric": k, "value": v, "note": n}
                                  for k, v, n in figures],
                     "headline_error": err,
                     "withheld": [{"topic": t, "because": r}
                                  for t, r in withheld(p.payload)]})
    results = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "is_synthetic": True,
        "data_source": "each project's own results/latest.json",
        "summary": summary,
        "projects": rows,
        "claims_status": [
            {"claim": "Ten real 10-K filings from five companies compared, two "
                      "consecutive years each",
             "project": "filing-intelligence",
             "status": "measured",
             "detail": "Filings come from SEC EDGAR with a manifest (URLs, sha256, "
                       "retrieval times). Accuracy and time saved are not measured: "
                       "real filing pairs carry no human-annotated change list."},
            {"claim": "Ten industry portfolios over 756 trading days, 90 candidate "
                      "pairs",
             "project": "contagion-observatory",
             "status": "measured",
             "detail": "Daily returns from the Kenneth R. French Data Library, with a "
                       "manifest. This run contains no crypto-asset data."},
            {"claim": "121 real contracts with labelled vulnerabilities",
             "project": "chaintrust-bench",
             "status": "measured",
             "detail": "SmartBugs-curated contracts, scored per vulnerability class, "
                       "with 20 audited OpenZeppelin files as negative controls. No "
                       "adopters are claimed."},
            {"claim": "Items to review fell from 105 to 59, but missed findings rose "
                      "from 84 to 90",
             "project": "llm-audit-agent",
             "status": "measured",
             "detail": "On the 121 contracts, with a rule-based stub in place of a "
                       "language model, macro-F1 was 0.256 against 0.281 for the "
                       "baseline, so the agent did not beat it overall. No reduction "
                       "in human workload is measured."},
            {"claim": "17.7% fewer false hypotension alerts on average at matched 80% "
                      "sensitivity, over 20 patient-level splits",
             "project": "icu-early-warning",
             "status": "measured",
             "detail": "PhysioNet MIMIC-IV demo: 97 patients, 134 ICU stays. The range is "
                       "-0.6% to 29.5%, with fewer alerts in 19 of 20 splits; mean AUROC "
                       "0.761. A small demonstration cohort, not a clinical study. This "
                       "replaces an earlier single-split figure, withdrawn on 27 Dec 2026."},
            {"claim": "icuflow 0.1.0 is published on PyPI",
             "project": "pyhealth-rhealth-extension",
             "status": "published",
             "detail": "Released 18 Nov 2026. No download count or external user is "
                       "claimed."},
        ],
    }
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "latest.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf8")
    # results/README.md is the file ground rule 1 points a reader at, so it
    # is written from this run rather than maintained by hand.
    (ROOT / "results" / "README.md").write_text(
        render_readme(results), encoding="utf8")
    return results


def main() -> int:
    r = run()
    s = r["summary"]
    print(f"portfolio: {s['n_projects']} projects across {len(s['repos'])} repositories")
    print(f"  with a recorded run : {s['n_with_results']}")
    print(f"  never run           : {s['n_never_run']}")
    print(f"  on synthetic data   : {s['n_synthetic_data']}")
    print(f"  on real data        : {s['n_real_data']}")
    print(f"  with a website      : {s['n_with_site']}")
    print(f"  total tests         : {s['total_tests']}")
    print()
    cur = None
    for p in r["projects"]:
        if p["repo"] != cur:
            cur = p["repo"]
            print(f"[{cur}]")
        mark = "ok " if p["has_results"] else "-- "
        print(f"  {mark}{p['project']:<34}{p['n_tests']:>3} tests")
        for h in p["headline"]:
            print(f"        {h['metric']:<34}{h['value']}")
        if p.get("headline_error"):
            print(f"        !! extractor failed: {p['headline_error']}",
                  file=sys.stderr)
        for w in p.get("withheld") or []:
            print(f"        (withheld) {w['topic']}")
    print("\nselected results and their limits:")
    for c in r["claims_status"]:
        print(f"  [{c['status']}] {c['claim'][:72]}")
    try:
        from .site import build_site
        build_site(r); print("\nwebsite/ rebuilt from this run")
    except Exception as exc:
        print(f"\n(site not rebuilt: {exc})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
