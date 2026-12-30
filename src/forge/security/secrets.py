"""Keep secrets in the operating system credential store, never in Forge files."""

import keyring
from keyring.errors import KeyringError, PasswordDeleteError

from forge.core.errors import SecretError

SERVICE = "project-forge"


class SecretStore:
    def __init__(self, backend=None) -> None:
        self._backend = backend or keyring

    def set(self, name: str, value: str) -> None:
        try:
            self._backend.set_password(SERVICE, name, value)
        except KeyringError as exc:
            raise SecretError(f"Cannot store secret {name}") from exc

    def get(self, name: str) -> str | None:
        try:
            return self._backend.get_password(SERVICE, name)
        except KeyringError as exc:
            raise SecretError(f"Cannot read secret {name}") from exc

    def delete(self, name: str) -> None:
        try:
            self._backend.delete_password(SERVICE, name)
        except PasswordDeleteError as exc:
            raise SecretError(f"No secret to delete: {name}") from exc
        except KeyringError as exc:
            raise SecretError(f"Cannot delete secret {name}") from exc
