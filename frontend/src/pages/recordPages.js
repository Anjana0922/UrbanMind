import { loadDrainage, loadRoads, loadWater } from '../api/records'

export const recordPages = {
  roads: {
    title: 'Roads',
    note: 'Infrastructure inventory. These records are not road damage reports.',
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
    note: 'Observations from the Kerala Water Authority Internal Audit Report. They cover water supply projects and are not all confirmed leaks or repairs.',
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
    note: 'Mapped features, not verified drainage failures. © OpenStreetMap contributors.',
    load: loadDrainage,
    filter: { key: 'waterway', label: 'Waterway type' },
    columns: [
      ['name', 'Name'],
      ['waterway', 'Waterway type'],
      ['@id', 'OpenStreetMap ID'],
    ],
  },
}
