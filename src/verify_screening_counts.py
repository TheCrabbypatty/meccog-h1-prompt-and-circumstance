#!/usr/bin/env python3
"""Audit screening-log.csv and dated query deduplication logs for MecCog H1."""

import csv
import json
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    log_path = REPO_ROOT / "screening-log.csv"
    with log_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    decisions = Counter(r["decision"] for r in rows)
    includes = [r for r in rows if r["decision"] == "include"]
    includes.sort(key=lambda r: int(r["paper_id_if_included"][1:]) if r["paper_id_if_included"].startswith("P") else 999)

    print(f"screening-log.csv: {len(rows)} total rows")
    print(f"Decision counts: {dict(decisions)}")
    print("\nIncluded corpus:")
    for r in includes:
        print(f"  {r['paper_id_if_included']:>3} | PMID {r['pmid']:<8} | {r['year']} | {r['doi']} | {r['title'][:75]}")

    for name in [
        "2026-12-23_pubmed_Q1_to_Q3_dedup_log.json",
        "2026-12-23_stage2_dedup_log.json",
        "2026-12-23_stage3_cit_chase_dedup_log.json",
    ]:
        p = REPO_ROOT / "queries" / name
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            print(f"\n--- {name} ---")
            for k in ["date_run", "date", "raw_counts", "stage2_raw_counts", "raw_hit_counts", "unique_pmids_after_pmid_dedup", "stage2_new_unique_candidates", "total_new_unique_records", "new_direct_pH_includes"]:
                if k in d:
                    print(f"  {k}: {d[k]}")


if __name__ == "__main__":
    main()
