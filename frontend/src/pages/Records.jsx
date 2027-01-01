import { useState } from 'react'
import { useApi } from '../api/useApi'

const PAGE_SIZE = 50

export default function Records({ title, note, load, filter, columns }) {
  const { loading, data, error, reload } = useApi(load)
  const [search, setSearch] = useState('')
  const [choice, setChoice] = useState('')
  const [page, setPage] = useState(0)

  const rows = data || []
  const options = [...new Set(rows.map((row) => row[filter.key]).filter(Boolean))].sort()
  const query = search.trim().toLowerCase()
  const matches = rows.filter(
    (row) =>
      (!choice || row[filter.key] === choice) &&
      columns.some(([key]) => String(row[key] ?? '').toLowerCase().includes(query)),
  )
  const pages = Math.max(1, Math.ceil(matches.length / PAGE_SIZE))
  const visible = matches.slice(page * PAGE_SIZE, (page + 1) * PAGE_SIZE)

  return (
    <>
      <h1>{title}</h1>
            {note && <p className="note">{note}</p>}
      {loading && <p role="status">Loading records…</p>}

      {error && (
        <div className="error" role="alert">
          <p>{error}</p>
          <button type="button" onClick={reload}>Try again</button>
        </div>
      )}

      {data && (
        <>
          <div className="toolbar">
            <label>
              Search
              <input
                type="search"
                value={search}
                onChange={(event) => { setSearch(event.target.value); setPage(0) }}
              />
            </label>
            <label>
              {filter.label}
              <select value={choice} onChange={(event) => { setChoice(event.target.value); setPage(0) }}>
                <option value="">All</option>
                {options.map((option) => <option key={option}>{option}</option>)}
              </select>
            </label>
          </div>

          <p role="status">{matches.length} of {rows.length} records</p>

          {matches.length === 0 ? (
            <p>No records match. Change the search or filter.</p>
          ) : (
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>{columns.map(([key, label]) => <th key={key}>{label}</th>)}</tr>
                </thead>
                <tbody>
                  {visible.map((row, index) => (
                    <tr key={page * PAGE_SIZE + index}>
                      {columns.map(([key]) => <td key={key}>{row[key] || '—'}</td>)}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {pages > 1 && (
            <div className="pager">
              <button type="button" disabled={page === 0} onClick={() => setPage(page - 1)}>Previous</button>
              <span>Page {page + 1} of {pages}</span>
              <button type="button" disabled={page + 1 >= pages} onClick={() => setPage(page + 1)}>Next</button>
            </div>
          )}
        </>
      )}
    </>
  )
}
