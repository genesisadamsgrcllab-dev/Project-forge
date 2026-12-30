"""Typed errors with stable codes."""


class ForgeError(Exception):
    """Base class for expected Forge failures."""

    code = "forge.error"


class ConfigError(ForgeError):
    code = "forge.config"


class ModuleError(ForgeError):
    code = "forge.module"


class StorageError(ForgeError):
    code = "forge.storage"
