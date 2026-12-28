# To-Do App

A small to-do app with a React and TypeScript frontend, a FastAPI backend, and a MySQL database.

## Project layout

- `frontend/src/pages/Home.tsx` contains the add and delete form and sends requests to the API with Axios.
- `frontend/src/router/router.tsx` sets up the frontend route.
- `server/app/main.py` creates the FastAPI app, configures CORS, and checks the database connection.
- `server/app/modules/` contains API routes, schemas, services, and database models.
- `server/migrations/` contains Alembic database migrations.

## Run locally

### Backend

Create `server/.env` with your MySQL connection settings:

```env
FRONTEND_URL=http://localhost:5173
DATABASE_URL=mysql+pymysql://<user>:<password>@localhost:3306/todo_db
DATABASE_NAME=todo_db
CREATE_DATABASE=true
```

From the `server` directory:

```powershell
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
```

### Frontend

From the `frontend` directory, in another terminal:

```powershell
npm install
npm run dev
```

Open the Vite URL shown in the terminal. The frontend calls the API at `http://localhost:8080`.

## API used by the frontend

- `POST /api/v1/save` — add a to-do. Body: `{"todo":"Buy milk"}`.
- `DELETE /api/v1/todos/{todo_id}` — delete a to-do.

The frontend displays tasks added in the current page session; it does not fetch the saved list after a refresh.

## Tests

From the `server` directory:

```powershell
uv run pytest
```
