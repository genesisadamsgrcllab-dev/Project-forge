"""Load and validate settings from an optional TOML file."""

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

from forge.core.errors import ConfigError

LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


@dataclass(frozen=True)
class Settings:
    home: Path
    log_level: str = "INFO"


def default_home() -> Path:
    override = os.environ.get("FORGE_HOME")
    return Path(override) if override else Path.home() / ".forge"


def load_settings(home: Path | None = None) -> Settings:
    home = home or default_home()
    path = home / "config.toml"
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return Settings(home=home)
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise ConfigError(f"Cannot read {path}: {exc}") from exc

    unknown = set(data) - {"log_level"}
    if unknown:
        raise ConfigError(f"Unknown settings in {path}: {', '.join(sorted(unknown))}")
    level = data.get("log_level", "INFO")
    if level not in LOG_LEVELS:
        raise ConfigError(f"log_level must be one of {', '.join(LOG_LEVELS)}")
    return Settings(home=home, log_level=level)
