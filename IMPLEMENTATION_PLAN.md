# Implementation Plan: Maize & Beans County Choropleth

## Objective
Execute the project in a clear build order, starting with PDF extraction and ending with a working React + Vite choropleth app.

## Phase A: Setup and Preconditions
1. Confirm tooling availability
- Python + `tabula-py`
- Java runtime (`java -version`)
- Node.js + npm

2. Prepare project workspace
- Use folder: `maize-beans-mapped-project`
- Keep source PDF path documented

**Output:** environment ready for extraction and app scaffolding.

## Phase B: Data Extraction (tabula-py)
1. Inspect PDF pages and identify maize/beans county retail-price tables.
2. Create extraction script (Python) using `tabula-py`.
3. Extract relevant table data to intermediate CSV/JSON.
4. Normalize county names to canonical values.
5. Build combined JSON file:
- `src/data/maize-beans-dec-2025.json`
- Include maize + beans retail price entries.

**Output:** combined dataset derived from PDF.

## Phase C: Data Validation
1. Create county reference list from map source.
2. Add validation script to check:
- Missing counties
- Extra/unmapped counties
- Invalid/non-numeric retail prices
3. Generate validation report in terminal.

**Output:** verified, map-joinable dataset.

## Phase D: App Scaffolding (React + Vite + TypeScript)
1. Initialize Vite React TypeScript app inside project folder.
2. Create baseline structure:
- `src/components`
- `src/data`
- `src/lib`
- `src/types`
3. Add npm scripts including data validation script.

**Output:** runnable frontend scaffold with typed structure.

## Phase E: Map Integration
1. Integrate county geometry/assets from `kenyan-map-counties`.
2. Render base county map.
3. Join county name -> metric values from combined JSON.

**Output:** counties render with bound data context.

## Phase F: Choropleth Features
1. Implement quantile color scale (5 classes).
2. Add commodity selector (`maize`, `beans`).
3. Add metric selector (v1: `retail_price`).
4. Add tooltip (county + value or `No data`).
5. Add legend matching quantile buckets.

**Output:** interactive choropleth MVP.

## Phase G: UX, QA, and Documentation
1. Handle missing-data styling (gray fill).
2. Add basic responsive behavior.
3. Test key flows:
- Commodity switch
- Tooltip values
- Missing county behavior
4. Write README:
- Setup
- Data extraction command
- Validation command
- Run/build commands
- JSON schema summary

**Output:** documented and test-checked MVP.

## Task Order and Dependencies
1. Phase A -> B (must have working extraction stack)
2. Phase B -> C (validate before UI binding)
3. Phase C -> D/E/F (stable data contract)
4. Phase F -> G (polish after core behavior works)

## Definition of Done
- Combined JSON contains maize + beans county retail prices for Dec 2025.
- County-name join works across map and dataset.
- Quantile choropleth (5 classes) renders correctly.
- Missing counties are gray with tooltip `No data`.
- README includes reproducible extraction and run steps.
