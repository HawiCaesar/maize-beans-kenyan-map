import { getNoDataColor } from '../lib/choropleth'

type LegendProps = {
  colors: string[]
  labels: string[]
}

export function Legend({ colors, labels }: LegendProps) {
  return (
    <aside className="legend" aria-label="map legend">
      <h2>Legend (Quantile, 5 classes)</h2>
      <ul>
        {colors.map((color, idx) => (
          <li key={`${color}-${idx}`}>
            <span className="swatch" style={{ backgroundColor: color }} />
            <span>{labels[idx] ?? 'N/A'}</span>
          </li>
        ))}
        <li>
          <span className="swatch" style={{ backgroundColor: getNoDataColor() }} />
          <span>No data</span>
        </li>
      </ul>
    </aside>
  )
}
