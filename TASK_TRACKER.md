

# UrbanMind – Task Tracker

**Project Title:** UrbanMind: An Intelligent Infrastructure Memory and Failure Prediction System

**Study Area:** Kottayam District, Kerala, India

**Technology Stack:** React, Vite, Python Flask, SQLite, NetworkX, Pandas, NumPy and Scikit-learn.

**Last Updated:** 25 December 2026

---

## 1. Project Planning and Environment Setup

| Task | Status |
|---|---|
| Analyse project requirements and objectives | Completed |
| Identify major system modules | Completed |
| Plan the system architecture and workflow | Completed |
| Select the development technologies | Completed |
| Create Python virtual environment | Completed |
| Install required Python libraries | Completed |
| Create React frontend using Vite | Completed |
| Set up Flask backend | Completed |
| Configure frontend-backend communication using CORS | Completed |
| Create GitHub repository | Completed |

## 2. Database and Backend Foundation

| Task | Status |
|---|---|
| Configure SQLite database | Completed |
| Create database connection module | Completed |
| Create users table | Completed |
| Create locations table | Completed |
| Create infrastructure assets table | Completed |
| Create incidents table | Completed |
| Create repairs table | Completed |
| Implement database initialization | Completed |
| Implement database migration for incident infrastructure type | Completed |
| Implement backend health-check endpoint | Completed |

## 3. Dataset Collection and Processing

### 3.1 Road Infrastructure

| Task | Status |
|---|---|
| Identify and download Kerala road dataset | Completed |
| Obtain Kottayam district boundary | Completed |
| Extract road records within Kottayam boundary | Completed |
| Verify extracted geographical records | Completed |
| Analyse road categories and ownership | Completed |
| Check duplicate road identifiers | Completed |

**Current dataset:** 1,591 road features.

### 3.2 Drainage Infrastructure

| Task | Status |
|---|---|
| Explore available drainage data sources | Completed |
| Collect Kottayam drainage features from OpenStreetMap | Completed |
| Save drainage data in GeoJSON format | Completed |
| Verify drainage features and coordinates | Completed |
| Record OpenStreetMap attribution requirements | Completed |

**Current dataset:** 122 drainage features.

### 3.3 Water Infrastructure and KWA Records

| Task | Status |
|---|---|
| Explore Kerala Water Authority data portals | Completed |
| Examine available KWA project and audit information | Completed |
| Inspect KWA Internal Audit Report for Kottayam | Completed |
| Extract relevant infrastructure observations | Completed |
| Prepare structured KWA observation dataset | Completed |
| Verify observation IDs and source references | Completed |
| Obtain detailed historical water pipeline failure and repair records | Pending |

**Current dataset:** 8 structured KWA audit observations.

**Data limitation:** KWA audit observations describe documented infrastructure and project issues. They are not all confirmed water leakage incidents.

## 4. Knowledge Graph Development

| Task | Status |
|---|---|
| Study Knowledge Graph structure and relationships | Completed |
| Develop initial KWA Knowledge Graph using NetworkX | Completed |
| Create location, project, infrastructure and observation nodes | Completed |
| Establish relationships between graph entities | Completed |
| Implement location-based graph querying | Completed |
| Integrate Kottayam road features | Completed |
| Integrate Kottayam drainage features | Completed |
| Verify integrated infrastructure graph | Completed |
| Integrate incident and repair records into the Knowledge Graph | Pending |
| Develop Knowledge Graph API for frontend access | Pending |
| Implement advanced relationship-based queries | Pending |

**Current integrated graph:**

- Total nodes: 1,744
- Total relationships: 1,753
- Road features: 1,591
- Drainage features: 122
- KWA audit observations: 8

## 5. Backend API Development

### 5.1 Location Management API

| Task | Status |
|---|---|
| Add location endpoint | Completed |
| Retrieve all locations | Completed |
| Retrieve location by ID | Completed |
| Validate location names | Completed |
| Validate latitude and longitude | Completed |
| Implement location deletion restriction until authentication | Completed |

### 5.2 Dashboard Summary API

| Task | Status |
|---|---|
| Develop dashboard summary endpoint | Completed |
| Retrieve actual road dataset count | Completed |
| Retrieve actual drainage dataset count | Completed |
| Retrieve actual KWA observation count | Completed |

### 5.3 Road Infrastructure API

| Task | Status |
|---|---|
| Develop road infrastructure endpoint | Completed |
| Return road features in GeoJSON format | Completed |
| Implement pagination | Completed |
| Implement road category filtering | Completed |
| Implement block ID filtering | Completed |
| Verify road records and filtering | Completed |

### 5.4 Drainage Infrastructure API

| Task | Status |
|---|---|
| Develop drainage infrastructure endpoint | Completed |
| Return drainage features in GeoJSON format | Completed |
| Implement pagination | Completed |
| Verify drainage records | Completed |

### 5.5 KWA Observations API

| Task | Status |
|---|---|
| Develop endpoint to retrieve KWA observations | Completed |
| Develop endpoint to retrieve an individual observation | Completed |
| Implement pagination | Completed |
| Implement location filtering | Completed |
| Implement category filtering | Completed |
| Implement infrastructure type filtering | Completed |
| Preserve source document and page information | Completed |

### 5.6 Incident Management API

| Task | Status |
|---|---|
| Add infrastructure type to incidents table | Completed |
| Develop incident registration endpoint | Completed |
| Develop endpoint to retrieve all incidents | Completed |
| Develop endpoint to retrieve an individual incident | Completed |
| Implement infrastructure type filtering | Completed |
| Implement incident status filtering | Completed |
| Implement incident status update endpoint | Completed |
| Validate incident details and required fields | Completed |
| Validate location references | Completed |
| Validate incident dates | Completed |
| Validate incident status values | Completed |
| Test incident registration and retrieval | Completed |
| Test incident status updates | Completed |

### 5.7 Repair and Maintenance API

| Task | Status |
|---|---|
| Develop repair registration endpoint | Completed |
| Develop endpoint to retrieve all repairs | Completed |
| Develop endpoint to retrieve repairs by incident ID | Completed |
| Develop endpoint to retrieve an individual repair | Completed |
| Validate incident references | Completed |
| Validate repair descriptions | Completed |
| Validate repair dates | Completed |
| Validate maintenance costs | Completed |
| Test repair registration | Completed |
| Test retrieval of all repairs | Completed |
| Test filtering repairs by incident ID | Completed |
| Test retrieval of an individual repair | Completed |
| Implement automatic incident status update after repair | Pending |

**Current limitation:** Repair records are linked to incidents, but recording a repair does not automatically change the incident status.

## 6. Frontend Development

| Task | Status |
|---|---|
| Set up React and Vite frontend | Completed |
| Implement main application layout and navigation | Completed |
| Connect frontend to Flask backend | Completed |
| Display backend connection status | Completed |
| Implement dashboard with actual dataset counts | Completed |
| Develop Roads page | Completed |
| Develop Water Pipelines page | Completed |
| Develop Drainage page | Completed |
| Implement road search and filtering interface | Completed |
| Implement infrastructure pagination | Completed |
| Develop interactive Kottayam map | Completed |
| Display road features on the map | Completed |
| Display drainage features on the map | Completed |
| Implement map popups and layer controls | Completed |
| Develop Locations page | Completed |
| Implement incident management frontend | Pending |
| Implement repair management frontend | Pending |
| Display Knowledge Graph information | Pending |
| Display failure risk predictions | Pending |
| Display maintenance recommendations | Pending |

## 7. NLP and Document Processing

| Task | Status |
|---|---|
| Identify suitable document processing approach | Pending |
| Implement PDF document upload | Pending |
| Implement DOCX document upload | Pending |
| Extract text from uploaded documents | Pending |
| Identify infrastructure incident information using NLP | Pending |
| Extract location, date and incident type | Pending |
| Extract repair and maintenance information | Pending |
| Validate extracted information | Pending |
| Store verified extracted records in SQLite | Pending |

## 8. Historical Analysis and Machine Learning

| Task | Status |
|---|---|
| Collect suitable historical incident records | Pending |
| Collect verified maintenance and repair history | Pending |
| Prepare structured historical dataset | Pending |
| Analyse incident frequency | Pending |
| Identify recurring infrastructure problems | Pending |
| Analyse repair frequency and maintenance patterns | Pending |
| Prepare features for machine learning | Pending |
| Develop failure risk prediction model | Pending |
| Train and test the model | Pending |
| Evaluate model performance | Pending |
| Generate explainable risk results | Pending |

## 9. Maintenance Recommendations

| Task | Status |
|---|---|
| Identify factors affecting maintenance requirements | Pending |
| Develop inspection priority logic | Pending |
| Generate recommendations from incident history | Pending |
| Incorporate failure risk results | Pending |
| Provide explanations for recommendations | Pending |
| Display recommendations on dashboard | Pending |

## 10. Testing and Integration

| Task | Status |
|---|---|
| Test backend health and database connection | Completed |
| Test location API | Completed |
| Test dashboard API | Completed |
| Test road API | Completed |
| Test drainage API | Completed |
| Test KWA observations API | Completed |
| Test incident registration and retrieval | Completed |
| Test incident status updates | Completed |
| Test repair registration and retrieval | Completed |
| Test frontend dashboard integration | Completed |
| Test interactive map | Completed |
| Test complete incident-to-repair workflow | Pending |
| Test NLP and document processing | Pending |
| Test Knowledge Graph integration | Pending |
| Test machine learning workflow | Pending |
| Perform complete system testing | Pending |

## 11. Documentation and Version Control

| Task | Status |
|---|---|
| Create project guide | Completed |
| Create API contract | Completed |
| Maintain task tracker | Completed |
| Maintain project changelog | Completed |
| Create GitHub repository | Completed |
| Commit initial backend and project changes | Completed |
| Commit incident and repair management updates | Pending |
| Maintain meaningful Git commits | Ongoing |
| Prepare final technical documentation | Pending |
| Prepare project report | Pending |

---

## 12. Current Development Summary – 25 December 2026

### Completed Work

- Initial project planning and development environment setup.
- SQLite database and Flask backend foundation.
- Collection and processing of Kottayam road and drainage datasets.
- Extraction and structuring of KWA audit observations.
- Initial Knowledge Graph construction and verification.
- Location, dashboard, road, drainage and KWA APIs.
- React dashboard, infrastructure pages and interactive map.
- Incident registration, retrieval, filtering and status update APIs.
- Repair registration and retrieval APIs.
- Initial API testing using PowerShell.

### Current Development Focus

The project is moving from infrastructure inventory and basic data management towards maintaining an incident and repair history.

### Major Remaining Work

1. NLP-based document processing.
2. Integration of incidents and repairs with the Knowledge Graph.
3. Historical failure analysis.
4. Machine learning-based failure risk prediction.
5. Explainable maintenance recommendations.
6. Frontend integration of incident and repair management.
7. Complete system testing and documentation.

**Important:** The existing inventory records and test incident/repair records are not sufficient to claim that failure prediction has been implemented or validated.

