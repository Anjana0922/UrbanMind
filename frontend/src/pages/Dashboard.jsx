import { useApi } from '../api/useApi'

const format = (value) => (typeof value === 'number' ? value.toLocaleString('en-IN') : '—')

const STATUSES = { pending: 'Pending', verified: 'Verified', in_progress: 'In progress', resolved: 'Resolved' }

export default function Dashboard() {
  const summary = useApi('/api/dashboard/summary')
  const incidentList = useApi('/api/incidents/')
  const repairList = useApi('/api/repairs/')

  const roads = summary.data?.infrastructure?.roads
  const drainage = summary.data?.infrastructure?.drainage_features
  const total = typeof roads === 'number' && typeof drainage === 'number' ? roads + drainage : null
  const incidents = incidentList.data?.incidents
  const requests = [summary, incidentList, repairList]
  const failed = requests.filter((request) => request.error)

  const cards = [
    { name: 'Infrastructure records', value: total, note: 'Roads and drainage', link: 'map' },
    { name: 'Road records', value: roads, note: 'Inventory, not damage reports', link: 'roads', tone: 'roads' },
    { name: 'Drainage features', value: drainage, note: 'Mapped, not verified failures', link: 'drainage', tone: 'drainage' },
    { name: 'KWA audit observations', value: summary.data?.observations?.kwa, note: 'Not all are leaks or repairs', link: 'water', tone: 'water' },
    { name: 'Reported incidents', value: incidentList.data?.total, note: 'May include test entries', link: 'incidents' },
    { name: 'Recorded repairs', value: repairList.data?.total, note: 'May include test entries', link: 'repairs' },
  ]

  return (
    <>
      <h1>Infrastructure memory for Kottayam</h1>
      <p className="lead">
        UrbanMind connects infrastructure records, reported incidents and maintenance work,
        to support historical analysis and future failure-risk assessment.
      </p>

      {requests.some((request) => request.loading) && <p role="status">Loading…</p>}
      {failed.length > 0 && (
        <div className="error" role="alert">
          <p>Some information could not be loaded. {failed[0].error}</p>
          <button type="button" onClick={() => failed.forEach((request) => request.reload())}>Try again</button>
        </div>
      )}

      <ul className="records">
        {cards.map((card) => (
          <li key={card.name} className={card.tone}>
            <h2><a href={`#${card.link}`}>{card.name}</a></h2>
            <p className="count"><strong>{format(card.value)}</strong></p>
            <p className="note">{card.note}</p>
          </li>
        ))}
      </ul>

      <div className="panels">
        <section>
          <h2>Incident status</h2>
          {incidents ? (
            <ul className="rows">
              {Object.entries(STATUSES).map(([key, label]) => (
                <li key={key}>
                  <span className={`badge ${key}`}>{label}</span>
                  <strong>{incidents.filter((item) => item.status === key).length}</strong>
                </li>
              ))}
            </ul>
          ) : <p className="note">Not available.</p>}
        </section>

        <section>
          <h2>Infrastructure distribution</h2>
          {total ? (
            [['Roads', roads], ['Drainage', drainage]].map(([label, value]) => (
              <label key={label}>
                {label}: {format(value)} ({((value / total) * 100).toFixed(1)}%)
                <progress value={value} max={total} />
              </label>
            ))
          ) : <p className="note">Not available.</p>}
          <p className="note"><a href="#map">Open the Kottayam map →</a></p>
        </section>

        <section>
          <h2>Recent incidents</h2>
          {!incidents && <p className="note">Not available.</p>}
          {incidents?.length === 0 && <p className="note">No incidents reported yet.</p>}
          <ul className="rows">
            {incidents?.slice(0, 5).map((item) => (
              <li key={item.id}>
                <span>{item.incident_type}{item.area_name ? `, ${item.area_name}` : ''}</span>
                <span className={`badge ${item.status}`}>{STATUSES[item.status]}</span>
              </li>
            ))}
          </ul>
        </section>
      </div>
    </>
  )
}