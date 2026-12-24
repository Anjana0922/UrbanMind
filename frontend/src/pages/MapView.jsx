import { useEffect, useRef, useState } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'
import { getJson } from '../api/client'

const DRAINAGE_STYLE = { color: '#1565a8', weight: 4 }

function popupText(properties) {
  const box = document.createElement('div')
  box.style.whiteSpace = 'pre-line'
  box.textContent = [
    `Name: ${properties.name || 'Not recorded'}`,
    `Type: ${properties.waterway || 'Not recorded'}`,
    `OpenStreetMap ID: ${properties['@id'] || 'Not recorded'}`,
  ].join('\n')
  return box
}

export default function MapView() {
  const boxRef = useRef(null)
  const [message, setMessage] = useState('Loading drainage…')

  useEffect(() => {
    const controller = new AbortController()
    const map = L.map(boxRef.current, { preferCanvas: true }).setView([9.59, 76.52], 10)

    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map)

    getJson('/api/infrastructure/drainage/?limit=500', controller.signal)
      .then((data) => {
        L.geoJSON(data, {
          style: DRAINAGE_STYLE,
          pointToLayer: (feature, point) => L.circleMarker(point, DRAINAGE_STYLE),
          onEachFeature: (feature, layer) => layer.bindPopup(popupText(feature.properties)),
        }).addTo(map)
        setMessage(
          data.features.length
            ? `Blue: ${data.features.length} mapped drainage features. Click one for details.`
            : 'No drainage features found.',
        )
      })
      .catch((error) => {
        if (error.name !== 'AbortError') setMessage(`Drainage not loaded. ${error.message}`)
      })

    return () => {
      controller.abort()
      map.remove()
    }
  }, [])

  return (
    <>
      <h1>Map of Kottayam</h1>
      <p className="lead" role="status">{message}</p>
      <div ref={boxRef} style={{ height: '70vh' }} />
    </>
  )
}