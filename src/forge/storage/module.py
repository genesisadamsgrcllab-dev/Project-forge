"""Storage module: opens the database when Forge starts."""

import sqlite3
from datetime import UTC, datetime
from pathlib import Path

from forge.storage.database import MIGRATIONS, backup, connect, migrate, schema_version


class StorageModule:
    name = "storage"
    requires: tuple[str, ...] = ()

    def __init__(self, home: Path) -> None:
        self.home = home
        self.connection: sqlite3.Connection | None = None

    def start(self) -> None:
        connection = connect(self.home / "forge.db")
        try:
            version = schema_version(connection)
            if 0 < version < len(MIGRATIONS):
                stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")
                backup(connection, self.home / "backups" / f"forge-v{version}-{stamp}.db")
            migrate(connection)
        except Exception:
            connection.close()
            raise
        self.connection = connection

    def stop(self) -> None:
        if self.connection:
            self.connection.close()
            self.connection = None
