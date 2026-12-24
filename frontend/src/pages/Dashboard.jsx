import { useApi } from '../api/useApi'

const format = (value) =>
  typeof value === 'number' ? value.toLocaleString('en-IN') : 'Not available'

export default function Dashboard() {
  const { loading, data, error, reload } = useApi('/api/dashboard/summary')

  const rows = [
    {
      key: 'roads',
      name: 'Roads',
      value: data?.infrastructure?.roads,
      unit: 'road records',
      note: 'Infrastructure inventory, not damage reports.',
    },
    {
      key: 'water',
      name: 'Water',
      value: data?.observations?.kwa,
      unit: 'KWA audit observations',
      note: 'From an audit report. Not all are leaks or repairs.',
    },
    {
      key: 'drainage',
      name: 'Drainage',
      value: data?.infrastructure?.drainage_features,
      unit: 'mapped features',
      note: '© OpenStreetMap contributors. Not verified failures.',
    },
  ]

  return (
    <>
      <h1>Kottayam district</h1>
      <p className="lead">Infrastructure records collected so far.</p>

      {loading && <p role="status">Loading records…</p>}

      {error && (
        <div className="error" role="alert">
          <p>{error}</p>
          <button type="button" onClick={reload}>Try again</button>
        </div>
      )}

      {data && (
        <ul className="records">
          {rows.map((row) => (
            <li key={row.key} className={row.key}>
              <h2><a href={`#${row.key}`}>{row.name} →</a></h2>
              <p className="count">
                <strong>{format(row.value)}</strong> {row.unit}
              </p>
              <p className="note">{row.note}</p>
            </li>
          ))}
        </ul>
      )}
    </>
  )
}
