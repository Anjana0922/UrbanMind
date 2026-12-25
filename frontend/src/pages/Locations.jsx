import { useState } from 'react'
import { useApi } from '../api/useApi'

const EMPTY = { area_name: '', address: '', latitude: '', longitude: '' }

const toNumber = (text) => (text === '' ? null : Number(text))

export default function Locations() {
  const { loading, data, error, reload } = useApi('/api/locations/')
  const [form, setForm] = useState(EMPTY)
  const [message, setMessage] = useState('')
  const [saving, setSaving] = useState(false)

  const change = (event) => setForm({ ...form, [event.target.name]: event.target.value })

  async function save(event) {
    event.preventDefault()
    setSaving(true)
    setMessage('')
    try {
      const response = await fetch('http://localhost:5000/api/locations/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          area_name: form.area_name,
          address: form.address,
          latitude: toNumber(form.latitude),
          longitude: toNumber(form.longitude),
        }),
      })
      const result = await response.json()
      if (!response.ok) throw new Error(result.error)
      setMessage('Location saved.')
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
      <h1>Locations</h1>
      <p className="lead">Add and view locations.</p>

      <form className="toolbar" onSubmit={save}>
        <label>Area name
          <input name="area_name" value={form.area_name} onChange={change} required />
        </label>
        <label>Address
          <input name="address" value={form.address} onChange={change} />
        </label>
        <label>Latitude (optional)
          <input name="latitude" type="number" step="any" min="-90" max="90" value={form.latitude} onChange={change} />
        </label>
        <label>Longitude (optional)
          <input name="longitude" type="number" step="any" min="-180" max="180" value={form.longitude} onChange={change} />
        </label>
        <button type="submit" disabled={saving}>{saving ? 'Saving…' : 'Add location'}</button>
      </form>
      <p role="status">{message}</p>

      {loading && <p>Loading locations…</p>}
      {error && (
        <div className="error" role="alert">
          <p>{error}</p>
          <button type="button" onClick={reload}>Try again</button>
        </div>
      )}
      {data && data.length === 0 && <p>No locations added yet.</p>}
      {data && data.length > 0 && (
        <div className="table-wrap">
          <table>
            <thead>
              <tr><th>Area name</th><th>Address</th><th>Latitude</th><th>Longitude</th></tr>
            </thead>
            <tbody>
              {data.map((item) => (
                <tr key={item.id}>
                  <td>{item.area_name}</td>
                  <td>{item.address || '—'}</td>
                  <td>{item.latitude ?? '—'}</td>
                  <td>{item.longitude ?? '—'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  )
}