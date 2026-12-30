from contextlib import closing

import pytest

from forge.core.errors import ProjectError
from forge.core.projects import ProjectService
from forge.security.audit import AuditLog
from forge.security.permissions import Authorizer
from forge.storage.database import connect, migrate
from forge.storage.projects import SqliteProjectRepository


def service(connection):
    return ProjectService(SqliteProjectRepository(connection), Authorizer(AuditLog(connection)))


def test_project_survives_reopening(tmp_path):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        created = service(connection).create("  Forge ", str(tmp_path))
        assert len(AuditLog(connection).entries()) == 1
    with closing(connect(tmp_path / "forge.db")) as connection:
        assert service(connection).list() == [created]
    assert created.name == "Forge"


@pytest.mark.parametrize("name, folder", [("", "."), ("x", ""), ("x", "does-not-exist")])
def test_rejects_invalid_input(tmp_path, name, folder):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        with pytest.raises(ProjectError):
            service(connection).create(name, folder)


def test_rejects_duplicate_folder(tmp_path):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        service(connection).create("a", str(tmp_path))
        with pytest.raises(ProjectError):
            service(connection).create("b", str(tmp_path))
