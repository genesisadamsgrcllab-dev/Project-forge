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


class PermissionDenied(ForgeError):
    code = "forge.permission"


class SecretError(ForgeError):
    code = "forge.secret"


class ProjectError(ForgeError):
    code = "forge.project"
