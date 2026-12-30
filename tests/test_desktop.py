import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from contextlib import closing  # noqa: E402

from PySide6.QtWidgets import QApplication  # noqa: E402

from forge.core.projects import ProjectService  # noqa: E402
from forge.desktop.window import MainWindow  # noqa: E402
from forge.security.audit import AuditLog  # noqa: E402
from forge.security.permissions import Authorizer  # noqa: E402
from forge.storage.database import connect, migrate  # noqa: E402
from forge.storage.projects import SqliteProjectRepository  # noqa: E402


def test_window_creates_and_shows_a_project(tmp_path):
    app = QApplication.instance() or QApplication([])
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        projects = ProjectService(
            SqliteProjectRepository(connection), Authorizer(AuditLog(connection))
        )
        window = MainWindow(projects)
        window.create_project("Forge", str(tmp_path))
        assert window.list.count() == 1
        assert "Forge" in window.details.text()
        window.close()
    assert app is not None
