import { useEffect, useRef, useState } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'
import { getJson } from '../api/client'

const ROAD_STYLE = { color: '#c2570c', weight: 2 }
const DRAINAGE_STYLE = { color: '#1565a8', weight: 4 }

function popupText(lines) {
  const box = document.createElement('div')
  box.style.whiteSpace = 'pre-line'
  box.textContent = lines
    .map(([label, value]) => `${label}: ${value || 'Not recorded'}`)
    .join('\n')
  return box
}

const roadPopup = (p) => popupText([
  ['Road', p.RoadName],
  ['Category', p.RoadCatego],
  ['Owner', p.RoadOwner],
])

const drainagePopup = (p) => popupText([
  ['Drainage', p.name],
  ['Type', p.waterway],
  ['OpenStreetMap ID', p['@id']],
])

function draw(group, data, style, popup) {
  L.geoJSON(data, {
    style,
    pointToLayer: (feature, point) => L.circleMarker(point, style),
    onEachFeature: (feature, layer) => layer.bindPopup(() => popup(feature.properties)),
  }).addTo(group)
}

export default function MapView() {
  const boxRef = useRef(null)
  const layersRef = useRef(null)
  const [message, setMessage] = useState('Loading roads…')
  const [shown, setShown] = useState({ roads: true, drainage: true })
  const [failed, setFailed] = useState(false)
  const [attempt, setAttempt] = useState(0)

  useEffect(() => {
    const controller = new AbortController()
    const map = L.map(boxRef.current, { preferCanvas: true }).setView([9.59, 76.52], 10)

    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map)

    const roadLayer = L.featureGroup().addTo(map)
    const drainageLayer = L.featureGroup().addTo(map)
    layersRef.current = { map, roads: roadLayer, drainage: drainageLayer }

    async function loadLines() {
      let total = 1
      for (let offset = 0; offset < total; offset += 500) {
        const roads = await getJson(
          `/api/infrastructure/roads/?limit=500&offset=${offset}`,
          controller.signal,
        )
        total = roads.pagination.total
        draw(roadLayer, roads, ROAD_STYLE, roadPopup)
        setMessage(`Loading roads… ${offset + roads.features.length} of ${total}`)
      }

      // Drainage is drawn last so it stays on top of the roads
      const drainage = await getJson('/api/infrastructure/drainage/?limit=500', controller.signal)
      draw(drainageLayer, drainage, DRAINAGE_STYLE, drainagePopup)
      setMessage(
        `Loaded ${total} road records and ${drainage.features.length} drainage features. Click a line for details.`,
      )
    }

    loadLines().catch((error) => {
      if (error.name === 'AbortError') return
      setMessage(`Map data not fully loaded. ${error.message}`)
      setFailed(true)
    })

    return () => {
      controller.abort()
      map.remove()
    }
  }, [attempt])

  // Keep the checkboxes and the map layers in step
  useEffect(() => {
    const { map, roads, drainage } = layersRef.current
    if (shown.roads) roads.addTo(map)
    else roads.remove()
    if (shown.drainage) drainage.addTo(map).bringToFront()
    else drainage.remove()
  }, [shown, attempt])

  function retry() {
    setFailed(false)
    setMessage('Loading roads…')
    setAttempt(attempt + 1)
  }

  const toggle = (name) => setShown({ ...shown, [name]: !shown[name] })

  return (
    <>
      <h1>Map of Kottayam</h1>
      <p className="lead" role="status">{message}</p>
      {failed && <button type="button" onClick={retry}>Try again</button>}
      <div style={{ display: 'flex', gap: 20, margin: '8px 0' }}>
        <label style={{ color: ROAD_STYLE.color }}>
          <input type="checkbox" checked={shown.roads} onChange={() => toggle('roads')} /> ━ Roads
        </label>
        <label style={{ color: DRAINAGE_STYLE.color }}>
          <input type="checkbox" checked={shown.drainage} onChange={() => toggle('drainage')} /> ━ Drainage
        </label>
      </div>
      <p className="note">Water pipelines are not shown, as no pipeline map data is available.</p>
      <div ref={boxRef} style={{ height: '70vh' }} />
    </>
  )
}