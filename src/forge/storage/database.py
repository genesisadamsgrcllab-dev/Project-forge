"""Open, migrate, back up and restore the Forge database."""

import sqlite3
from collections.abc import Sequence
from contextlib import closing
from pathlib import Path

from forge.core.errors import StorageError

Migration = tuple[str, ...]

MIGRATIONS: tuple[Migration, ...] = (
    (
        """
        CREATE TABLE projects (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            root_path TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """,
    ),
    (
        """
        CREATE TABLE audit_entries (
            id INTEGER PRIMARY KEY,
            actor TEXT NOT NULL,
            action TEXT NOT NULL,
            target TEXT NOT NULL,
            outcome TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """,
        """
        CREATE TRIGGER audit_no_update BEFORE UPDATE ON audit_entries
        BEGIN SELECT RAISE(ABORT, 'audit log is append-only'); END
        """,
        """
        CREATE TRIGGER audit_no_delete BEFORE DELETE ON audit_entries
        BEGIN SELECT RAISE(ABORT, 'audit log is append-only'); END
        """,
    ),
)


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path, isolation_level=None)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def schema_version(connection: sqlite3.Connection) -> int:
    try:
        return connection.execute("PRAGMA user_version").fetchone()[0]
    except sqlite3.DatabaseError as exc:
        raise StorageError(f"Not a readable database: {exc}") from exc


def migrate(connection: sqlite3.Connection, migrations: Sequence[Migration] = MIGRATIONS) -> None:
    """Apply pending migrations, each one atomically."""
    current = schema_version(connection)
    if current > len(migrations):
        raise StorageError("The database was created by a newer version of Forge")
    for version, statements in enumerate(migrations[current:], start=current + 1):
        try:
            connection.execute("BEGIN IMMEDIATE")
            for statement in statements:
                connection.execute(statement)
            connection.execute(f"PRAGMA user_version = {version}")
            connection.execute("COMMIT")
        except sqlite3.Error as exc:
            if connection.in_transaction:
                connection.execute("ROLLBACK")
            raise StorageError(f"Migration {version} failed: {exc}") from exc


def backup(connection: sqlite3.Connection, destination: Path) -> None:
    """Copy the database to a new file. An existing file is never overwritten."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        destination.touch(exist_ok=False)
    except FileExistsError as exc:
        raise StorageError(f"Refusing to overwrite {destination}") from exc
    try:
        with closing(sqlite3.connect(destination)) as target:
            connection.backup(target)
    except sqlite3.Error as exc:
        destination.unlink()
        raise StorageError(f"Backup failed: {exc}") from exc


def restore(source: Path, destination: Path) -> None:
    """Restore a verified backup to a new location."""
    if not source.is_file():
        raise StorageError(f"Backup not found: {source}")
    uri = f"{source.resolve().as_uri()}?mode=ro"
    try:
        with closing(sqlite3.connect(uri, uri=True)) as connection:
            if connection.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise StorageError(f"Backup is corrupted: {source}")
            backup(connection, destination)
    except sqlite3.DatabaseError as exc:
        raise StorageError(f"Cannot restore {source}: {exc}") from exc
