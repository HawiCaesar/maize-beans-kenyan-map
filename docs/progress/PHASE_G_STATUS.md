# Phase G Status: UX, QA, and Documentation

## Date
2026-02-21

## UX/Robustness Added
- Added empty-data warning state for commodities with no entries (beans currently).
- Added coverage info state (`entries/47 counties`) for available data.
- Added side panel with source and data quality notes.
- Kept missing county behavior as gray fill + `No data` tooltip.
- Confirmed responsive layout for desktop/mobile with map + side panel stacking on small screens.

## Documentation Added
- Added `README.md` with:
  - setup/install
  - run/build commands
  - extraction command (`tabula-py`)
  - validation command and report path
  - JSON schema summary
  - known gaps and current coverage

## QA Checks Run
- `npm run build` -> success
- `npm run validate:data` -> success (coverage issues remain expected)

## Files Updated
- `src/App.tsx`
- `src/App.css`
- `README.md`
