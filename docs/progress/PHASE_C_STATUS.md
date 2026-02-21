# Phase C Status: Data Validation

## Date
2026-02-21

## Validation Inputs
- Dataset: `data/processed/maize-beans-dec-2025.json`
- County reference: `data/reference/counties-reference.json`

## Validation Script
- Script: `scripts/validate_data.py`
- Command:
```bash
python scripts/validate_data.py \
  --data data/processed/maize-beans-dec-2025.json \
  --counties data/reference/counties-reference.json \
  --report reports/validation-report.json
```

## Result
- Overall valid: `false` (coverage-driven)
- Maize:
  - entries: `42`
  - missing counties: `5`
  - invalid retail price rows: `0`
  - unmapped counties: `0`
- Beans:
  - entries: `0`
  - missing counties: `47`
  - invalid retail price rows: `0`
  - unmapped counties: `0`

## Interpretation
- Data format and numeric fields are valid for extracted maize rows.
- Coverage is incomplete by design at this stage:
  - maize table extraction does not currently cover all counties,
  - beans source page is not yet mapped.

## Artifacts Created
- `data/reference/counties-reference.json`
- `scripts/validate_data.py`
- `reports/validation-report.json`
