import { useEffect, useRef } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

export default function MapView() {
  const boxRef = useRef(null)

  useEffect(() => {
    const map = L.map(boxRef.current, { preferCanvas: true }).setView([9.59, 76.52], 10)

    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; OpenStreetMap contributors',
    }).addTo(map)

    return () => map.remove()
  }, [])

  return (
    <>
      <h1>Map of Kottayam</h1>
      <p className="lead">Road and drainage lines will be added next.</p>
      <div ref={boxRef} style={{ height: '70vh' }} />
    </>
  )
}