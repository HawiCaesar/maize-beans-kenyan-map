#!/usr/bin/env python
"""Extract county-level commodity retail prices from the LEI PDF using tabula-py.

Current behavior:
- Reads one table page per commodity.
- Expects columns including County, Market, and month values (Jan..Dec).
- Rolls down blank county cells.
- Aggregates market-level rows to county-level mean for the selected month.
- Writes combined JSON for maize + beans.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
from typing import Dict, Iterable, List, Optional, Tuple

import tabula


MONTH_ALIASES = {
    "jan": "jan",
    "january": "jan",
    "feb": "feb",
    "february": "feb",
    "mar": "mar",
    "march": "mar",
    "apr": "apr",
    "april": "apr",
    "may": "may",
    "jun": "jun",
    "june": "jun",
    "jul": "jul",
    "july": "jul",
    "aug": "aug",
    "august": "aug",
    "sep": "sep",
    "sept": "sep",
    "september": "sep",
    "oct": "oct",
    "october": "oct",
    "nov": "nov",
    "november": "nov",
    "dec": "dec",
    "december": "dec",
}


def normalize_county_name(raw: str) -> str:
    value = (raw or "").strip()
    if not value:
        return value
    value = " ".join(value.split())

    aliases = {
        "taita/taveta": "Taita Taveta",
        "elgeyo marakwet": "Elgeyo-Marakwet",
        "tharaka nithi": "Tharaka-Nithi",
        "muranga": "Murang'a",
    }
    key = value.lower()
    return aliases.get(key, value)


def parse_float(value: object) -> Optional[float]:
    if value is None:
        return None
    text = str(value).strip().replace(",", "")
    if not text or text.lower() == "nan":
        return None
    try:
        return float(text)
    except ValueError:
        return None


@dataclass
class ExtractResult:
    rows: List[Dict[str, object]]
    warnings: List[str]


def _header_indices(header_row: List[object]) -> Tuple[Optional[int], Optional[int], Dict[str, int]]:
    county_idx: Optional[int] = None
    market_idx: Optional[int] = None
    month_to_idx: Dict[str, int] = {}

    for idx, value in enumerate(header_row):
        token = str(value).strip().lower()
        if token == "county":
            county_idx = idx
        elif token == "market":
            market_idx = idx
        elif token:
            normalized = MONTH_ALIASES.get(token)
            if normalized:
                month_to_idx[normalized] = idx

    return county_idx, market_idx, month_to_idx


def extract_commodity_table(pdf_path: Path, page: int, commodity: str, month: str) -> ExtractResult:
    tables = tabula.read_pdf(
        str(pdf_path),
        pages=page,
        multiple_tables=True,
        stream=True,
        lattice=False,
        guess=True,
        pandas_options={"header": None},
    )
    if not tables:
        return ExtractResult([], [f"No tables found for {commodity} on page {page}."])

    df = max(tables, key=lambda x: x.shape[0])
    warnings: List[str] = []

    header_row_index: Optional[int] = None
    for idx in range(min(5, len(df))):
        row_values = [str(x).strip().lower() for x in df.iloc[idx].tolist()]
        if "county" in row_values and "market" in row_values:
            header_row_index = idx
            break

    if header_row_index is None:
        return ExtractResult([], [f"Header row not detected for {commodity} on page {page}."])

    header = df.iloc[header_row_index].tolist()
    county_idx, market_idx, month_to_idx = _header_indices(header)

    if county_idx is None or market_idx is None:
        return ExtractResult([], [f"Missing County/Market columns for {commodity} on page {page}."])
    if month not in month_to_idx:
        return ExtractResult([], [f"Month '{month}' column not found for {commodity} on page {page}."])

    month_idx = month_to_idx[month]
    current_county = ""
    extracted_rows: List[Dict[str, object]] = []

    for ridx in range(header_row_index + 1, len(df)):
        row = df.iloc[ridx].tolist()

        county_raw = str(row[county_idx]).strip() if county_idx < len(row) and row[county_idx] == row[county_idx] else ""
        market_raw = str(row[market_idx]).strip() if market_idx < len(row) and row[market_idx] == row[market_idx] else ""

        if county_raw:
            current_county = county_raw
        county = normalize_county_name(current_county)
        market = market_raw

        if not county or not market:
            continue

        market_lower = market.lower()
        if market_lower in {"total", "average"}:
            continue

        price = parse_float(row[month_idx] if month_idx < len(row) else None)
        if price is None or math.isnan(price):
            continue

        extracted_rows.append(
            {
                "county": county,
                "market": market,
                "retail_price": round(price, 2),
            }
        )

    if not extracted_rows:
        warnings.append(f"No data rows parsed for {commodity} on page {page}.")

    return ExtractResult(extracted_rows, warnings)


def aggregate_county_prices(rows: Iterable[Dict[str, object]]) -> List[Dict[str, object]]:
    grouped: Dict[str, List[float]] = {}
    for row in rows:
        county = str(row["county"])
        value = float(row["retail_price"])
        grouped.setdefault(county, []).append(value)

    return [
        {
            "county": county,
            "metrics": {
                "retail_price": round(mean(values), 2),
            },
            "market_count": len(values),
        }
        for county, values in sorted(grouped.items())
    ]


def build_output(
    source_pdf: Path,
    period: str,
    maize_rows: List[Dict[str, object]],
    beans_rows: List[Dict[str, object]],
) -> Dict[str, object]:
    return {
        "meta": {
            "source": source_pdf.name,
            "period": period,
            "units": {"retail_price": "KES"},
            "notes": [
                "County retail_price values are means of extracted market prices for the selected month.",
            ],
        },
        "commodities": {
            "maize": aggregate_county_prices(maize_rows),
            "beans": aggregate_county_prices(beans_rows),
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract maize/beans county retail prices from PDF via tabula-py.")
    parser.add_argument("--pdf", required=True, type=Path, help="Path to source PDF.")
    parser.add_argument("--period", default="2025-12", help="Reporting period in YYYY-MM format.")
    parser.add_argument("--month", default="dec", choices=sorted(set(MONTH_ALIASES.values())), help="Month column to extract.")
    parser.add_argument("--maize-page", type=int, default=20, help="Page number for maize table.")
    parser.add_argument("--beans-page", type=int, default=0, help="Page number for beans table. Use 0 to skip.")
    parser.add_argument("--out", type=Path, default=Path("data/processed/maize-beans-dec-2025.json"), help="Output JSON path.")
    parser.add_argument(
        "--raw-out-dir",
        type=Path,
        default=Path("data/raw"),
        help="Directory for raw extracted rows (debug JSON).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.raw_out_dir.mkdir(parents=True, exist_ok=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)

    maize = extract_commodity_table(args.pdf, args.maize_page, "maize", args.month)

    beans_rows: List[Dict[str, object]] = []
    warnings = list(maize.warnings)
    if args.beans_page > 0:
        beans = extract_commodity_table(args.pdf, args.beans_page, "beans", args.month)
        beans_rows = beans.rows
        warnings.extend(beans.warnings)
    else:
        warnings.append("Beans page not provided yet; beans dataset left empty.")

    (args.raw_out_dir / "maize_market_rows.json").write_text(json.dumps(maize.rows, indent=2), encoding="utf-8")
    (args.raw_out_dir / "beans_market_rows.json").write_text(json.dumps(beans_rows, indent=2), encoding="utf-8")

    payload = build_output(args.pdf, args.period, maize.rows, beans_rows)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"Wrote {args.out}")
    print(f"Maize market rows: {len(maize.rows)}")
    print(f"Beans market rows: {len(beans_rows)}")
    if warnings:
        print("Warnings:")
        for item in warnings:
            print(f"- {item}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
