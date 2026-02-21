import type { Layer } from 'leaflet'
import { GeoJSON, Tooltip } from 'react-leaflet'

import { counties } from '../counties'
import type { CommodityEntry } from '../types/map'
import { buildCountyValueMap, createQuantileScale } from '../lib/choropleth'

type RenderCountiesProps = {
  entries: CommodityEntry[]
}

export function RenderCounties({ entries }: RenderCountiesProps) {
  const countyToValue = buildCountyValueMap(entries)
  const scale = createQuantileScale(entries.map((entry) => entry.metrics.retail_price))

  return (
    <>
      {counties.map((county) => {
        const countyName = county.properties.name
        const key = countyName.trim().toLowerCase()
        const value = countyToValue.get(key) ?? null
        const fillColor = scale.colorFor(value)

        return (
          <GeoJSON
            key={countyName}
            data={county}
            style={{
              fillColor,
              fillOpacity: 0.7,
              weight: 1,
              opacity: 1,
              color: '#334155',
              dashArray: '2',
            }}
            eventHandlers={{
              mouseover: (event) => {
                const layer = event.target as Layer & { setStyle: (style: object) => void; bringToFront: () => void }
                layer.setStyle({
                  weight: 2,
                  color: '#0f172a',
                  dashArray: '',
                })
                layer.bringToFront()
              },
              mouseout: (event) => {
                const layer = event.target as Layer & { setStyle: (style: object) => void }
                layer.setStyle({
                  weight: 1,
                  color: '#334155',
                  dashArray: '2',
                })
              },
            }}
          >
            <Tooltip sticky>
              <div>
                <strong>{countyName}</strong>
                <br />
                {value === null ? 'No data' : `Retail price: KES ${value.toFixed(2)}`}
              </div>
            </Tooltip>
          </GeoJSON>
        )
      })}
    </>
  )
}
