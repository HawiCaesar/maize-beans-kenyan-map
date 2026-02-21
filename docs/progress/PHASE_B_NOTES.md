# Phase B Notes: PDF Table Discovery and Extraction

## Date
2026-02-21

## Source PDF
`/Users/brianhawi/Desktop/Kenya-Leading-Economic-Indicators-December-2025.pdf`

## What was done
- Probed the PDF with `tabula-py` and confirmed machine-readable table extraction works.
- Identified **page 20** as a county + market + monthly price table with Dec values.
- Built a reusable extraction script: `scripts/extract_tabula.py`.

## Current extraction mapping
- `maize_page`: `20` (confirmed county retail price table structure)
- `beans_page`: pending confirmation (set to `0` by default, meaning beans is currently empty)

## Why beans is pending
- In this environment, nearby pages expected to include related content did not yield a machine-readable table via `tabula-py` default extraction.
- The script supports setting `--beans-page` once the exact page is confirmed.

## Extraction command (current)
```bash
python scripts/extract_tabula.py \
  --pdf '/Users/brianhawi/Desktop/Kenya-Leading-Economic-Indicators-December-2025.pdf' \
  --period 2025-12 \
  --month dec \
  --maize-page 20 \
  --beans-page 0 \
  --out data/processed/maize-beans-dec-2025.json
```

## Output files
- `data/raw/maize_market_rows.json`
- `data/raw/beans_market_rows.json`
- `data/processed/maize-beans-dec-2025.json`
