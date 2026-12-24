import { getJson } from './client'

const BATCH = 500

// Reads every batch and keeps only the properties, not the map shapes
async function loadFeatures(path, signal) {
  const rows = []
  let total = 1
  for (let offset = 0; offset < total; offset += BATCH) {
    const data = await getJson(`${path}?limit=${BATCH}&offset=${offset}`, signal)
    total = data.pagination.total
    rows.push(...data.features.map((feature) => feature.properties))
  }
  return rows
}

export const loadRoads = (signal) => loadFeatures('/api/infrastructure/roads/', signal)

export const loadDrainage = (signal) => loadFeatures('/api/infrastructure/drainage/', signal)

export const loadWater = async (signal) =>
  (await getJson('/api/observations/kwa/?limit=500', signal)).observations
