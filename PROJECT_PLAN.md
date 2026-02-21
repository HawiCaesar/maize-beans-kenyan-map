# Kenya Maize & Beans County Choropleth Project Plan

## 1. Goal
Build a web app that visualizes maize and beans indicators by Kenyan county using a choropleth map.

- Frontend: TypeScript + React + Vite
- Map base: [kenyan-map-counties](https://github.com/HawiCaesar/kenyan-map-counties)
- Data source: `Kenya-Leading-Economic-Indicators-December-2025.pdf`
- Initial storage format: local JSON files (no backend for now)

## Confirmed Decisions (2026-02-20)
- Start v1 metrics with **retail price**.
- Include **retail price** for both maize and beans in v1.
- Choropleth class count: **5**.
- Choropleth scaling mode: **quantile**.
- Missing data behavior: **gray county fill + tooltip "No data"**.
- County join key for now: **county name**.
- Data storage: **single combined JSON** for both commodities.

## 2. Scope (Phase 1)
### In scope
- County-level choropleth for **maize** and **beans**
- Toggle between commodity and selected metric
- County hover tooltip with metric values
- Legend and color scale
- Basic data quality checks and county-name normalization

### Out of scope (initial)
- Backend/database
- Automated PDF ingestion pipeline
- Historical trends across many months
- Authentication/roles

## 3. High-Level Architecture
- `React + Vite` app renders UI and map
- County geometry from `kenyan-map-counties`
- Normalized commodity data from local JSON
- Mapping layer joins JSON by canonical county key
- Choropleth color scale computed on client side

## 4. Data Plan
## 4.1 PDF-to-JSON extraction strategy
Extraction tool for this project: **tabula-py** (Python wrapper for Tabula/Java).

1. Identify table pages in the PDF for maize and beans indicators.
2. Extract county rows and metric columns using **tabula-py**.
3. Normalize county names to a canonical list compatible with map data.
4. Save to versioned JSON files (`dec-2025`).
5. Add a small validation script to catch missing/extra counties and bad numeric values.

Note: The maize/beans county data in this project is expected to be extracted from the PDF using **tabula-py**.

## 4.2 Proposed JSON structure
```json
{
  "meta": {
    "source": "Kenya-Leading-Economic-Indicators-December-2025.pdf",
    "period": "2025-12",
    "units": {
      "price": "KES",
      "production": "tonnes"
    }
  },
  "commodities": {
    "maize": [
      {
        "county": "Nakuru",
        "county_code": 32,
        "metrics": {
          "price": 1234,
          "production": 5678
        }
      }
    ],
    "beans": []
  }
}
```

## 4.3 Supporting data files
- `county-aliases.json`: known name variants from PDF -> canonical county names
- `counties-reference.json`: canonical county names/codes used by the map

## 5. UI/UX Plan
- Header: title + reporting period
- Controls:
  - Commodity selector (`maize` / `beans`)
  - Metric selector (based on available fields)
- Main panel:
  - Choropleth county map
  - Hover tooltip (county + selected metric)
  - Color legend (min/max and bins/gradient)
- Side panel (or footer):
  - Source metadata
  - Data quality notes (missing counties, unavailable metrics)

## 6. Implementation Plan by Milestones
## Milestone 1: Project bootstrap
- Initialize Vite React TypeScript app
- Add map dependency from `kenyan-map-counties` repo (or compatible integration)
- Create folder structure:
  - `src/components`
  - `src/data`
  - `src/lib`
  - `src/types`

**Deliverable:** app renders base county map.

## Milestone 2: Data modeling and ingest (manual for now)
- Define TypeScript interfaces for dataset
- Create initial `maize-beans-dec-2025.json`
- Add county normalization table
- Add validation utility script (`npm run validate:data`)

**Deliverable:** validated JSON consumable by app.

## Milestone 3: Choropleth binding
- Join county geometry to selected metric
- Implement color scale and legend
- Add hover tooltip
- Add commodity + metric controls

**Deliverable:** interactive county choropleth for maize/beans.

## Milestone 4: Robustness and polish
- Handle missing values gracefully (neutral fill + tooltip note)
- Empty state and error state handling
- Basic responsiveness (desktop + mobile)
- README with run instructions and data format docs

**Deliverable:** usable MVP with clear docs.

## 7. Technical Decisions
- Color scale: quantile
- State management: React local state (no global store needed initially)
- Data loading: static JSON import in `src/data`
- Type safety: strict TypeScript interfaces and guarded parsing

## 8. Risks and Mitigations
- County naming mismatches between PDF and map geometry
  - Mitigation: explicit alias map + validation script
- Incomplete or ambiguous PDF tables
  - Mitigation: preserve raw extraction notes and flag uncertain rows
- Metric unit inconsistency
  - Mitigation: include units in metadata and show in UI labels

## 9. Review Checklist (before coding)
- Confirm exact field label for retail price in the PDF tables

## 10. Build-Ready Definition
Start implementation only after:
1. This plan is approved.
2. Metrics list is finalized.
3. County-key mapping approach is confirmed from map repo.
4. JSON schema is accepted.
