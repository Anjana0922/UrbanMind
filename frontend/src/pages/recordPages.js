import { loadDrainage, loadRoads, loadWater } from '../api/records'

export const recordPages = {
  roads: {
    title: 'Roads',
    load: loadRoads,
    filter: { key: 'RoadCatego', label: 'Category' },
    columns: [
      ['RoadName', 'Road name'],
      ['RoadCatego', 'Category'],
      ['RoadOwner', 'Owner'],
      ['BLOCK_ID', 'Block ID'],
    ],
  },
  water: {
    title: 'Water pipelines',
    load: loadWater,
    filter: { key: 'observation_type', label: 'Observation type' },
    columns: [
      ['location', 'Location'],
      ['observation_type', 'Observation type'],
      ['description', 'Description'],
      ['status', 'Status in report'],
      ['source_page', 'Report page'],
    ],
  },
  drainage: {
    title: 'Drainage',
    load: loadDrainage,
    filter: { key: 'waterway', label: 'Waterway type' },
    columns: [
      ['name', 'Name'],
      ['waterway', 'Waterway type'],
      ['@id', 'OpenStreetMap ID'],
    ],
  },
}
