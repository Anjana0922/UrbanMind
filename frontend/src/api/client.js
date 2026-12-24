const BASE_URL = 'http://localhost:5000'

export async function getJson(path, signal) {
  let response
  try {
    response = await fetch(`${BASE_URL}${path}`, { signal })
  } catch (error) {
    if (error.name === 'AbortError') throw error
    throw new Error('Cannot reach the backend. Start it with: python backend/app.py', { cause: error })
  }

  const data = await response.json().catch(() => null)
  if (!response.ok || data === null) {
    throw new Error(data?.error || data?.message || `Request failed (HTTP ${response.status})`)
  }
  return data
}
