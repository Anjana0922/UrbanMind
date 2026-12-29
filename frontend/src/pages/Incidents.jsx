import { useCallback, useState } from 'react'
import { getIncidents, createIncident } from '../api/incidents'
import { useApi } from '../api/useApi'

const EMPTY = {
  infrastructure_type: 'road',
  incident_type: '',
  location_name: '',
  incident_date: '',
  description: '',
}

const TYPES = { road: 'Road', water_pipeline: 'Water pipeline', drainage: 'Drainage' }
const STATUSES = { pending: 'Pending', verified: 'Verified', in_progress: 'In progress', resolved: 'Resolved' }

const toOptions = (choices) =>
  Object.entries(choices).map(([value, label]) => <option key={value} value={value}>{label}</option>)

export default function Incidents() {
  const [form, setForm] = useState(EMPTY)
  const [filterType, setFilterType] = useState('')
  const [filterStatus, setFilterStatus] = useState('')
  const [saving, setSaving] = useState(false)
  const [message, setMessage] = useState('')

  const load = useCallback(
    () => getIncidents({ infrastructure_type: filterType, status: filterStatus }),
    [filterType, filterStatus],
  )
  const { data: incidents, loading, error, reload } = useApi(load)

  const change = (event) => setForm({ ...form, [event.target.name]: event.target.value })

  async function save(event) {
    event.preventDefault()
    setSaving(true)
    setMessage('')

    // location_name is left out when empty, and location_id is never sent
    const { location_name, incident_date, ...rest } = form
    const incident = { ...rest, incident_date: incident_date || null }
    if (location_name.trim()) incident.location_name = location_name.trim()

    try {
      const result = await createIncident(incident)
      setMessage(
        result.location_created
          ? 'Incident registered. A new location was added.'
          : 'Incident registered.',
      )
      setForm(EMPTY)
      reload()
    } catch (problem) {
      setMessage(`Not saved. ${problem.message}`)
    } finally {
      setSaving(false)
    }
  }

  return (
    <>
      <h1>Incidents</h1>
      <p className="lead">Register and monitor reported infrastructure incidents.</p>

      <section>
        <h2>Report a new incident</h2>
        <form className="toolbar" onSubmit={save}>
          <label>Infrastructure type
            <select name="infrastructure_type" value={form.infrastructure_type} onChange={change}>
              {toOptions(TYPES)}
            </select>
          </label>
          <label>Incident type
            <input name="incident_type" value={form.incident_type} onChange={change} placeholder="e.g. Water leakage" required />
          </label>
          <label>Location name (optional)
            <input name="location_name" value={form.location_name} onChange={change} placeholder="e.g. Vaikom" />
          </label>
          <label>Incident date
            <input type="date" name="incident_date" value={form.incident_date} onChange={change} />
          </label>
          <label>Description
            <textarea name="description" value={form.description} onChange={change} rows="3" required />
          </label>
          <button type="submit" disabled={saving}>{saving ? 'Saving…' : 'Register incident'}</button>
        </form>
        <p role="status">{message}</p>
      </section>

      <section>
        <h2>Reported incidents</h2>
        <div className="toolbar">
          <label>Infrastructure
            <select value={filterType} onChange={(event) => setFilterType(event.target.value)}>
              <option value="">All</option>
              {toOptions(TYPES)}
            </select>
          </label>
          <label>Status
            <select value={filterStatus} onChange={(event) => setFilterStatus(event.target.value)}>
              <option value="">All</option>
              {toOptions(STATUSES)}
            </select>
          </label>
          <button type="button" onClick={reload}>Refresh</button>
        </div>

        {loading && <p role="status">Loading incidents…</p>}
        {error && (
          <div className="error" role="alert">
            <p>{error}</p>
            <button type="button" onClick={reload}>Try again</button>
          </div>
        )}
        {incidents && incidents.length === 0 && <p>No incidents found.</p>}
        {incidents && incidents.length > 0 && (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>ID</th><th>Infrastructure</th><th>Incident type</th><th>Location</th>
                  <th>Date</th><th>Description</th><th>Status</th>
                </tr>
              </thead>
              <tbody>
                {incidents.map((incident) => (
                  <tr key={incident.id}>
                    <td>{incident.id}</td>
                    <td>{TYPES[incident.infrastructure_type]}</td>
                    <td>{incident.incident_type}</td>
                    <td>{incident.area_name || '—'}</td>
                    <td>{incident.incident_date || '—'}</td>
                    <td>{incident.description}</td>
                    <td><span className={`badge ${incident.status}`}>{STATUSES[incident.status]}</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </>
  )
}