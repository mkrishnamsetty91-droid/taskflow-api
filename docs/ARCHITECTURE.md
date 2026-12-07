# Architecture

## Layers
```
HTTP request
   -> api/        routers: parse input, call services, return responses
   -> schemas/    Pydantic models for requests and responses
   -> services/   business rules (no HTTP, no SQL or Mongo calls)
   -> repositories/
        interfaces (base.py)
        sql/      MySQL implementation (SQLAlchemy 2.0)
        mongo/    MongoDB implementation (PyMongo or Motor)
        memory/   in-memory implementation for fast tests
   -> db/         engine, sessions, Mongo client
```

Rule: each layer only talks to the layer directly below it. Routers never touch the database.

## Data model
**MySQL (relational)**
- `users`: id (PK), email (unique), name, created_at
- `projects`: id (PK), name, owner_id (FK to users.id), created_at
- `tasks`: id (PK), project_id (FK to projects.id ON DELETE CASCADE), title, status (todo, in_progress, done), assignee_id (FK to users.id, nullable), created_at

**MongoDB (documents)**
- `comments`: `{ _id, task_id, author_id, text, created_at }`
- `activity`: `{ _id, task_id, actor_id, action, payload, created_at }`

Why two databases: relational data with integrity rules lives in MySQL. Append-heavy, flexible event data (comments, activity) lives in MongoDB.

## Planned endpoints (built gradually)
| Method | Path | Purpose | Day |
|---|---|---|---|
| GET | /health | liveness check | 1 |
| POST | /users | create user (409 on duplicate email) | 8 |
| GET | /users/{id} | get user (404 if missing) | 8 |
| POST | /projects | create project | 15 |
| GET | /projects/{id}/tasks?status= | list tasks, filtered | 15 |
| POST | /tasks/{id}/comments | add comment (MongoDB) | 19 |
| GET | /tasks/{id}/activity | list activity (MongoDB) | 19 |

## Configuration
Settings come from environment variables through pydantic-settings. Example keys (see `.env.example` once created):
- `MYSQL_URL`
- `MONGO_URL`
- `MONGO_DB`
- `LOG_LEVEL`
