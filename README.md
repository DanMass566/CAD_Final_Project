# Gamelogged

Gamelogged is a personal video game library and tracking application developed as part of my Cloud Application Development project.

The application allows users to discover games, maintain a personal gaming library and track their progress across different platforms.

# Live Application
Application: https://cad-final-project.vercel.app

# Features
- Search for games using the RAWG API.
- Add games to a personal library.
- Track gaming platforms.
- Categorise games as Backlog, Playing, Completed or Dropped.
- View dashboard statistics.
- Update and remove library entries.
Technologies Used
Technology	Purpose
Python	Backend programming
FastAPI	REST API
Preact	Frontend
JavaScript	Frontend functionality
CSS	Styling
SQLAlchemy	Database ORM
PostgreSQL	Database
Neon	Cloud database hosting
RAWG API	Game information
Pytest	Automated testing
GitHub Actions	Continuous Integration
Render	Backend deployment
Vercel	Frontend deployment

# Application Architecture
Gamelogged uses a client-server architecture:
- Frontend: Preact application hosted on Vercel.
- Backend: FastAPI REST API hosted on Render.
- Database: PostgreSQL hosted on Neon.
- External API: RAWG provides video game information.
The frontend communicates with the backend through HTTP requests, while the backend manages database operations using SQLAlchemy.
Running Locally

# Requirements
- Python 3.12
- Node.js and npm
- Git
- Neon PostgreSQL database
- RAWG API key

#Installation Guide 

1. Clone the repository
git clone https://github.com/DanMass566/CAD_Final_Project.git
cd CAD_Final_Project


2. Set up the backend
Create and activate a virtual environment:
python -m venv .venv
.venv\Scripts\activate


Install dependencies:
pip install -r backend/requirements.txt


Create a .env file in the project root:
DATABASE_URL=your_neon_connection_string
RAWG_API_KEY=your_rawg_api_key


3. Start the backend
From the project root:
uvicorn backend.app.main:app --reload


Backend: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs
4. Set up the frontend
Open a second terminal:
cd frontend
npm install


Create a .env file inside frontend:
VITE_API_URL=http://127.0.0.1:8000


Start the frontend:
npm run dev


Frontend: http://localhost:5173

Both terminals must remain running while using the local application.

Note: Keep environment files and API credentials private. Never commit them to GitHub.
Automated Testing
Pytest and FastAPI TestClient are used to test the backend.

The test suite covers API health checks, game management, library operations, input validation and RAWG search validation.

Run tests from the project root:
pytest -v


The tests use a separate SQLite database to avoid modifying the main PostgreSQL database.

Latest result: 10 tests passed.
Continuous Integration and Deployment
GitHub Actions automatically runs the automated test suite when code is pushed or a pull request is created.

The workflow installs dependencies and executes Pytest, reporting whether the tests pass or fail.

The application is deployed using:
- Render for the FastAPI backend.
- Vercel for the Preact frontend.
- Neon for PostgreSQL database hosting.
Render and Vercel are connected to the GitHub repository to support automatic deployments when changes are pushed.
