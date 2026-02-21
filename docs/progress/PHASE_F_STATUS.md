# Phase F Status: Choropleth Features

## Date
2026-02-21

## Implemented
- Added explicit commodity selector (`maize`, `beans`) in UI controls.
- Added metric selector (v1 locked to `retail_price`).
- Added quantile legend panel for 5 classes.
- Added quantile range labels derived from active dataset values.
- Preserved tooltip behavior for counties (`Retail price: KES ...` or `No data`).
- Kept missing county fill as gray.

## Files updated
- `src/App.tsx`
- `src/App.css`
- `src/lib/choropleth.ts`
- `src/components/Legend.tsx`

## Verification
- `npm run build` passes successfully.
