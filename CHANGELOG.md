
# UrbanMind Changelog

This file records important project changes.

## 21 December 2026
- Created initial project coordination plan.
- Divided development responsibilities between Claude and ChatGPT.
- Selected proposed lightweight technology stack.
- Established documentation and Git workflow.

## Future Updates
Record completed features, changed technologies,
API changes, database changes and important fixes here.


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