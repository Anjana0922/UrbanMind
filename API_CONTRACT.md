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

## 3. Implemented Backend Endpoints

The following endpoints have been implemented.

### 3.1 Health Check

- Method: `GET`
- Endpoint: `/api/health`
- Purpose: Check backend and database availability.
- Status: Implemented and tested.

### 3.2 Location Management

#### Add Location

- Method: `POST`
- Endpoint: `/api/locations/`
- Status: Implemented and tested.

**Request:**

```json
{
  "area_name": "Vaikom",
  "address": "Main Road, Vaikom",
  "latitude": 9.75,
  "longitude": 76.40
}
```

**Required field:**

- `area_name`

**Optional fields:**

- `address`
- `latitude`
- `longitude`

**Validation:**

- Area name must be a non-empty string.
- Latitude must be between -90 and 90.
- Longitude must be between -180 and 180.
- Coordinates must be numeric when provided.

**Successful response (HTTP 201):**

```json
{
  "message": "Location added successfully",
  "location_id": 2
}
```

#### Get All Locations

- Method: `GET`
- Endpoint: `/api/locations/`
- Status: Implemented and tested.

Returns all available locations.

An empty database returns an empty array.

#### Get Location by ID

- Method: `GET`
- Endpoint: `/api/locations/<location_id>`
- Status: Implemented.

Returns the details of a specific location.

If the location does not exist, HTTP 404 is returned.

#### Delete Location

- Method: `DELETE`
- Endpoint: `/api/locations/<location_id>`
- Status: Temporarily disabled.

**Response (HTTP 403):**

```json
{
  "error": "Location deletion is temporarily disabled until authentication is implemented."
}
```

Deletion will be enabled only after authentication and appropriate role-based access control are implemented.

### 3.3 Dashboard Summary

- Method: `GET`
- Endpoint: `/api/dashboard/summary`
- Purpose: Provide actual infrastructure counts for the dashboard.
- Status: Implemented and tested.

The API retrieves counts from the available datasets.

**Current dataset counts:**

- Roads: 1,591
- Drainage features: 122
- KWA observations: 8

These numbers represent collected source records, not confirmed infrastructure failures.

### 3.4 Road Infrastructure

- Method: `GET`
- Endpoint: `/api/infrastructure/roads/`
- Purpose: Retrieve Kottayam road features for map display.
- Status: Implemented and tested.

**Supported query parameters:**

- `block_id`: Filter by block.
- `category`: Filter by road category.
- `limit`: Maximum number of records.
- `offset`: Number of records to skip.

Response format: GeoJSON FeatureCollection using WGS84 coordinates (EPSG:4326).

The response includes available road attributes such as road name, category, ownership and identifiers.

The API supports pagination and filtering.

Verified MDR category filter: 129 matching records.

### 3.5 Drainage Infrastructure

- Method: `GET`
- Endpoint: `/api/infrastructure/drainage/`
- Purpose: Retrieve drainage features for map display.
- Status: Implemented and tested.

**Supported query parameters:**

- `limit`: Maximum number of records.
- `offset`: Number of records to skip.

Response format: GeoJSON FeatureCollection using WGS84 coordinates.

The dataset contains 122 drainage features collected from OpenStreetMap.

OpenStreetMap attribution must be displayed wherever its drainage data is used.

Attribution: © OpenStreetMap contributors.

### 3.6 KWA Observations

#### Get All KWA Observations

- Method: `GET`
- Endpoint: `/api/observations/kwa/`
- Purpose: Retrieve structured observations extracted from the KWA Internal Audit Report.
- Status: Implemented and tested.

The API supports pagination and filtering by:

- Location
- Category
- Infrastructure type

The response preserves observation descriptions, project names, status, affected consumers and source document/page details.

#### Get KWA Observation by ID

- Method: `GET`
- Endpoint: `/api/observations/kwa/<observation_id>`
- Purpose: Retrieve an individual KWA observation with its source details.
- Status: Implemented and tested.

The dataset contains eight observations extracted from the KWA Internal Audit Report.

Data origin: `real_document`.

These observations describe documented project and infrastructure issues. They should not all be treated as confirmed leakage or repair incidents.

## 4. Incident Management API

The Incident Management API allows users to register and retrieve infrastructure incidents related to roads, water pipelines and drainage systems in Kottayam district.

### 4.1 Register a New Incident

- Method: `POST`
- Endpoint: `/api/incidents/`
- Status: Implemented and tested.

**Purpose:**

Registers a new infrastructure incident in the UrbanMind database.

**Request Body – Using Location Name:**

```json
{
  "infrastructure_type": "water_pipeline",
  "incident_type": "water_leakage",
  "description": "Water leakage reported near Vaikom town.",
  "location_name": "Vaikom",
  "incident_date": "2026-12-29"
}
```

**Request Body – Using Existing Location ID:**

```json
{
  "infrastructure_type": "water_pipeline",
  "incident_type": "water_leakage",
  "description": "Water leakage reported near Vaikom town.",
  "location_id": 1,
  "incident_date": "2026-12-29"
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
- `location_name`
- `incident_date`

**Location Input Rules:**

1. Users can provide either `location_id` or `location_name`.
2. Both fields must not be provided in the same request.
3. When `location_id` is supplied, the API checks whether the location exists.
4. When `location_name` is supplied, the API trims leading and trailing whitespace.
5. Existing location names are matched without case sensitivity.
6. If multiple existing locations match, the lowest location ID is reused.
7. If no matching location exists, a new location is automatically created.
8. The resolved location ID is associated with the incident.
9. Empty or whitespace-only location names are rejected.
10. If neither location field is supplied, the incident can be registered without an associated location.

The location resolution and incident registration are handled within the same database transaction. If an error occurs during registration, the transaction is rolled back.

**Successful Response – HTTP 201:**

```json
{
  "message": "Incident reported successfully",
  "incident_id": 7,
  "location_id": 5,
  "location_created": true
}
```

Response fields:

- `message`: Confirmation of successful registration.
- `incident_id`: ID of the newly registered incident.
- `location_id`: Resolved location ID, or null if no location was provided.
- `location_created`: Boolean indicating whether a new location was created.

**Example – Existing Location Reused:**

```json
{
  "message": "Incident reported successfully",
  "incident_id": 9,
  "location_id": 5,
  "location_created": false
}
```

**Example – Both Location Fields Provided:**

HTTP 400:

```json
{
  "error": "Provide either location_id or location_name, not both"
}
```

**Example – Empty Location Name:**

HTTP 400:

```json
{
  "error": "Location name cannot be empty"
}
```

### 4.2 Retrieve All Incidents

- Method: `GET`
- Endpoint: `/api/incidents/`
- Status: Implemented and tested.

**Purpose:**

Retrieves all registered infrastructure incidents, including their associated location details.

Successful response: HTTP 200.

Returns the total number of incidents and their details.

### 4.3 Filter Incidents by Infrastructure Type

- Method: `GET`
- Endpoint: `/api/incidents/?infrastructure_type=road`
- Status: Implemented and tested.

**Purpose:**

Retrieves incidents belonging to a specific infrastructure category.

Supported filters:

- `road`
- `water_pipeline`
- `drainage`

### 4.4 Filter Incidents by Status

- Method: `GET`
- Endpoint: `/api/incidents/?status=pending`
- Status: Implemented and tested.

**Purpose:**

Retrieves incidents based on their current status.

Supported status values:

- `pending`
- `verified`
- `in_progress`
- `resolved`

### 4.5 Retrieve an Individual Incident

- Method: `GET`
- Endpoint: `/api/incidents/<incident_id>`
- Example: `GET /api/incidents/1`
- Status: Implemented and tested.

**Purpose:**

Retrieves the details of a specific incident using its unique ID.

Returns incident details, infrastructure type, description, date, status and associated location information.

### 4.6 Update Incident Status

- Method: `PUT`
- Endpoint: `/api/incidents/<incident_id>/status`
- Status: Implemented and tested.

**Purpose:**

Updates the current status of an existing infrastructure incident.

**Request Body:**

```json
{
  "status": "verified"
}
```

Supported status values:

- `pending`
- `verified`
- `in_progress`
- `resolved`

**Validation:**

- Checks whether the incident exists.
- Validates the supplied status.
- Rejects unsupported status values.

Successful response: HTTP 200.

The API returns a confirmation message when the status is updated successfully.

### 4.7 Incident Input Validation

The Incident Management API performs the following validations:

1. Checks whether the infrastructure type is supported.
2. Ensures that incident type and description are provided.
3. Validates the location ID when supplied.
4. Checks whether the referenced location exists.
5. Validates the location name when supplied.
6. Rejects requests containing both `location_id` and `location_name`.
7. Validates the incident date using the `YYYY-MM-DD` format.
8. Rejects invalid status and infrastructure type filters.
9. Checks whether the incident exists before updating its status.
10. Rejects unsupported incident status values.

### 4.8 Incident HTTP Response Codes

| HTTP Status | Description |
|---|---|
| 400 | Invalid input or missing required information |
| 404 | Location or incident not found |
| 201 | Incident successfully registered |
| 200 | Incident data retrieved or updated successfully |

**Database:** SQLite (`urbanmind.db`)

**Backend Framework:** Flask

**Testing:** Tested using Postman, including location matching, automatic location creation, duplicate prevention, invalid input handling and existing location ID compatibility.

**Current Limitations:**

- User authentication and officer verification are pending.
- Infrastructure asset linking is pending.
- Incident status updates are implemented.
- Incident status is not automatically changed when a repair is recorded.

## 5. Repair and Maintenance API

The Repair Management API records maintenance activities associated with infrastructure incidents.

It allows repair information to be stored and retrieved along with the corresponding incident details.

### 5.1 Record a Repair

- Method: `POST`
- Endpoint: `/api/repairs/`
- Status: Implemented and tested.

**Purpose:**

Records repair details for an existing incident.

**Request Body:**

```json
{
  "incident_id": 1,
  "description": "Damaged pipeline section repaired and leakage stopped.",
  "repair_date": "2026-12-25",
  "maintenance_cost": 2500
}
```

**Required Fields:**

- `incident_id`
- `description`

**Optional Fields:**

- `repair_date`
- `maintenance_cost`

**Successful Response:** HTTP 201.

Returns a success message, repair ID and associated incident ID.

### 5.2 Retrieve All Repairs

- Method: `GET`
- Endpoint: `/api/repairs/`
- Status: Implemented and tested.

**Purpose:**

Retrieves all recorded repair activities along with their associated incident details.

The response includes:

- Repair ID
- Incident ID
- Repair date
- Repair description
- Maintenance cost
- Infrastructure type
- Incident type
- Original incident description

### 5.3 Filter Repairs by Incident ID

- Method: `GET`
- Endpoint: `/api/repairs/?incident_id=1`
- Status: Implemented and tested.

**Purpose:**

Retrieves repair records associated with a particular incident.

The API validates the supplied incident ID and returns the matching repair records.

### 5.4 Retrieve an Individual Repair

- Method: `GET`
- Endpoint: `/api/repairs/<repair_id>`
- Example: `GET /api/repairs/1`
- Status: Implemented and tested.

**Purpose:**

Retrieves a specific repair record along with its associated incident details.

### 5.5 Repair Input Validation

The Repair Management API performs the following validations:

1. Validates the incident ID.
2. Checks whether the referenced incident exists.
3. Requires a non-empty repair description.
4. Validates the repair date using the `YYYY-MM-DD` format.
5. Rejects non-numeric maintenance costs.
6. Rejects negative maintenance costs.

### 5.6 Repair Error Responses

| HTTP Status | Description |
|---|---|
| 400 | Invalid input or missing required information |
| 404 | Referenced incident or repair record not found |
| 201 | Repair successfully recorded |
| 200 | Repair data retrieved successfully |

**Database:** SQLite (`urbanmind.db`)

**Backend Framework:** Flask

**Testing:** Tested using API requests.

**Current Limitations:**

- User authentication and identification of the person performing the repair are pending.
- Automatic incident status updates after repair are not implemented.
- Historical repair records are currently limited to the records entered into the system.

## 6. Planned API Modules

The following modules are planned for future implementation.

### 6.1 User Authentication and Role Management

- User registration and login.
- Role-based access for public users, data-entry officers, engineers and administrators.
- Authentication and authorization for protected operations.

### 6.2 Infrastructure Asset Management

- Register infrastructure assets.
- Associate assets with geographical locations.
- Maintain asset details for roads, water pipelines and drainage systems.

### 6.3 Document Upload and NLP Extraction

- Upload PDF and DOCX documents.
- Extract infrastructure incident and maintenance information.
- Identify incident type, location, date, affected infrastructure and repair details.
- Allow extracted information to be reviewed and validated before saving.

### 6.4 Knowledge Graph Integration

- Connect locations, infrastructure assets, incidents and repairs.
- Search related infrastructure history.
- Identify relationships between recurring incidents and maintenance activities.

### 6.5 Historical Failure Analysis

- Analyse recorded incidents and repair history.
- Identify recurring problems and frequently affected locations.
- Examine maintenance patterns and incident frequency.

### 6.6 Failure Risk Prediction

- Develop machine learning models using suitable historical infrastructure data.
- Estimate potential infrastructure failure risks.
- Evaluate model performance using appropriate testing methods.

### 6.7 Maintenance Recommendations

- Identify infrastructure locations that may require inspection.
- Generate recommendations based on incident history, repairs and predicted risks.
- Provide understandable reasons for suggested maintenance actions.

## 7. Frontend Integration Rules

- Communicate with Flask through HTTP API requests.
- Use `http://localhost:5000` as the backend base URL during local development.
- Do not hardcode database records or present sample statistics as real data.
- Display loading, empty and error states when fetching data.
- Keep API calls separate from reusable UI components where practical.
- Use the agreed endpoint names and response structures.
- Display appropriate source attribution for external datasets.
- Do not assume planned endpoints are available until implemented and tested.
- Use `location_name` for the new incident location text-input workflow.
- Do not send both `location_name` and `location_id` in the same incident registration request.

## 8. Backend Integration Rules

- Return JSON responses from API endpoints.
- Use appropriate HTTP status codes.
- Validate incoming data.
- Handle missing records and invalid requests.
- Keep database and dataset operations in the backend.
- Do not expose database credentials or sensitive information.
- Use pagination for large geographical datasets.
- Return simplified geographical data where appropriate to reduce frontend loading time.
- Preserve source information and data origin for collected records.
- Verify database relationships before inserting associated records.
- Use database transactions when multiple related records must be inserted together.

## 9. Current Development Status

### 9.1 Implemented Backend APIs

The following APIs have been implemented and tested:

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
- Verified MDR category filter: 129 matching records.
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
- Verified eight observations from the KWA Internal Audit Report.
- Data origin: `real_document`.

**7. Incident Management**

- `POST /api/incidents/` – Register a new incident.
- `GET /api/incidents/` – Retrieve all incidents.
- `GET /api/incidents/?infrastructure_type=road` – Filter by infrastructure type.
- `GET /api/incidents/?status=pending` – Filter by status.
- `GET /api/incidents/<incident_id>` – Retrieve an individual incident.
- `PUT /api/incidents/<incident_id>/status` – Update incident status.
- Supports roads, water pipelines and drainage.
- Supports automatic location matching and creation through `location_name`.
- Maintains backward compatibility with `location_id`.
- Includes input validation and database record checks.
- Tested using Postman.

**8. Repair and Maintenance Management**

- `POST /api/repairs/` – Record a repair.
- `GET /api/repairs/` – Retrieve all repairs.
- `GET /api/repairs/?incident_id=1` – Retrieve repairs for a specific incident.
- `GET /api/repairs/<repair_id>` – Retrieve an individual repair.
- Links repair records to their corresponding incidents.
- Includes input validation and incident existence checks.

### 9.2 Completed Project Foundations

- Flask backend foundation.
- SQLite database and initial tables.
- Location Management API.
- Dashboard Summary API.
- Road Infrastructure API.
- Drainage Infrastructure API.
- KWA Observations API.
- Incident Management API.
- Automatic location matching and creation during incident registration.
- Incident status update functionality.
- Repair and Maintenance API.
- Initial geographical datasets for Kottayam.
- Initial Knowledge Graph construction.
- React frontend dashboard and infrastructure pages.
- Interactive map displaying road and drainage features.
- React Incident Management page with incident registration and listing.
- Frontend incident filtering, refresh and form validation.

### 9.3 Pending Development

- User authentication and role-based access.
- Infrastructure asset management and linking.
- Document upload and NLP extraction.
- Knowledge Graph API integration and exploration.
- Historical incident and repair analysis.
- Failure risk prediction.
- Explainable maintenance recommendations.
- Frontend repair and maintenance management.
- Further frontend UI/UX improvements and integration testing.
- Further end-to-end system testing.

## 10. Important Data Limitations

- Road records represent infrastructure inventory, not confirmed road damage incidents.
- Drainage records represent mapped drainage features, not verified drainage failures.
- KWA audit observations describe project and infrastructure issues documented in an audit; they are not all confirmed leakage or repair incidents.
- Current datasets do not yet provide a complete historical failure and maintenance record.
- The current incident and repair records entered for API testing must not be treated as verified historical evidence.
- Failure prediction must be developed and evaluated using suitable historical data.
- Any sample or simulated records must be clearly identified.
- Model performance must be evaluated before presenting predictions as reliable.

## 11. Important Note

This document must be updated whenever an API is added, modified or removed.

Both frontend and backend development must follow the latest agreed API contract.

Implemented endpoints must be tested before being marked as completed.