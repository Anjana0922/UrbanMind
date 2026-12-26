
import { useEffect, useState } from 'react'
import BackendStatus from './components/BackendStatus'
import Dashboard from './pages/Dashboard'
import Records from './pages/Records'
import { recordPages } from './pages/recordPages'
import MapView from './pages/MapView'
import Locations from './pages/Locations'
import Incidents from './pages/Incidents'
import './App.css'

const PAGES = [
  { id: 'dashboard', label: 'Dashboard' },
  { id: 'roads', label: 'Roads' },
  { id: 'water', label: 'Water pipelines' },
  { id: 'drainage', label: 'Drainage' },
  { id: 'locations', label: 'Locations' },
  { id: 'incidents', label: 'Incidents' },
  { id: 'map', label: 'Map' },
]

const readPage = () => {
  const id = window.location.hash.slice(1)
  return PAGES.some((page) => page.id === id) ? id : 'dashboard'
}

export default function App() {
  const [page, setPage] = useState(readPage)

  useEffect(() => {
    const onHashChange = () => setPage(readPage())
    window.addEventListener('hashchange', onHashChange)
    return () => window.removeEventListener('hashchange', onHashChange)
  }, [])

  const current = PAGES.find((item) => item.id === page)

  return (
    <>
      <header>
        <span className="brand">UrbanMind</span>
        <nav aria-label="Main">
          {PAGES.map((item) => (
            <a
              key={item.id}
              href={`#${item.id}`}
              aria-current={item.id === page ? 'page' : undefined}
            >
              {item.label}
            </a>
          ))}
        </nav>
        <BackendStatus />
      </header>

      <main>
        {page === 'dashboard' ? (
          <Dashboard />
        ) : page === 'map' ? (
          <MapView />
        ) : page === 'locations' ? (
          <Locations />
        ) : page === 'incidents' ? (
          <Incidents />
        ) : recordPages[page] ? (
          <Records key={page} {...recordPages[page]} />
        ) : (
          <>
            <h1>{current.label}</h1>
            <p className="lead">This page has not been built yet.</p>
          </>
        )}
      </main>
    </>
  )
}
