"""Security module: audit log and authorization on top of storage."""

from forge.security.audit import AuditLog
from forge.security.permissions import Authorizer
from forge.security.secrets import SecretStore
from forge.storage.module import StorageModule


class SecurityModule:
    name = "security"
    requires: tuple[str, ...] = ("storage",)

    def __init__(self, storage: StorageModule) -> None:
        self._storage = storage
        self.secrets = SecretStore()
        self.authorizer: Authorizer | None = None

    def start(self) -> None:
        self.authorizer = Authorizer(AuditLog(self._storage.connection))

    def stop(self) -> None:
        self.authorizer = None
