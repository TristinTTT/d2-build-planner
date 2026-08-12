# Diablo II Build Planner

A full-stack web application for creating and saving Diablo II character builds.

The project is being built with a FastAPI backend and a React/TypeScript frontend. It currently supports class and skill data, build creation and retrieval, game-specific build validation, automated API testing, and communication between the React frontend and FastAPI backend.

## Current Features

- Browse all Diablo II character classes
- Retrieve a specific character class
- Retrieve skills for a selected class
- Retrieve individual skills
- Create character builds
- Retrieve saved builds by ID
- Validate class IDs and skill IDs
- Prevent skills from being assigned to the wrong class
- Validate skill-point allocations
- Automated backend API testing with pytest
- React frontend connected to the FastAPI backend
- Interactive class selection using buttons

## Tech Stack

### Backend

- Python
- FastAPI
- Pydantic
- Uvicorn
- pytest

### Frontend

- React
- TypeScript
- Vite
- ESLint

### Data

Diablo II reference data is currently stored locally in JSON files.

Created builds are currently stored in memory while the application is under development. Persistent database storage is planned for a later stage.

## API

Current API endpoints include:

```text
GET  /
GET  /classes
GET  /classes/{class_id}

GET  /classes/{class_id}/skills
GET  /classes/{class_id}/skills/{skill_id}

POST /builds
GET  /builds/{build_id}
```

### Example Build Request

A build can be created using `POST /builds` with a request body such as:

```json
{
  "name": "Bowazon",
  "class_id": 1,
  "skills": [
    {
      "skill_id": 1,
      "points": 10
    },
    {
      "skill_id": 2,
      "points": 20
    }
  ]
}
```

The backend validates build data before saving it.

Current build validation includes:

- Verifying that the selected class exists
- Verifying that each selected skill exists
- Verifying that each skill belongs to the selected class
- Ensuring allocated skill points are within the allowed range

## Project Structure

```text
d2-build-planner/
├── backend/
│   ├── app/
│   │   ├── data/
│   │   │   ├── classes.json
│   │   │   └── skills.json
│   │   ├── models/
│   │   ├── routers/
│   │   └── services/
│   ├── tests/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.tsx
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── README.md
└── .gitignore
```

The backend is separated into routers, services, models, and data files so that HTTP handling, application logic, validation, and reference data remain organized independently.

## Running the Project

The frontend and backend use separate development servers. Both need to be running for the full application to work.

### Backend

Navigate to the backend directory:

```powershell
cd backend
```

Create a Python virtual environment if one does not already exist:

```powershell
python -m venv .venv
```

Activate the virtual environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
pip install -r requirements.txt
```

Start the FastAPI development server:

```powershell
uvicorn main:app --reload
```

The backend API will be available at:

```text
http://localhost:8000
```

FastAPI's interactive API documentation is available at:

```text
http://localhost:8000/docs
```

### Frontend

Open another terminal and navigate to the frontend directory:

```powershell
cd frontend
```

Install the frontend dependencies:

```powershell
npm install
```

Start the Vite development server:

```powershell
npm run dev
```

Vite will display the local frontend address in the terminal, typically:

```text
http://localhost:5173
```

The React frontend communicates with the FastAPI backend running on port `8000`.

## Testing

Backend API tests are written with pytest and FastAPI's TestClient.

From the `backend` directory, run:

```powershell
python -m pytest -v
```

The automated tests currently cover:

- Retrieving all character classes
- Retrieving individual classes
- Invalid class IDs
- Retrieving class skills
- Retrieving individual skills
- Invalid and mismatched skills
- Creating valid builds
- Invalid build request data
- Invalid classes in builds
- Nonexistent skills in builds
- Skills belonging to the wrong class
- Invalid skill-point allocations
- Retrieving builds by ID
- Missing build IDs

## Frontend

The current React frontend retrieves character-class data from the FastAPI API.

Character classes are displayed as individual buttons. Selecting a class stores the selected class ID in React state.

The long-term goal is to replace the basic class buttons with a more visual class-selection interface inspired by the feel of Diablo II's character-selection screen.

## In Progress

Current frontend work includes:

- Loading skills after selecting a character class
- Displaying the selected class's available skills
- Adding skill-point allocation controls
- Adding a build-name input
- Creating builds through the React frontend
- Displaying saved build information

Future backend work includes:

- Replacing temporary in-memory build storage with PostgreSQL
- Expanding Diablo II class and skill reference data
- Additional build-validation rules
- Build editing
- Persistent build storage

Longer-term project improvements may include:

- A more polished Diablo-inspired user interface
- Visual class-selection animations
- Build sharing
- User accounts
- Deployment of the frontend and backend

## Project Goals

The goal of this project is to build a complete full-stack application while practicing modern software-development techniques.

The project currently demonstrates experience with:

- REST API design
- Python and FastAPI
- Pydantic data models and validation
- Separation of routing and application logic
- Automated API testing
- Test-driven development
- React components and state
- TypeScript
- Frontend-to-backend API communication
- Git and GitHub version control

The application is being developed incrementally, with automated tests used to verify backend behavior as new features are introduced.

## Disclaimer

This is an unofficial fan project and is not affiliated with, endorsed by, or associated with Blizzard Entertainment.

Diablo and Diablo II are trademarks of Blizzard Entertainment.