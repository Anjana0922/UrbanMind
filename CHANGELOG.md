# UrbanMind – Changelog

All notable development changes to the UrbanMind project are recorded in this file.

The format follows a date-based development history.

---

## [26 December 2026] – Incident Management Frontend

### Added

- Created the frontend API module for incident management.
- Developed the Incident Management page.
- Integrated the incident registration form with the Flask backend.
- Added infrastructure type selection for road, water pipeline and drainage incidents.
- Integrated the existing location list into the incident registration form.
- Added incident date and description fields.
- Implemented incident listing with infrastructure type and status information.
- Added filtering by infrastructure type.
- Added filtering by incident status.
- Implemented incident list refresh functionality.
- Integrated the Incident Management page into the main application navigation.

### Validation and User Interaction

- Implemented required-field validation.
- Added form submission handling and saving indicators.
- Added success and error messages.
- Implemented incident list refresh after successful registration.

### Testing

- Tested the Incident Management page.
- Verified that existing incident records were displayed correctly.
- Tested incident registration through the frontend.
- Verified successful storage of a new test road damage incident.
- Tested infrastructure and status filters.
- Verified required-field validation.
- Confirmed that newly registered incidents appeared in the incident list.

### Documentation and Version Control

- Committed frontend changes using the commit message `Add Incident Management frontend`.
- Pushed the completed changes to the GitHub repository.

---

## [25 December 2026] – Incident and Repair Management APIs

### Added

- Added `infrastructure_type` field to the incidents table through a database migration.
- Developed Incident Management API.
- Implemented incident registration.
- Implemented retrieval of all incidents.
- Implemented retrieval of an individual incident.
- Added filtering by infrastructure type.
- Added filtering by incident status.
- Implemented incident status update functionality.
- Developed Repair and Maintenance API.
- Implemented repair registration linked to existing incidents.
- Implemented retrieval of all repair records.
- Implemented filtering of repairs by incident ID.
- Implemented retrieval of individual repair records.
- Registered the Repair API blueprint in the Flask application.

### Validation

- Added validation for supported infrastructure types.
- Added validation for incident descriptions and required fields.
- Added location existence checks.
- Added incident date validation.
- Added incident status validation.
- Added repair incident ID validation.
- Added repair description validation.
- Added repair date validation.
- Added maintenance cost validation, including rejection of negative values.

### Testing

- Tested incident registration.
- Tested incident retrieval and filtering.
- Tested individual incident retrieval.
- Tested incident status updates.
- Verified rejection of unsupported incident status values.
- Tested repair registration.
- Tested retrieval of all repair records.
- Tested filtering repairs by incident ID.
- Tested retrieval of an individual repair.
- Verified that repair responses include their associated incident details.

### Documentation

- Updated API contract to include Incident Management and Repair Management endpoints.
- Updated task tracker to reflect the current development status.
- Updated project changelog.

### Current Limitations

- User authentication and role-based access are not yet implemented.
- Infrastructure asset linking is pending.
- Recording a repair does not automatically update incident status.
- NLP-based document extraction and machine learning-based failure prediction are pending.

---

## [24 December 2026] – Backend Infrastructure APIs and Frontend Integration

### Added

- Improved Location Management API with input and coordinate validation.
- Developed Dashboard Summary API using actual infrastructure dataset counts.
- Developed Road Infrastructure API.
- Added GeoJSON output for road features.
- Implemented road pagination and filtering.
- Developed Drainage Infrastructure API.
- Added GeoJSON output for drainage features.
- Implemented drainage pagination.
- Developed KWA Observations API.
- Added filtering and pagination for KWA observations.
- Integrated frontend dashboard with backend APIs.
- Displayed actual road, drainage and KWA observation counts on the dashboard.
- Integrated road and drainage features into the interactive Kottayam map.
- Added map popups and layer visibility controls.
- Developed infrastructure listing pages.

### Testing

- Tested location input validation.
- Tested dashboard dataset counts.
- Tested road and drainage API responses.
- Tested KWA observation retrieval and filtering.
- Verified frontend backend connectivity.
- Tested the interactive map and its road and drainage popups.
- Tested road-name search.

### Documentation

- Updated API contract.
- Updated task tracker.
- Updated project changelog.
- Committed and synchronised the completed changes with GitHub.

---

## [23 December 2026] – Dataset Processing and Knowledge Graph Development

### Added

- Downloaded and examined the Kerala road network dataset.
- Obtained the Kottayam district boundary.
- Extracted 1,591 road features within the Kottayam district boundary.
- Verified the extracted road dataset.
- Analysed road categories and ownership.
- Collected 122 drainage features from OpenStreetMap.
- Saved and verified drainage features in GeoJSON format.
- Examined Kerala Water Authority data sources.
- Inspected the KWA Internal Audit Report for Kottayam.
- Extracted eight infrastructure and project observations from the audit report.
- Created a structured KWA observations dataset.
- Developed an initial Knowledge Graph using NetworkX.
- Created nodes representing locations, projects, infrastructure types, audit observations and source documents.
- Implemented relationships between Knowledge Graph entities.
- Developed location-based Knowledge Graph querying.
- Integrated road and drainage features into the infrastructure graph.
- Verified the integrated graph.

### Dataset Verification

- Road features: 1,591.
- Drainage features: 122.
- KWA audit observations: 8.
- Integrated Knowledge Graph nodes: 1,744.
- Integrated Knowledge Graph relationships: 1,753.

### Documentation

- Updated project guide.
- Updated task tracker.
- Updated project changelog.

---

## [22 December 2026] – Database and Location Management

### Added

- Created the SQLite database structure.
- Developed the database connection module.
- Created initial database tables for users, locations, infrastructure assets, incidents and repairs.
- Implemented database initialization.
- Integrated SQLite with the Flask application.
- Developed the initial Location Management API.
- Implemented location registration.
- Implemented retrieval of all locations.
- Implemented retrieval of an individual location.
- Added location deletion endpoint with temporary access restriction.
- Tested the backend health-check endpoint and database connectivity.

---

## [21 December 2026] – Development Environment and Project Foundation

### Added

- Prepared the development environment.
- Created a Python virtual environment.
- Installed the required backend libraries.
- Created the React frontend using Vite.
- Installed frontend dependencies.
- Created the backend directory structure.
- Developed the initial Flask application.
- Configured CORS for frontend-backend communication.
- Implemented basic backend routes and health-check functionality.
- Tested frontend and backend server startup.
- Created the GitHub repository for version control.

---

## [20 December 2026] – Initial Planning

### Added

- Started project requirement analysis.
- Discussed the overall UrbanMind concept and objectives.
- Identified the major system modules and functionalities.
- Discussed the proposed technologies and development approach.
- Planned the initial development workflow.

---

## Current Project Status – 29 December 2026

### Completed Foundations

- Project planning and environment setup.
- SQLite database and Flask backend foundation.
- Kottayam road and drainage dataset processing.
- KWA audit observation structuring.
- Initial Knowledge Graph construction.
- Infrastructure and dashboard APIs.
- React dashboard and interactive map.
- Incident Management API and frontend.
- Incident registration, retrieval, filtering and status update functionality.
- Repair and Maintenance API.
- Initial frontend-backend integration and testing.

### Pending Development

- User authentication and role management.
- Infrastructure asset management.
- Automatic location lookup and creation during incident registration.
- Frontend UI/UX improvements.
- Repair management frontend.
- NLP-based PDF and DOCX document processing.
- Incident and repair integration with the Knowledge Graph.
- Historical infrastructure failure analysis.
- Machine learning-based failure risk prediction.
- Explainable maintenance recommendations.
- Complete system testing and final documentation.