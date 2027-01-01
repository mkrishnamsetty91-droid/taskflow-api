-- One-time setup for TaskFlow: the database and the app user.
-- Run as root (for example in MySQL Workbench), once per machine.
-- Replace change-me with a real password before running; never commit the real one.
-- Safe to re-run: IF NOT EXISTS skips what already exists, and GRANT can be repeated.
-- Then create the tables with: alembic upgrade head (runs as taskflow_app, from .env).

CREATE DATABASE IF NOT EXISTS taskflow
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

CREATE USER IF NOT EXISTS 'taskflow_app'@'localhost' IDENTIFIED BY 'change-me';

-- Least privilege: rows and schema changes on taskflow only, nothing on other databases.
GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, DROP, INDEX, REFERENCES
    ON taskflow.* TO 'taskflow_app'@'localhost';
