# UrbanMind API Contract

## 1. Purpose

This document defines the communication rules between the React frontend and Flask backend.

Both frontend and backend development must follow this contract during implementation and integration.

## 2. Application Configuration

- Frontend: React + Vite
- Backend: Python Flask
- Backend URL: `http://localhost:5000`
- Frontend URL: `http://localhost:5173`
- API prefix: `/api`
- Database: SQLite
- Study area: Kottayam district, Kerala

## 3. Existing Backend Endpoints

The following endpoints have been implemented.

### 3.1 Health Check

- Method: `GET`
- Endpoint: `/api/health`
- Purpose: Check backend and database availability.
- Status: Implemented. Verify the exact response against the running application.

Expected successful response:

```json
{
  "status": "success",
  "backend": "working",
  "database": "connected"
}
```

### 3.2 Location Management

#### Add Location

- Method: `POST`
- Endpoint: `/api/locations/`
- Status: Implemented and tested.

Request:

```json
{
  "area_name": "Vaikom",
  "address": "Main Road, Vaikom",
  "latitude": 9.75,
  "longitude": 76.40
}
```

Required field:
- `area_name`

Optional fields:
- `address`
- `latitude`
- `longitude`

Validation:
- Area name must be a non-empty string.
- Latitude must be between -90 and 90.
- Longitude must be between -180 and 180.
- Coordinates must be numeric when provided.

Successful response (HTTP 201):

```json
{
  "message": "Location added successfully",
  "location_id": 2
}
```

Invalid coordinate response (HTTP 400):

```json
{
  "error": "Latitude must be between -90 and 90"
}
```

#### Get All Locations

- Method: `GET`
- Endpoint: `/api/locations/`
- Status: Implemented and tested.

Example response:

```json
[
  {
    "id": 1,
    "area_name": "Vaikom",
    "address": "Main Road, Vaikom",
    "latitude": 9.75,
    "longitude": 76.4
  }
]
```

An empty database returns an empty array.

#### Get Location by ID

- Method: `GET`
- Endpoint: `/api/locations/<location_id>`
- Status: Implemented.

Successful response:

```json
{
  "id": 1,
  "area_name": "Vaikom",
  "address": "Main Road, Vaikom",
  "latitude": 9.75,
  "longitude": 76.4
}
```

If the location does not exist, HTTP 404:

```json
{
  "error": "Location not found"
}
```

#### Delete Location

- Method: `DELETE`
- Endpoint: `/api/locations/<location_id>`
- Status: Temporarily disabled.

Response (HTTP 403):

```json
{
  "error": "Location deletion is temporarily disabled until authentication is implemented."
}
```

Deletion will be enabled only after authentication and appropriate role-based access control are implemented.

## 4. Planned API Modules

The following endpoints are proposed. They are not yet implemented.

### 4.1 Dashboard Summary

- Method: `GET`
- Endpoint: `/api/dashboard/summary`
- Purpose: Provide actual infrastructure counts for the dashboard.

Proposed response:

```json
{
  "roads": 1591,
  "drainage_features": 122,
  "kwa_observations": 8
}
```

These numbers represent the currently collected source records. The API must calculate counts from the available datasets rather than hardcode them.

### 4.2 Road Infrastructure

- Method: `GET`
- Endpoint: `/api/infrastructure/roads`
- Purpose: Retrieve Kottayam road features for map display.

Proposed query parameters:

- `block_id`: Filter by block.
- `category`: Filter by road category.
- `limit`: Maximum number of records.
- `offset`: Number of records to skip.

Default limit: 200 records.

Response format: GeoJSON FeatureCollection using WGS84 coordinates (EPSG:4326).

The response should include road attributes such as road name, category, ownership and available identifiers.

### 4.3 Drainage Infrastructure

- Method: `GET`
- Endpoint: `/api/infrastructure/drainage`
- Purpose: Retrieve drainage features for map display.

Proposed query parameters:

- `limit`: Maximum number of records.
- `offset`: Number of records to skip.

Response format: GeoJSON FeatureCollection using WGS84 coordinates.

OpenStreetMap attribution must be displayed wherever its drainage data is used.

### 4.4 KWA Observations

- Method: `GET`
- Endpoint: `/api/observations/kwa`
- Purpose: Retrieve structured observations extracted from the KWA Internal Audit Report.

Proposed response:

```json
[
  {
    "observation_id": "KWA001",
    "location": "Mukkada",
    "infrastructure_type": "Water",
    "observation_type": "Incomplete construction",
    "description": "Observation details",
    "source_page": "14-15",
    "data_origin": "real_document"
  }
]
```

The API should preserve source document and page information so users can trace each observation to its original report.

### 4.5 KWA Observation by ID

- Method: `GET`
- Endpoint: `/api/observations/kwa/<observation_id>`
- Purpose: Retrieve an individual KWA observation with its source details.

### 4.6 Other Planned Modules

- User authentication and role management.
- Infrastructure asset management.
- Public incident reporting.
- Document upload (PDF and DOCX).
- NLP-based incident information extraction.
- Knowledge Graph search.
- Failure risk prediction.
- Maintenance recommendations.

Exact request and response formats for these modules will be documented before implementation.

## 5. Frontend Integration Rules

- Communicate with Flask through HTTP API requests.
- Use `http://localhost:5000` as the backend base URL during local development.
- Do not hardcode database records or present sample statistics as real data.
- Display loading, empty and error states when fetching data.
- Keep API calls separate from reusable UI components where practical.
- Use the agreed endpoint names and response structures.
- Display appropriate source attribution for external datasets.
- Do not assume planned endpoints are available until implemented and tested.

## 6. Backend Integration Rules

- Return JSON responses from API endpoints.
- Use appropriate HTTP status codes.
- Validate incoming data.
- Handle missing records and invalid requests.
- Keep database and dataset operations in the backend.
- Do not expose database credentials or sensitive information.
- Use pagination for large geographical datasets.
- Return simplified geographical data where appropriate to reduce frontend loading time.
- Preserve source information and data origin for collected records.

## 7. Current Development Status

### Implemented Backend APIs

The following APIs have been implemented and tested successfully:

**1. Health Check**
- `GET /api/health`
- Checks backend and database connectivity.

**2. Location Management**
- `POST /api/locations/` – Add a location.
- `GET /api/locations/` – Retrieve all locations.
- `GET /api/locations/<location_id>` – Retrieve a specific location.
- `DELETE /api/locations/<location_id>` – Temporarily disabled until authentication is implemented.
- Latitude and longitude validation implemented.

**3. Dashboard Summary**
- `GET /api/dashboard/summary`
- Retrieves actual dataset counts:
  - Roads: 1,591
  - Drainage features: 122
  - KWA observations: 8

**4. Road Infrastructure**
- `GET /api/infrastructure/roads/`
- Returns GeoJSON road features.
- Supports pagination using `limit` and `offset`.
- Supports filtering by road category and block ID.
- Tested MDR category filter: 129 matching records.
- Coordinate system: EPSG:4326.

**5. Drainage Infrastructure**
- `GET /api/infrastructure/drainage/`
- Returns GeoJSON drainage features from OpenStreetMap.
- Supports pagination using `limit` and `offset`.
- Verified 122 features.
- Coordinate system: EPSG:4326.
- Attribution: © OpenStreetMap contributors.

**6. KWA Observations**
- `GET /api/observations/kwa/`
- `GET /api/observations/kwa/<observation_id>`
- Supports pagination and filtering by location, category and infrastructure type.
- Preserves observation descriptions, project names, status, affected consumers and source document/page details.
- Verified 8 observations from the KWA Internal Audit Report.
- Data origin: `real_document`.


## Incident Management API

The Incident Management API allows users to report and retrieve infrastructure incidents related to roads, water pipelines and drainage systems in Kottayam district.

### 1. Register a New Incident

**Endpoint:** `POST /api/incidents/`

**Purpose:** Registers a new infrastructure incident in the UrbanMind database.

**Request Body:**

```json
{
  "infrastructure_type": "water_pipeline",
  "incident_type": "water_leakage",
  "description": "Water leakage reported near Vaikom town.",
  "location_id": 1,
  "incident_date": "2026-12-25"
}
```

**Supported Infrastructure Types:**
- `road`
- `water_pipeline`
- `drainage`

**Required Fields:**
- `infrastructure_type`
- `incident_type`
- `description`

**Optional Fields:**
- `location_id`
- `incident_date`

**Successful Response:** HTTP 201

```json
{
  "message": "Incident reported successfully",
  "incident_id": 1
}
```

### 2. Retrieve All Incidents

**Endpoint:** `GET /api/incidents/`

**Purpose:** Retrieves all registered infrastructure incidents, including their associated location details.

**Successful Response:** HTTP 200

Returns the total number of incidents and their details.

### 3. Filter Incidents by Infrastructure Type

**Endpoint:** `GET /api/incidents/?infrastructure_type=road`

**Purpose:** Retrieves incidents belonging to a specific infrastructure category.

**Supported Filters:**
- `road`
- `water_pipeline`
- `drainage`

### 4. Filter Incidents by Status

**Endpoint:** `GET /api/incidents/?status=pending`

**Purpose:** Retrieves incidents based on their current status.

**Supported Status Values:**
- `pending`
- `verified`
- `in_progress`
- `resolved`

### 5. Retrieve an Individual Incident

**Endpoint:** `GET /api/incidents/<incident_id>`

**Example:** `GET /api/incidents/1`

**Purpose:** Retrieves the details of a specific incident using its unique ID.

**Successful Response:** HTTP 200

Returns incident details, infrastructure type, description, date, status and associated location information.

### Input Validation

The API performs the following validations:

1. Checks whether the infrastructure type is supported.
2. Ensures that incident type and description are provided.
3. Validates the location ID when supplied.
4. Checks whether the referenced location exists.
5. Validates the incident date using the `YYYY-MM-DD` format.
6. Rejects invalid status and infrastructure type filters.

### Error Responses

| HTTP Status | Description |
|---|---|
| 400 | Invalid input or missing required information |
| 404 | Location or incident not found |
| 201 | Incident successfully registered |
| 200 | Incident data retrieved successfully |

**Database:** SQLite (`urbanmind.db`)

**Backend Framework:** Flask

**Testing:** Tested using PowerShell HTTP requests.

**Current Limitation:** User authentication, officer verification, infrastructure asset linking and incident update operations are not yet implemented.


### Current Development Status

Completed:
- Flask backend foundation.
- SQLite database and initial tables.
- Location Management API.
- Dashboard Summary API.
- Road Infrastructure API.
- Drainage Infrastructure API.
- KWA Observations API.
- API validation and testing.

Pending:
- Authentication and role-based access.
- Infrastructure asset management.
- Incident reporting and management.
- Document upload and NLP extraction.
- Knowledge Graph API integration.
- Failure prediction and risk analysis.
- Maintenance recommendations.
- Frontend integration and testing.

## 8. Important Data Limitations

- Road records represent infrastructure inventory, not confirmed road damage incidents.
- Drainage records represent mapped drainage features, not verified drainage failures.
- KWA audit observations describe project and infrastructure issues documented in an audit; they are not all confirmed leakage or repair incidents.
- Current datasets do not yet provide a complete historical failure and maintenance record.
- Failure prediction must be developed and evaluated using suitable historical data. Any sample or simulated records must be clearly identified.

## 9. Important Note

This document must be updated whenever an API is added, modified or removed.

Both frontend and backend development must follow the latest agreed API contract. Implemented endpoints must be tested before being marked as completed.