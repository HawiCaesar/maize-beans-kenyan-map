# Maize & Beans County Choropleth (Kenya)

Interactive county-level choropleth map for maize and beans retail prices, built with TypeScript, React, and Vite.

## Tech Stack
- React + TypeScript + Vite
- Leaflet + React Leaflet
- `tabula-py` (Python) for PDF table extraction

## Project Structure
- `src/`: frontend app
- `src/assets/`: county geometry JSON files
- `src/data/maize-beans-dec-2025.json`: frontend data
- `data/processed/`: extracted processed data
- `data/raw/`: raw extracted rows
- `data/reference/counties-reference.json`: canonical county list
- `scripts/extract_tabula.py`: PDF extraction script
- `scripts/validate_data.py`: data validation script

## Prerequisites
- Node.js + npm
- Python (`python`) with `tabula-py`
- Java runtime (`java -version`)

## Install
```bash
npm install
```

## Run
```bash
npm run validate:data
npm run dev
```

## Build
```bash
npm run build
npm run preview
```

## Data Extraction (Dec 2025)
Current configured extraction command:

```bash
npm run extract:data
```

Equivalent explicit command:

```bash
python scripts/extract_tabula.py \
  --pdf '/Users/brianhawi/Desktop/Kenya-Leading-Economic-Indicators-December-2025.pdf' \
  --period 2025-12 \
  --month dec \
  --maize-page 20 \
  --beans-page 0 \
  --out data/processed/maize-beans-dec-2025.json
```

Notes:
- `maize-page=20` is currently mapped.
- `beans-page` is pending and currently set to `0` (no beans rows extracted yet).

## Validation
```bash
npm run validate:data
```

Validation checks:
- Missing counties
- Unmapped county names
- Non-numeric retail price values

Report output:
- `reports/validation-report.json`

## JSON Schema Summary
Processed data (`data/processed/maize-beans-dec-2025.json`) shape:

```json
{
  "meta": {
    "source": "Kenya-Leading-Economic-Indicators-December-2025.pdf",
    "period": "2025-12",
    "units": { "retail_price": "KES" }
  },
  "commodities": {
    "maize": [
      {
        "county": "Nakuru",
        "metrics": { "retail_price": 58.67 },
        "market_count": 3
      }
    ],
    "beans": []
  }
}
```

## UX Behavior
- Quantile choropleth with 5 classes
- Missing values rendered in gray
- County tooltip:
  - `Retail price: KES ...` when available
  - `No data` when missing
- Beans currently shows an empty-data warning state

## Current Known Gaps
- Beans table page mapping is pending in the source PDF
- Maize dataset currently covers 42 of 47 counties

## What Comes Next
1. Complete beans extraction
- Identify the beans county retail table page in the PDF.
- Update `--beans-page` in `scripts/extract_tabula.py` (or `npm run extract:data` command).
- Re-run extraction and validation.

2. Improve county coverage and normalization
- Resolve remaining missing counties in maize extraction.
- Add/adjust county aliases where naming differs between PDF and map geometry.

3. Upgrade interactivity
- Add click-to-pin county details panel (county, price, market count).
- Add metric selector expansion once more indicators are extracted.

4. Finalize deployment readiness
- Add a production deployment target (e.g., Vercel/Netlify).
- Add basic CI checks (`npm run build`, `npm run validate:data`) on push.

## Documentation Notes
- Core plans remain at project root:
  - `PROJECT_PLAN.md`
  - `IMPLEMENTATION_PLAN.md`
- Phase-by-phase execution notes are organized in:
  - `docs/progress/`
