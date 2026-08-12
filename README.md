# Diablo II Build Planner

A full-stack web application for creating and saving Diablo II character builds.

The project is being built as a modern full-stack application with a FastAPI backend and a React/TypeScript frontend. It currently supports class and skill data, build creation and retrieval, game-specific build validation, and communication between the React client and FastAPI API.

## Current Features

- Browse all Diablo II character classes
- Retrieve skills for a selected class
- Retrieve individual skills
- Create character builds
- Retrieve saved builds by ID
- Validate class IDs and skill IDs
- Prevent skills from being assigned to the wrong class
- Validate skill-point allocations
- Automated API testing with pytest
- React frontend connected to the FastAPI backend
- Interactive class selection in the frontend

## Tech Stack

### Backend

- Python
- FastAPI
- Pydantic
- pytest
- Uvicorn

### Frontend

- React
- TypeScript
- Vite
- ESLint

### Data

Diablo II reference data is currently stored locally in JSON files.

Created builds are currently stored in memory while the application is under development. Persistent PostgreSQL storage is planned for a later stage.

## API

Current endpoints include:

```text
GET  /classes
GET  /classes/{class_id}

GET  /classes/{class_id}/skills
GET  /classes/{class_id}/skills/{skill_id}

POST /builds
GET  /builds/{build_id}