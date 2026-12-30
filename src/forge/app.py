"""Composition root and command-line entry point."""

import argparse
import logging
import sys

from forge import __version__
from forge.core.config import load_settings
from forge.core.errors import ForgeError
from forge.core.logs import configure_logging
from forge.core.registry import ModuleRegistry

log = logging.getLogger("forge.app")


def build_registry() -> ModuleRegistry:
    """Wire the application's modules. Business modules arrive in later lots."""
    return ModuleRegistry()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="forge", description="Project Forge")
    parser.add_argument("--version", action="version", version=f"Project Forge {__version__}")
    parser.parse_args(argv)

    handler = None
    try:
        settings = load_settings()
        handler = configure_logging(settings)
        registry = build_registry()
        registry.start()
        log.info("Forge core started")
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
