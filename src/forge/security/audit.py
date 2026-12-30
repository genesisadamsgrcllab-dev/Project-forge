"""Append-only audit log stored in the Forge database."""

import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime

from forge.core.errors import StorageError


@dataclass(frozen=True)
class AuditEntry:
    actor: str
    action: str
    target: str
    outcome: str
    created_at: str


class AuditLog:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def record(self, actor: str, action: str, target: str, outcome: str) -> None:
        try:
            self._connection.execute(
                "INSERT INTO audit_entries (actor, action, target, outcome, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (actor, action, target, outcome, datetime.now(UTC).isoformat()),
            )
        except sqlite3.Error as exc:
            raise StorageError(f"Cannot write the audit log: {exc}") from exc

    def entries(self) -> list[AuditEntry]:
        rows = self._connection.execute(
            "SELECT actor, action, target, outcome, created_at FROM audit_entries ORDER BY id"
        )
        return [AuditEntry(*row) for row in rows]
