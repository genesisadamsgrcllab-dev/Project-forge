"""Composition root and command-line entry point."""

import argparse
import logging
import sys

from forge import __version__
from forge.core.config import Settings, load_settings
from forge.core.errors import ForgeError
from forge.core.logs import configure_logging
from forge.core.projects import ProjectService
from forge.core.registry import ModuleRegistry
from forge.security.module import SecurityModule
from forge.storage.module import StorageModule
from forge.storage.projects import SqliteProjectRepository

log = logging.getLogger("forge.app")


def build_registry(
    settings: Settings,
) -> tuple[ModuleRegistry, StorageModule, SecurityModule]:
    """Wire the application's modules. Business modules arrive in later lots."""
    registry = ModuleRegistry()
    storage = StorageModule(settings.home)
    registry.register(storage)
    security = SecurityModule(storage)
    registry.register(security)
    return registry, storage, security


def launch_desktop(storage: StorageModule, security: SecurityModule) -> int:
    from forge.desktop.run import run  # Qt is loaded only when the interface is needed

    repository = SqliteProjectRepository(storage.connection)
    return run(ProjectService(repository, security.authorizer))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="forge", description="Project Forge")
    parser.add_argument("--version", action="version", version=f"Project Forge {__version__}")
    parser.add_argument("--check", action="store_true", help="verify the core, without a window")
    args = parser.parse_args(argv)

    handler = None
    try:
        settings = load_settings()
        handler = configure_logging(settings)
        registry, storage, security = build_registry(settings)
        registry.start()
        log.info("Forge core started")
        try:
            if not args.check:
                return launch_desktop(storage, security)
        finally:
            registry.stop()
    except (ForgeError, OSError) as exc:
        log.error("Startup failed: %s", exc)
        print(f"Forge could not start: {exc}", file=sys.stderr)
        return 1
    finally:
        if handler:
            logging.getLogger("forge").removeHandler(handler)
            handler.close()
    print(f"Forge core is healthy. Data directory: {settings.home}")
    return 0
