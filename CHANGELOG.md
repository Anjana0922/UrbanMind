
# UrbanMind Changelog

This file records important project changes.

## 21 December 2026
- Created initial project coordination plan.
- Divided development responsibilities between Claude and ChatGPT.
- Selected proposed lightweight technology stack.
- Established documentation and Git workflow.

## 23 December 2026

### Road Dataset Processing
- Extracted 1,591 road records within the Kottayam district boundary.
- Verified the extracted road geometries and preserved source attributes.
- Analysed road categories, ownership and block-wise distribution.
- Identified duplicate source road IDs and corrected the graph integration approach to preserve every road record.

### Drainage Dataset Collection
- Explored the Kerala LRIS drainage mapping portal.
- Collected 122 drainage features for Kottayam using OpenStreetMap.
- Exported and verified the drainage GeoJSON dataset.

### Water Infrastructure Data Collection
- Explored Kerala Water Authority Geo-O&M and JJM portals.
- Examined the KWA Project Division Kottayam Internal Audit Report.
- Extracted eight infrastructure audit observations.
- Created and verified a structured KWA observations dataset.
- Categorised observations based on their reported infrastructure issues.

### Knowledge Graph Development
- Implemented the initial KWA Knowledge Graph using NetworkX.
- Created location-based graph search functionality.
- Tested retrieval of the Mukkada infrastructure observation.
- Integrated Kottayam road and drainage records into the infrastructure graph.
- Verified the integrated graph containing 1,744 nodes and 1,753 relationships.

### Current Development Status
- Initial database and backend implementation completed.
- Initial geographical datasets collected and processed.
- Basic Knowledge Graph implementation completed.
- React + Vite frontend project initialized; dashboard development pending.
- Additional genuine incident and maintenance datasets still required.

## Future Updates
Record completed features, changed technologies, API changes, database changes and important fixes here.


## 22 December 2026

### Database and Backend
- Created the initial SQLite database structure.
- Implemented Users, Locations, Infrastructure Assets, Incidents and Repairs tables.
- Integrated database initialisation with the Flask backend.
- Implemented and tested the Location Management API.

### Dataset Collection and Inspection
- Downloaded the Kerala road network shapefile.
- Inspected 34,766 road records and their attributes.
- Downloaded the Kerala district boundary GeoJSON.
- Identified the Kottayam administrative boundary.
- Verified the coordinate systems of both datasets.
- Prepared Python scripts for road and boundary inspection.