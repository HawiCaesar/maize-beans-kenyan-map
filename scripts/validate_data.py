#!/usr/bin/env python
"""Validate county commodity JSON for map binding readiness."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Set, Tuple


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate maize/beans county JSON data.")
    parser.add_argument(
        "--data",
        type=Path,
        default=Path("data/processed/maize-beans-dec-2025.json"),
        help="Path to processed commodity JSON.",
    )
    parser.add_argument(
        "--counties",
        type=Path,
        default=Path("data/reference/counties-reference.json"),
        help="Path to canonical county list JSON.",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=Path("reports/validation-report.json"),
        help="Path to write validation report JSON.",
    )
    return parser.parse_args()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def commodity_errors(entries: List[Dict], valid_counties: Set[str], name: str) -> Tuple[List[str], List[str], List[str]]:
    missing_county_name_rows: List[str] = []
    invalid_value_rows: List[str] = []
    extra_counties: Set[str] = set()

    for idx, row in enumerate(entries):
        county = row.get("county")
        metrics = row.get("metrics") if isinstance(row, dict) else None
        value = metrics.get("retail_price") if isinstance(metrics, dict) else None

        if not county or not isinstance(county, str):
            missing_county_name_rows.append(f"{name}[{idx}] missing county")
            continue

        if county not in valid_counties:
            extra_counties.add(county)

        if not isinstance(value, (int, float)):
            invalid_value_rows.append(f"{name}[{idx}] {county}: retail_price is non-numeric")

    return sorted(extra_counties), missing_county_name_rows, invalid_value_rows


def main() -> int:
    args = parse_args()
    dataset = load_json(args.data)
    counties = load_json(args.counties)

    valid_counties = set(counties)
    commodities = dataset.get("commodities", {})

    report = {
        "summary": {
            "valid": True,
            "checked_commodities": [],
            "canonical_county_count": len(valid_counties),
        },
        "commodities": {},
        "global_issues": [],
    }

    for commodity_name in ["maize", "beans"]:
        entries = commodities.get(commodity_name, [])
        if not isinstance(entries, list):
            report["global_issues"].append(f"Commodity '{commodity_name}' is not an array.")
            report["summary"]["valid"] = False
            continue

        data_counties = {e.get("county") for e in entries if isinstance(e, dict) and isinstance(e.get("county"), str)}
        missing_counties = sorted(c for c in valid_counties if c not in data_counties)
        extra_counties, missing_county_rows, invalid_value_rows = commodity_errors(entries, valid_counties, commodity_name)

        issues = []
        if missing_counties:
            issues.append(f"Missing counties: {len(missing_counties)}")
        if extra_counties:
            issues.append(f"Unmapped counties: {len(extra_counties)}")
        if missing_county_rows:
            issues.append(f"Rows missing county value: {len(missing_county_rows)}")
        if invalid_value_rows:
            issues.append(f"Rows with non-numeric retail_price: {len(invalid_value_rows)}")

        commodity_report = {
            "entry_count": len(entries),
            "coverage_count": len(data_counties),
            "missing_counties": missing_counties,
            "extra_counties": extra_counties,
            "row_issues": {
                "missing_county": missing_county_rows,
                "invalid_retail_price": invalid_value_rows,
            },
            "issues": issues,
        }
        report["commodities"][commodity_name] = commodity_report
        report["summary"]["checked_commodities"].append(commodity_name)

        if issues:
            report["summary"]["valid"] = False

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Wrote validation report: {args.report}")
    print(f"Overall valid: {report['summary']['valid']}")
    for cname, cdata in report["commodities"].items():
        print(f"- {cname}: entries={cdata['entry_count']}, coverage={cdata['coverage_count']}, issues={len(cdata['issues'])}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
