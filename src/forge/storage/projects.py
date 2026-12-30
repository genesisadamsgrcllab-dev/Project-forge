"""SQLite adapter for the project repository."""

import sqlite3
from pathlib import Path

from forge.core.errors import StorageError
from forge.core.projects import Project


class SqliteProjectRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def add(self, project: Project) -> None:
        try:
            self._connection.execute(
                "INSERT INTO projects (id, name, root_path, status, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    project.id,
                    project.name,
                    str(project.root_path),
                    project.status,
                    project.created_at,
                    project.updated_at,
                ),
            )
        except sqlite3.Error as exc:
            raise StorageError(f"Cannot save the project: {exc}") from exc

    def all(self) -> list[Project]:
        try:
            rows = self._connection.execute(
                "SELECT id, name, root_path, status, created_at, updated_at "
                "FROM projects ORDER BY name COLLATE NOCASE"
            ).fetchall()
        except sqlite3.Error as exc:
            raise StorageError(f"Cannot read projects: {exc}") from exc
        return [Project(r[0], r[1], Path(r[2]), r[3], r[4], r[5]) for r in rows]
