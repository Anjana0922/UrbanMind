
# UrbanMind Project Guide

## 1. Project Title
UrbanMind: An Intelligent Infrastructure Memory and Failure Prediction System

## 2. Project Overview
UrbanMind is a web-based infrastructure monitoring and failure prediction system. It collects infrastructure incident information from public reports, maintenance records, uploaded documents and photographs.

Natural Language Processing extracts useful information from documents. A Knowledge Graph connects infrastructure assets, locations, incidents and repairs. Machine Learning analyses historical information to estimate future infrastructure failure risks.

The system provides incident history, risk predictions and maintenance recommendations through a dashboard.

## 3. Main Problem
Infrastructure information is often scattered across complaints, reports and maintenance records. This makes it difficult to identify repeated failures, understand previous repairs and plan preventive maintenance.

## 4. User Roles
1. Public User – Reports infrastructure problems and uploads photographs.
2. Data Entry Officer – Enters infrastructure details, reviews reports and manages incident records.
3. Engineer / Maintenance Authority – Analyses incidents, failure risks and maintenance recommendations.
4. Administrator – Manages users and application settings.

## 5. Main Modules
1. User Authentication and Role Management
2. Infrastructure Asset Management
3. Public Incident Reporting
4. Document and Photograph Upload
5. NLP-Based Information Extraction
6. Incident Verification and Structured Storage
7. Knowledge Graph Construction
8. Historical Incident Analysis
9. ML-Based Failure Risk Prediction
10. Maintenance Recommendation System
11. Dashboard and Map Visualisation

## 6. Proposed Technology Stack
Frontend: React + Vite
Backend: Python Flask
Database: SQLite initially
NLP: Python and lightweight NLP libraries
Knowledge Graph: NetworkX
Machine Learning: Scikit-learn
Data Processing: Pandas
Maps: Leaflet + OpenStreetMap
Model Training: Local or Google Colab depending on available resources

## 7. Development Constraints
- Development laptop has 4 GB DDR3 RAM.
- Processor: Intel Celeron 2957U @ 1.40 GHz.
- Operating System: Windows 10.
- Storage: SSD.
- Prefer lightweight tools and libraries.
- Avoid unnecessary background services.
- Use Google Colab if local ML training becomes difficult.

## 8. Development Responsibilities
ChatGPT:
- Backend development
- Database design
- NLP module
- Knowledge Graph
- ML model development
- Backend testing and integration guidance

Claude:
- Frontend design
- React components
- CSS and responsive layouts
- Frontend interactions

Both:
- Debugging
- Integration
- Testing
- Documentation review

## 9. Important Development Rules
- Maintain one common project structure.
- Do not modify the same files simultaneously.
- Discuss API changes before frontend/backend integration.
- Do not overwrite completed work without checking existing code.
- Use meaningful Git commits.
- Keep the project lightweight.
- Do not claim ML performance without proper testing.
- Clearly identify simulated or sample data.

## 10. Academic Requirements
- Maintain genuine Scrum book entries.
- Record actual work and guide meetings.
- Aim for at least 20 meaningful Git commits before each evaluation.
- Push completed work to GitHub regularly.
- Maintain project documentation throughout development.
