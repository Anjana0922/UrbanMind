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
  const repairs = repairList.data?.repairs
  const requests = [summary, incidentList, repairList]
  const failed = requests.filter((request) => request.error)

  const figures = [
    ['Road records', roads, 'roads'],
    ['Drainage features', drainage, 'drainage'],
    ['KWA audit observations', summary.data?.observations?.kwa, 'water'],
    ['Reported incidents', incidentList.data?.total, 'incidents'],
    ['Recorded repairs', repairList.data?.total, 'repairs'],
  ]

  function repairSummary(id) {
    if (!repairs) return 'Not available'
    const linked = repairs.filter((repair) => repair.incident_id === id)
    if (linked.length === 0) return 'None recorded'
    const cost = linked.reduce((sum, repair) => sum + (repair.maintenance_cost || 0), 0)
    const count = `${linked.length} ${linked.length === 1 ? 'repair' : 'repairs'}`
    return cost ? `${count}, ₹${format(cost)}` : count
  }

  return (
    <>
      <h1>Infrastructure memory register</h1>
      <p className="lead">
        Kottayam district. Infrastructure records, reported incidents and repair work, kept
        together for historical analysis and future failure-risk assessment.
      </p>

      {requests.some((request) => request.loading) && <p role="status">Loading…</p>}
      {failed.length > 0 && (
        <div className="error" role="alert">
          <p>Some information could not be loaded. {failed[0].error}</p>
          <button type="button" onClick={() => failed.forEach((request) => request.reload())}>Try again</button>
        </div>
      )}

      <ul className="ledger">
        {figures.map(([label, value, link]) => (
          <li key={link}>
            <strong>{format(value)}</strong>
            <a href={`#${link}`}>{label}</a>
          </li>
        ))}
      </ul>

      <div className="columns">
        <section>
          <h2>Incident and repair history</h2>
          {!incidents && <p className="note">Not available.</p>}
          {incidents?.length === 0 && <p className="note">No incidents reported yet.</p>}
          {incidents?.length > 0 && (
            <div className="table-wrap">
              <table>
                <thead>
                  <tr><th>Incident</th><th>Location</th><th>Date</th><th>Status</th><th>Repair work</th></tr>
                </thead>
                <tbody>
                  {incidents.slice(0, 8).map((item) => (
                    <tr key={item.id}>
                      <td>#{item.id} {item.incident_type}</td>
                      <td>{item.area_name || '—'}</td>
                      <td>{item.incident_date || '—'}</td>
                      <td><span className={`badge ${item.status}`}>{STATUSES[item.status]}</span></td>
                      <td>{repairSummary(item.id)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          <p className="note">
            Showing up to 8 latest reports, which may include test entries.
            {' '}<a href="#incidents">Report an incident</a> or <a href="#repairs">record a repair</a>.
          </p>
        </section>

        <div>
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
            <h2>Mapped infrastructure</h2>
            {total ? (
              [['Roads', roads], ['Drainage', drainage]].map(([label, value]) => (
                <label key={label}>
                  {label}: {format(value)} ({((value / total) * 100).toFixed(1)}%)
                  <progress value={value} max={total} />
                </label>
              ))
            ) : <p className="note">Not available.</p>}
            <p className="note">
              Inventory records, not verified failures. <a href="#map">Open the map</a>
            </p>
          </section>
        </div>
      </div>
    </>
  )
}