import type { CommodityEntry } from '../types/map'

const PALETTE = ['#f3f4f6', '#fef3c7', '#fdba74', '#fb923c', '#ea580c']
const NO_DATA_COLOR = '#d1d5db'

export type QuantileScale = {
  thresholds: number[]
  colorFor: (value: number | null) => string
}

export function buildCountyValueMap(entries: CommodityEntry[]): Map<string, number> {
  const map = new Map<string, number>()
  for (const entry of entries) {
    map.set(entry.county.trim().toLowerCase(), entry.metrics.retail_price)
  }
  return map
}

function quantile(values: number[], q: number): number {
  if (!values.length) return 0
  const sorted = [...values].sort((a, b) => a - b)
  const pos = (sorted.length - 1) * q
  const base = Math.floor(pos)
  const rest = pos - base
  if (sorted[base + 1] !== undefined) {
    return sorted[base] + rest * (sorted[base + 1] - sorted[base])
  }
  return sorted[base]
}

export function createQuantileScale(values: number[]): QuantileScale {
  const valid = values.filter((v) => Number.isFinite(v))
  if (!valid.length) {
    return {
      thresholds: [],
      colorFor: () => NO_DATA_COLOR,
    }
  }

  const thresholds = [0.2, 0.4, 0.6, 0.8].map((q) => quantile(valid, q))

  return {
    thresholds,
    colorFor: (value) => {
      if (value === null || Number.isNaN(value)) return NO_DATA_COLOR
      if (value <= thresholds[0]) return PALETTE[0]
      if (value <= thresholds[1]) return PALETTE[1]
      if (value <= thresholds[2]) return PALETTE[2]
      if (value <= thresholds[3]) return PALETTE[3]
      return PALETTE[4]
    },
  }
}

export function getNoDataColor(): string {
  return NO_DATA_COLOR
}

export function getPalette(): string[] {
  return PALETTE
}

export function getRangeLabels(scale: QuantileScale, values: number[]): string[] {
  if (!values.length || !scale.thresholds.length) return ['No data']
  const sorted = [...values].sort((a, b) => a - b)
  const min = sorted[0]
  const max = sorted[sorted.length - 1]
  const [t1, t2, t3, t4] = scale.thresholds
  return [
    `${min.toFixed(2)} - ${t1.toFixed(2)}`,
    `${t1.toFixed(2)} - ${t2.toFixed(2)}`,
    `${t2.toFixed(2)} - ${t3.toFixed(2)}`,
    `${t3.toFixed(2)} - ${t4.toFixed(2)}`,
    `${t4.toFixed(2)} - ${max.toFixed(2)}`,
  ]
}
