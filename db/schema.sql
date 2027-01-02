-- REFERENCE ONLY: the tables are now created by Alembic (alembic upgrade head). Do not run this file.
-- Kept until the end of the project; decide then whether to delete it.
-- TaskFlow schema for MySQL 8 (database `taskflow`, utf8mb4).
-- Run as the app user `taskflow_app`, not root.
-- Order matters: a foreign key can only point at a table that already exists.

USE taskflow;

CREATE TABLE users (
    id          INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    email       VARCHAR(255) NOT NULL UNIQUE,   -- 254 is the longest valid email
    name        VARCHAR(100) NOT NULL,          -- matches UserCreate max_length=100
    created_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP  -- the app stores UTC
);

CREATE TABLE projects (
    id          INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(50)  NOT NULL,
    owner_id    INT          NOT NULL,
    created_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_projects_owner_id
        FOREIGN KEY (owner_id) REFERENCES users(id) ON DELETE RESTRICT
);

CREATE TABLE tasks (
    id          INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    project_id  INT          NOT NULL,
    title       VARCHAR(100) NOT NULL,
    status      ENUM('todo', 'in_progress', 'done') NOT NULL DEFAULT 'todo',  -- matches TaskStatus
    assignee_id INT          NULL,                                             -- NULL needed for SET NULL
    created_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_tasks_project_id
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
    CONSTRAINT fk_tasks_assignee_id
        FOREIGN KEY (assignee_id) REFERENCES users(id) ON DELETE SET NULL
);