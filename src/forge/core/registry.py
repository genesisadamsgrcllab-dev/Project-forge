"""Start modules in dependency order and stop them in reverse."""

import logging
from typing import Protocol

from forge.core.errors import ModuleError

log = logging.getLogger(__name__)


class Module(Protocol):
    name: str
    requires: tuple[str, ...]

    def start(self) -> None: ...

    def stop(self) -> None: ...


class ModuleRegistry:
    def __init__(self) -> None:
        self._modules: dict[str, Module] = {}
        self._started: list[Module] = []

    def register(self, module: Module) -> None:
        if module.name in self._modules:
            raise ModuleError(f"Module already registered: {module.name}")
        self._modules[module.name] = module

    def start_order(self) -> list[str]:
        order: list[str] = []
        visiting: set[str] = set()

        def visit(name: str) -> None:
            if name in order:
                return
            if name in visiting:
                raise ModuleError(f"Dependency cycle involving: {name}")
            if name not in self._modules:
                raise ModuleError(f"Missing module: {name}")
            visiting.add(name)
            for dependency in self._modules[name].requires:
                visit(dependency)
            visiting.remove(name)
            order.append(name)

        for name in self._modules:
            visit(name)
        return order

    def start(self) -> None:
        """Start every module. If one fails, stop those already started."""
        if self._started:
            raise ModuleError("Modules are already started")
        for name in self.start_order():
            module = self._modules[name]
            try:
                module.start()
            except Exception as exc:
                log.exception("Module failed to start: %s", name)
                self.stop()
                raise ModuleError(f"Module failed to start: {name}") from exc
            self._started.append(module)

    def stop(self) -> None:
        """Stop started modules. A failure is logged and does not block the others."""
        while self._started:
            module = self._started.pop()
            try:
                module.stop()
            except Exception:
                log.exception("Module failed to stop: %s", module.name)
