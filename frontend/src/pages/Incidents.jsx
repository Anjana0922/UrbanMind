
import { useEffect, useState } from 'react'
import { getIncidents, createIncident } from '../api/incidents'
import { useApi } from '../api/useApi'

const EMPTY = {
  infrastructure_type: 'road',
  incident_type: '',
  description: '',
  location_id: '',
  incident_date: '',
}

const STATUSES = ['pending', 'verified', 'in_progress', 'resolved']

export default function Incidents() {
  const { data: locations, loading: locationsLoading, error: locationsError } =
    useApi('/api/locations/')

  const [incidents, setIncidents] = useState([])
  const [form, setForm] = useState(EMPTY)
  const [filterType, setFilterType] = useState('')
  const [filterStatus, setFilterStatus] = useState('')
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  async function loadIncidents() {
    setLoading(true)
    setError('')

    try {
      const rows = await getIncidents({
        infrastructure_type: filterType,
        status: filterStatus,
      })
      setIncidents(rows)
    } catch (problem) {
      setError(problem.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadIncidents()
  }, [filterType, filterStatus])

  const change = (event) => {
    setForm({ ...form, [event.target.name]: event.target.value })
  }

  async function save(event) {
    event.preventDefault()
    setSaving(true)
    setMessage('')

    try {
      const incident = {
        ...form,
        location_id: form.location_id ? Number(form.location_id) : null,
        incident_date: form.incident_date || null,
      }

      await createIncident(incident)

      setMessage('Incident registered successfully.')
      setForm(EMPTY)
      await loadIncidents()
    } catch (problem) {
      setMessage(`Not saved. ${problem.message}`)
    } finally {
      setSaving(false)
    }
  }

  return (
    <>
      <h1>Incident Management</h1>
      <p className="lead">
        Register and monitor reported infrastructure incidents.
      </p>

      <section>
        <h2>Report a new incident</h2>

        <form className="toolbar" onSubmit={save}>
          <label>
            Infrastructure type
            <select
              name="infrastructure_type"
              value={form.infrastructure_type}
              onChange={change}
              required
            >
              <option value="road">Road</option>
              <option value="water_pipeline">Water Pipeline</option>
              <option value="drainage">Drainage</option>
            </select>
          </label>

          <label>
            Incident type
            <input
              name="incident_type"
              value={form.incident_type}
              onChange={change}
              placeholder="e.g. Road damage, Water leakage"
              required
            />
          </label>

          <label>
            Location
            <select
              name="location_id"
              value={form.location_id}
              onChange={change}
            >
              <option value="">Select location (optional)</option>
              {locations?.map((location) => (
                <option key={location.id} value={location.id}>
                  {location.area_name}
                </option>
              ))}
            </select>
          </label>

          <label>
            Incident date
            <input
              type="date"
              name="incident_date"
              value={form.incident_date}
              onChange={change}
            />
          </label>

          <label>
            Description
            <textarea
              name="description"
              value={form.description}
              onChange={change}
              rows="3"
              placeholder="Describe the reported infrastructure problem..."
              required
            />
          </label>

          <button type="submit" disabled={saving}>
            {saving ? 'Saving...' : 'Register incident'}
          </button>
        </form>

        {locationsLoading && <p>Loading locations...</p>}
        {locationsError && (
          <p className="error" role="alert">
            Could not load locations: {locationsError}
          </p>
        )}
        <p role="status">{message}</p>
      </section>

      <section>
        <h2>Reported incidents</h2>

        <div className="toolbar">
          <label>
            Infrastructure filter
            <select
              value={filterType}
              onChange={(event) => setFilterType(event.target.value)}
            >
              <option value="">All infrastructure</option>
              <option value="road">Road</option>
              <option value="water_pipeline">Water Pipeline</option>
              <option value="drainage">Drainage</option>
            </select>
          </label>

          <label>
            Status filter
            <select
              value={filterStatus}
              onChange={(event) => setFilterStatus(event.target.value)}
            >
              <option value="">All statuses</option>
              {STATUSES.map((status) => (
                <option key={status} value={status}>
                  {status.replace('_', ' ')}
                </option>
              ))}
            </select>
          </label>

          <button type="button" onClick={loadIncidents}>
            Refresh
          </button>
        </div>

        {loading && <p>Loading incidents...</p>}

        {error && (
          <div className="error" role="alert">
            <p>{error}</p>
            <button type="button" onClick={loadIncidents}>
              Try again
            </button>
          </div>
        )}

        {!loading && !error && incidents.length === 0 && (
          <p>No incidents found.</p>
        )}

        {!loading && incidents.length > 0 && (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Infrastructure</th>
                  <th>Incident type</th>
                  <th>Location</th>
                  <th>Date</th>
                  <th>Description</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {incidents.map((incident) => (
                  <tr key={incident.id}>
                    <td>{incident.id}</td>
                    <td>{incident.infrastructure_type.replace('_', ' ')}</td>
                    <td>{incident.incident_type}</td>
                    <td>{incident.area_name || '—'}</td>
                    <td>{incident.incident_date || '—'}</td>
                    <td>{incident.description}</td>
                    <td>{incident.status.replace('_', ' ')}</td>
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
