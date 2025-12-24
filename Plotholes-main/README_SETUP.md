# Project Setup

## Prerequisites
- Python 3.13
- Node.js

## Installation
1.  Backend dependencies installed via `pip install -r requirements.txt`.
2.  Frontend dependencies installed via `npm install`.

## Configuration
- `.env` file created in `Plotholes-main` with:
    - `DATABASE_URL=sqlite:///dev.db`
    - `SECRET_KEY=dev-secret-key`

## Database
- Database initialized using SQLite.

## Running
1.  Backend: `python -m backend.app` (Runs on port 3001)
2.  Frontend: `cd frontend && npm run dev` (Runs on port 3000)
