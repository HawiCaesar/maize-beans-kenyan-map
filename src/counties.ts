import type { CountyFeature } from './types/map'

const raw = import.meta.glob('./assets/*.json', { eager: true })

function asCountyFeature(value: unknown): CountyFeature | null {
  if (!value || typeof value !== 'object') return null
  const moduleValue = value as { default?: unknown }
  const feature = (moduleValue.default ?? value) as Partial<CountyFeature>
  if (!feature.properties || typeof feature.properties.name !== 'string') return null
  return feature as CountyFeature
}

export const counties: CountyFeature[] = Object.values(raw)
  .map(asCountyFeature)
  .filter((county): county is CountyFeature => county !== null)
  .sort((a, b) => a.properties.name.localeCompare(b.properties.name))
