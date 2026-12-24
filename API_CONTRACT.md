# UrbanMind API Contract

## 1. Purpose
This document defines the communication rules between the React frontend and Flask backend.

Both developers must follow this contract when implementing and integrating features.

## 2. Application Configuration

- Frontend: React + Vite
- Backend: Python Flask
- Backend URL: http://localhost:5000
- Frontend URL: http://localhost:5173
- API prefix: /api
- Database: SQLite

## 3. Existing Backend Endpoints

### Health Check
- Method: GET
- Endpoint: `/api/health`
- Purpose: Check backend and database availability.

### Location Management

**Add Location**
- Method: POST
- Endpoint: `/api/locations/`
- Required field: `area_name`
- Optional fields: `address`, `latitude`, `longitude`

**Get All Locations**
- Method: GET
- Endpoint: `/api/locations/`

**Get Location by ID**
- Method: GET
- Endpoint: `/api/locations/<location_id>`

**Delete Location**
- Method: DELETE
- Endpoint: `/api/locations/<location_id>`

## 4. Planned API Modules

The following endpoints are proposed, not yet implemented. Confirm their request and response formats before development.

- User authentication
- Infrastructure asset management
- Incident reporting
- Document upload
- Incident information extraction
- Knowledge Graph search
- Failure risk prediction
- Maintenance recommendations
- Dashboard statistics

## 5. Frontend Integration Rules

- Frontend must communicate with Flask through HTTP API requests.
- Use `http://localhost:5000` as the backend base URL during local development.
- Do not hardcode database records or pretend sample statistics are real.
- Display loading and error states when fetching data.
- Keep API calls separate from reusable UI components where practical.
- Do not change existing endpoint names without coordination.

## 6. Backend Integration Rules

- Return JSON responses from API endpoints.
- Use appropriate HTTP status codes.
- Validate incoming data.
- Handle missing records and invalid requests.
- Keep database operations in the backend.
- Do not expose database credentials or sensitive information.

## 7. Current Development Status

- Flask backend initialized.
- SQLite database initialized.
- Location Management API implemented and tested.
- Health-check endpoint implemented and tested.
- Frontend API integration pending.

## 8. Important Note

This document must be updated whenever an API is added, modified or removed.

Both frontend and backend development must follow the latest agreed API contract.