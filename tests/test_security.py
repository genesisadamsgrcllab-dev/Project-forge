from contextlib import closing

import pytest
from keyring.errors import KeyringError

from forge.core.errors import PermissionDenied, SecretError
from forge.security.audit import AuditLog
from forge.security.permissions import Actor, Authorizer
from forge.security.secrets import SecretStore
from forge.storage.database import MIGRATIONS, connect, migrate
from forge.storage.module import StorageModule


@pytest.fixture
def audit(tmp_path):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        yield AuditLog(connection)


USER = Actor(
    "user",
    allowed=frozenset({"note.add", "note.delete"}),
    needs_confirmation=frozenset({"note.delete"}),
)


def test_allows_granted_action_and_records_it(audit):
    Authorizer(audit).authorize(USER, "note.add", "n1")
    assert [e.outcome for e in audit.entries()] == ["allowed"]


@pytest.mark.parametrize("action", ["project.delete", "note.delete"])
def test_denies_and_records(audit, action):
    with pytest.raises(PermissionDenied):
        Authorizer(audit).authorize(USER, action, "x")
    assert audit.entries()[0].outcome.startswith("denied")


def test_confirmation_allows_sensitive_action(audit):
    Authorizer(audit).authorize(USER, "note.delete", "n1", confirmed=True)


@pytest.mark.parametrize(
    "statement", ["UPDATE audit_entries SET actor = 'x'", "DELETE FROM audit_entries"]
)
def test_audit_log_is_append_only(audit, statement):
    audit.record("user", "note.add", "n1", "allowed")
    with pytest.raises(Exception, match="append-only"):
        audit._connection.execute(statement)


def test_upgrade_backs_up_first(tmp_path):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection, MIGRATIONS[:1])
    module = StorageModule(tmp_path)
    module.start()
    module.stop()
    assert len(list((tmp_path / "backups").glob("forge-v1-*.db"))) == 1


class FakeKeyring:
    def __init__(self):
        self.values = {}

    def set_password(self, service, name, value):
        self.values[name] = value

    def get_password(self, service, name):
        return self.values.get(name)


class BrokenKeyring:
    def get_password(self, service, name):
        raise KeyringError("no backend")


def test_secret_round_trip():
    store = SecretStore(FakeKeyring())
    store.set("api", "value")
    assert store.get("api") == "value"


def test_secret_backend_failure_is_typed():
    with pytest.raises(SecretError):
        SecretStore(BrokenKeyring()).get("api")
