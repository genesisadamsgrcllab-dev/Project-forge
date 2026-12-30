"""Main window: the project list and the selected project's details."""

import logging

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from forge.core.errors import ForgeError
from forge.core.projects import Project, ProjectService

log = logging.getLogger(__name__)


class NewProjectDialog(QDialog):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("New project")
        self.setMinimumWidth(460)
        self.name = QLineEdit()
        self.folder = QLineEdit()
        browse = QPushButton("Browse…")
        browse.clicked.connect(self._browse)
        folder_row = QHBoxLayout()
        folder_row.addWidget(self.folder)
        folder_row.addWidget(browse)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("Create project")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        form = QFormLayout(self)
        form.addRow("&Name", self.name)
        form.addRow("&Folder", folder_row)
        form.addRow(buttons)

    def _browse(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self, "Choose the project folder")
        if chosen:
            self.folder.setText(chosen)


class MainWindow(QMainWindow):
    def __init__(self, projects: ProjectService) -> None:
        super().__init__()
        self._projects = projects
        self.setWindowTitle("Project Forge")
        self.resize(960, 600)

        self.list = QListWidget()
        self.list.setAccessibleName("Projects")
        self.list.currentItemChanged.connect(self._show)
        new_button = QPushButton("&New project")
        new_button.setShortcut("Ctrl+N")
        new_button.clicked.connect(self._new_project)

        side = QVBoxLayout()
        side.addWidget(QLabel("Projects"))
        side.addWidget(self.list)
        side.addWidget(new_button)

        self.details = QLabel()
        self.details.setTextFormat(Qt.PlainText)
        self.details.setWordWrap(True)
        self.details.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.details.setTextInteractionFlags(Qt.TextSelectableByMouse)

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.addLayout(side, 1)
        layout.addWidget(self.details, 2)
        self.setCentralWidget(central)
        self.refresh()

    def refresh(self, select: str | None = None) -> None:
        self.list.clear()
        self.details.setText("Create a project to get started.")
        for project in self._projects.list():
            item = QListWidgetItem(project.name)
            item.setData(Qt.UserRole, project)
            self.list.addItem(item)
            if project.id == select:
                self.list.setCurrentItem(item)
        if self.list.count() and not self.list.currentItem():
            self.list.setCurrentRow(0)

    def create_project(self, name: str, folder: str) -> None:
        project = self._projects.create(name, folder)
        self.refresh(select=project.id)

    def _show(self, item: QListWidgetItem | None, _previous=None) -> None:
        if item:
            project: Project = item.data(Qt.UserRole)
            self.details.setText(
                f"{project.name}\n\nFolder: {project.root_path}\n"
                f"Status: {project.status}\nCreated: {project.created_at[:10]}"
            )

    def _new_project(self) -> None:
        dialog = NewProjectDialog(self)
        while dialog.exec() == QDialog.Accepted:
            try:
                self.create_project(dialog.name.text(), dialog.folder.text())
                return
            except ForgeError as exc:
                log.warning("Project not created: %s", exc)
                QMessageBox.warning(self, "Project not created", str(exc))
