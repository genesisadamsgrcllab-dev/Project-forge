"""Start the Qt application."""

import sys

from PySide6.QtWidgets import QApplication

from forge.core.projects import ProjectService
from forge.desktop.window import MainWindow


def run(projects: ProjectService) -> int:
    application = QApplication.instance() or QApplication(sys.argv[:1])
    window = MainWindow(projects)
    window.show()
    return application.exec()
