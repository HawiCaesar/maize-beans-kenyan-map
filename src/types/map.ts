export type CountyFeature = {
  type: 'Feature'
  properties: {
    name: string
  }
  geometry: unknown
}

export type CommodityKey = 'maize' | 'beans'

export type CommodityEntry = {
  county: string
  metrics: {
    retail_price: number
  }
  market_count?: number
}
