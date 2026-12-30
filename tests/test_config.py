import pytest

from forge.core.config import load_settings
from forge.core.errors import ConfigError


def test_defaults_without_file(tmp_path):
    assert load_settings(tmp_path).log_level == "INFO"


def test_reads_log_level(tmp_path):
    (tmp_path / "config.toml").write_text('log_level = "DEBUG"', encoding="utf-8")
    assert load_settings(tmp_path).log_level == "DEBUG"


@pytest.mark.parametrize(
    "content", [b"log_level = ", b'log_level = "LOUD"', b'typo = "x"', b"\xff\xfe"]
)
def test_rejects_invalid_file(tmp_path, content):
    (tmp_path / "config.toml").write_bytes(content)
    with pytest.raises(ConfigError):
        load_settings(tmp_path)
