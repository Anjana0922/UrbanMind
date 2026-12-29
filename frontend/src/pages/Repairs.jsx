import { useState } from 'react'
import { createRepair } from '../api/repairs'
import { useApi } from '../api/useApi'

const EMPTY = { incident_id: '', repair_date: '', maintenance_cost: '', description: '' }

export default function Repairs() {
  const [filter, setFilter] = useState('')
  const [form, setForm] = useState(EMPTY)
  const [saving, setSaving] = useState(false)
  const [message, setMessage] = useState('')
  const incidentList = useApi('/api/incidents/')
  const { data, loading, error, reload } = useApi(
    filter ? `/api/repairs/?incident_id=${filter}` : '/api/repairs/',
  )

  const incidents = incidentList.data?.incidents || []
  const repairs = data?.repairs
  const options = incidents.map((item) => (
    <option key={item.id} value={item.id}>
      #{item.id} {item.incident_type}{item.area_name ? `, ${item.area_name}` : ''}
    </option>
  ))

  const change = (event) => setForm({ ...form, [event.target.name]: event.target.value })

  async function save(event) {
    event.preventDefault()
    setSaving(true)
    setMessage('')
    try {
      await createRepair({
        incident_id: Number(form.incident_id),
        description: form.description,
        repair_date: form.repair_date || null,
        maintenance_cost: form.maintenance_cost === '' ? null : Number(form.maintenance_cost),
      })
      setMessage('Repair recorded.')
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
      <h1>Repairs &amp; Maintenance</h1>
      <p className="lead">Record maintenance work against reported incidents.</p>

      <section>
        <h2>Record a repair</h2>
        <form className="toolbar" onSubmit={save}>
          <label>Incident
            <select name="incident_id" value={form.incident_id} onChange={change} required>
              <option value="">Select an incident</option>
              {options}
            </select>
          </label>
          <label>Repair date
            <input type="date" name="repair_date" value={form.repair_date} onChange={change} />
          </label>
          <label>Maintenance cost (₹)
            <input type="number" name="maintenance_cost" min="0" step="any" value={form.maintenance_cost} onChange={change} />
          </label>
          <label>Repair description
            <textarea name="description" rows="3" value={form.description} onChange={change} required />
          </label>
          <button type="submit" disabled={saving}>{saving ? 'Saving…' : 'Record repair'}</button>
        </form>
        {incidentList.error && <p className="error" role="alert">{incidentList.error}</p>}
        <p role="status">{message}</p>
      </section>

      <section>
        <h2>Repair records</h2>
        <div className="toolbar">
          <label>Incident
            <select value={filter} onChange={(event) => setFilter(event.target.value)}>
              <option value="">All incidents</option>
              {options}
            </select>
          </label>
          <button type="button" onClick={reload}>Refresh</button>
        </div>

        {loading && <p role="status">Loading repairs…</p>}
        {error && (
          <div className="error" role="alert">
            <p>{error}</p>
            <button type="button" onClick={reload}>Try again</button>
          </div>
        )}
        {repairs && repairs.length === 0 && <p>No repairs recorded.</p>}
        {repairs && repairs.length > 0 && (
          <div className="table-wrap">
            <table>
              <thead>
                <tr><th>ID</th><th>Incident</th><th>Repair description</th><th>Date</th><th>Cost (₹)</th></tr>
              </thead>
              <tbody>
                {repairs.map((repair) => (
                  <tr key={repair.id}>
                    <td>{repair.id}</td>
                    <td>#{repair.incident_id} {repair.incident_type}</td>
                    <td>{repair.description}</td>
                    <td>{repair.repair_date || '—'}</td>
                    <td>{repair.maintenance_cost?.toLocaleString('en-IN') ?? '—'}</td>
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