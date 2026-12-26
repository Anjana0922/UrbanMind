
const BASE_URL = 'http://localhost:5000'

export async function getIncidents(filters = {}) {
  const params = new URLSearchParams()

  if (filters.infrastructure_type) {
    params.set('infrastructure_type', filters.infrastructure_type)
  }

  if (filters.status) {
    params.set('status', filters.status)
  }

  const query = params.toString()
  const response = await fetch(
    `${BASE_URL}/api/incidents/${query ? `?${query}` : ''}`
  )

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.error || 'Failed to load incidents')
  }

  return data.incidents
}

export async function createIncident(incident) {
  const response = await fetch(`${BASE_URL}/api/incidents/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(incident),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.error || 'Failed to register incident')
  }

  return data
}
