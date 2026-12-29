import { useEffect, useState } from 'react'
import BackendStatus from './components/BackendStatus'
import Dashboard from './pages/Dashboard'
import Records from './pages/Records'
import { recordPages } from './pages/recordPages'
import MapView from './pages/MapView'
import Locations from './pages/Locations'
import Incidents from './pages/Incidents'
import Repairs from './pages/Repairs'
import './App.css'

const GROUPS = [
  { title: 'Overview', pages: [
    { id: 'dashboard', icon: 'M3 3h8v8H3zM13 3h8v5h-8zM13 10h8v11h-8zM3 13h8v8H3z', label: 'Dashboard' },
    { id: 'map', icon: 'M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3zM9 3v15M15 6v15', label: 'Map' },
  ] },
  { title: 'Infrastructure Records', pages: [
    { id: 'roads', icon: 'M8 3L4 21M16 3l4 18M12 4v3M12 11v3M12 18v3', label: 'Roads' },
    { id: 'water', icon: 'M12 3c4 5 6 8 6 11a6 6 0 01-12 0c0-3 2-6 6-11z', label: 'Water pipelines' },
    { id: 'drainage', icon: 'M3 8c3-3 6 3 9 0s6 3 9 0M3 16c3-3 6 3 9 0s6 3 9 0', label: 'Drainage' },
  ] },
  { title: 'Management', pages: [
    { id: 'incidents', icon: 'M12 3l10 18H2zM12 10v5M12 18v.5', label: 'Incidents' },
    { id: 'repairs', icon: 'M14 6a4 4 0 005 5l-9 9a2.8 2.8 0 01-4-4l9-9zM14 6a4 4 0 015-3l-3 3 2 2 3-3a4 4 0 01-2 5', label: 'Repairs & Maintenance' },
    { id: 'locations', icon: 'M12 21s7-6 7-12a7 7 0 00-14 0c0 6 7 12 7 12zM12 7a2 2 0 100 4 2 2 0 000-4z', label: 'Locations' },
  ] },
]

const PAGES = GROUPS.flatMap((group) => group.pages)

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
    <div className="layout">
      <aside className="sidebar">
        <span className="brand">UrbanMind</span>
        <nav aria-label="Main">
          {GROUPS.map((group) => [
            <p key={group.title} className="nav-title">{group.title}</p>,
            ...group.pages.map((item) => (
              <a key={item.id} href={`#${item.id}`} aria-current={item.id === page ? 'page' : undefined}>
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d={item.icon} /></svg>
                {item.label}
              </a>
            )),
          ])}
        </nav>
      </aside>

      <main>
        <BackendStatus />
        {page === 'dashboard' ? (
          <Dashboard />
        ) : page === 'map' ? (
          <MapView />
        ) : page === 'locations' ? (
          <Locations />
        ) : page === 'incidents' ? (
          <Incidents />
        ) : page === 'repairs' ? (
          <Repairs />
        ) : recordPages[page] ? (
          <Records key={page} {...recordPages[page]} />
        ) : (
          <>
            <h1>{current.label}</h1>
            <p className="lead">This page has not been built yet.</p>
          </>
        )}
      </main>
    </div>
  )
}