"""Projects: create them and list them."""

import uuid
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Protocol

from forge.core.errors import ProjectError
from forge.security.permissions import Actor, Authorizer

LOCAL_USER = Actor("local-user", allowed=frozenset({"project.create"}))


@dataclass(frozen=True)
class Project:
    id: str
    name: str
    root_path: Path
    status: str
    created_at: str
    updated_at: str


class ProjectRepository(Protocol):
    def add(self, project: Project) -> None: ...

    def all(self) -> list[Project]: ...


class ProjectService:
    def __init__(
        self, repository: ProjectRepository, authorizer: Authorizer, actor: Actor = LOCAL_USER
    ) -> None:
        self._repository = repository
        self._authorizer = authorizer
        self._actor = actor

    def create(self, name: str, folder: str) -> Project:
        name = name.strip()
        if not name:
            raise ProjectError("Enter a project name.")
        if not folder.strip() or not Path(folder).is_dir():
            raise ProjectError("Choose an existing folder.")
        root = Path(folder).resolve()
        if any(p.root_path == root for p in self._repository.all()):
            raise ProjectError("This folder already belongs to a project.")
        self._authorizer.authorize(self._actor, "project.create", str(root))
        now = datetime.now(UTC).isoformat()
        project = Project(str(uuid.uuid4()), name, root, "active", now, now)
        self._repository.add(project)
        return project

    def list(self) -> list[Project]:
        return self._repository.all()
