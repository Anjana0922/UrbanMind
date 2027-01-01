import { useApi } from '../api/useApi'

const format = (value) => (typeof value === 'number' ? value.toLocaleString('en-IN') : '—')

const STATUSES = { pending: 'Pending', verified: 'Verified', in_progress: 'In progress', resolved: 'Resolved' }

export default function Dashboard() {
  const summary = useApi('/api/dashboard/summary')
  const incidentList = useApi('/api/incidents/')
  const repairList = useApi('/api/repairs/')

  const incidents = incidentList.data?.incidents
  const open = incidents?.filter((item) => item.status !== 'resolved').length
  const failed = [summary, incidentList, repairList].filter((request) => request.error)

  const records = [
    ['Roads', summary.data?.infrastructure?.roads, 'roads'],
    ['Drainage features', summary.data?.infrastructure?.drainage_features, 'drainage'],
    ['KWA audit observations', summary.data?.observations?.kwa, 'water'],
  ]

  return (
    <>
      <h1>Kottayam overview</h1>

      {failed.length > 0 && (
        <div className="error" role="alert">
          <p>{failed[0].error}</p>
          <button type="button" onClick={() => failed.forEach((request) => request.reload())}>Try again</button>
        </div>
      )}

      <ul className="ledger">
        <li><strong>{format(open)}</strong><a href="#incidents">Open incidents</a></li>
        <li><strong>{format(repairList.data?.total)}</strong><a href="#repairs">Repairs recorded</a></li>
      </ul>

      <div className="columns">
        <section>
          <h2>Recent incidents</h2>
          {incidentList.loading && <p role="status">Loading…</p>}
          {incidents?.length === 0 && <p className="note">No incidents reported.</p>}
          {incidents?.length > 0 && (
            <div className="table-wrap">
              <table>
                <thead>
                  <tr><th>Incident</th><th>Location</th><th>Date</th><th>Status</th></tr>
                </thead>
                <tbody>
                  {incidents.slice(0, 5).map((item) => (
                    <tr key={item.id}>
                      <td>{item.incident_type}</td>
                      <td>{item.area_name || '—'}</td>
                      <td>{item.incident_date || '—'}</td>
                      <td><span className={`badge ${item.status}`}>{STATUSES[item.status]}</span></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>

        <section>
          <h2>Infrastructure</h2>
          <ul className="rows">
            {records.map(([label, value, link]) => (
              <li key={link}>
                <a href={`#${link}`}>{label}</a>
                <strong>{format(value)}</strong>
              </li>
            ))}
          </ul>
          <p><a href="#map">Open map →</a></p>
        </section>
      </div>
    </>
  )
}