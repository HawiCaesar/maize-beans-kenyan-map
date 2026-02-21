import { useMemo, useState } from 'react'
import { MapContainer, TileLayer } from 'react-leaflet'

import './App.css'
import { counties } from './counties'
import dataset from './data/maize-beans-dec-2025.json'
import { Legend } from './components/Legend'
import { RenderCounties } from './components/RenderCounties'
import { createQuantileScale, getPalette, getRangeLabels } from './lib/choropleth'
import type { CommodityEntry, CommodityKey } from './types/map'

function App() {
  const [commodity, setCommodity] = useState<CommodityKey>('maize')
  const [metric] = useState<'retail_price'>('retail_price')

  const entries = useMemo<CommodityEntry[]>(() => {
    return dataset.commodities[commodity] as CommodityEntry[]
  }, [commodity])

  const metricValues = useMemo(() => entries.map((entry) => entry.metrics.retail_price), [entries])
  const scale = useMemo(() => createQuantileScale(metricValues), [metricValues])
  const legendLabels = useMemo(() => getRangeLabels(scale, metricValues), [scale, metricValues])
  const countyTotal = counties.length
  const missingCount = Math.max(countyTotal - entries.length, 0)
  const hasNoCommodityData = entries.length === 0

  return (
    <main className="app">
      <header className="header">
        <h1>Kenya County Retail Prices</h1>
        <p>Period: {dataset.meta.period} | Metric: {metric} (KES)</p>
      </header>

      <section className="controls">
        <label htmlFor="commodity">Commodity</label>
        <select id="commodity" value={commodity} onChange={(e) => setCommodity(e.target.value as CommodityKey)}>
          <option value="maize">Maize</option>
          <option value="beans">Beans</option>
        </select>
        <label htmlFor="metric">Metric</label>
        <select id="metric" value={metric} disabled>
          <option value="retail_price">Retail price (v1)</option>
        </select>
        <span className="meta">County records: {entries.length}</span>
      </section>
      {hasNoCommodityData ? (
        <section className="status status-warning">
          No {commodity} data is available yet. Counties are shown in gray with <strong>No data</strong> tooltips.
        </section>
      ) : (
        <section className="status status-info">
          Coverage: {entries.length}/{countyTotal} counties ({missingCount} missing in current dataset).
        </section>
      )}

      <div className="layout">
        <section className="map-wrap">
          <MapContainer center={[0.0236, 37.9062]} zoom={6.4} scrollWheelZoom={false} className="map">
            <TileLayer
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            />
            <RenderCounties entries={entries} />
          </MapContainer>
        </section>
        <div className="side-panel">
          <Legend colors={getPalette()} labels={legendLabels} />
          <section className="notes">
            <h2>Data Notes</h2>
            <ul>
              <li>Source: {dataset.meta.source}</li>
              <li>Metric: retail_price (KES)</li>
              <li>Missing counties render in gray.</li>
              <li>Beans extraction is pending page mapping.</li>
            </ul>
          </section>
        </div>
      </div>
    </main>
  )
}

export default App
