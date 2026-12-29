const URL = 'http://localhost:5000/api/repairs/'

export async function createRepair(repair) {
  const response = await fetch(URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(repair),
  })
  const data = await response.json()
  if (!response.ok) throw new Error(data.error || 'Failed to record repair')
  return data
}