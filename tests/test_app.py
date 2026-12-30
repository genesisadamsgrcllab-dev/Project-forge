import logging

from forge.app import main
from forge.core.config import Settings
from forge.core.logs import configure_logging


def test_main_succeeds_and_writes_log(tmp_path, monkeypatch):
    monkeypatch.setenv("FORGE_HOME", str(tmp_path))
    assert main(["--check"]) == 0
    assert "Forge core started" in (tmp_path / "logs" / "forge.log").read_text("utf-8")


def test_main_reports_bad_config(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("FORGE_HOME", str(tmp_path))
    (tmp_path / "config.toml").write_text("nope", encoding="utf-8")
    assert main(["--check"]) == 1
    assert "could not start" in capsys.readouterr().err


def test_log_redacts_secrets(tmp_path):
    handler = configure_logging(Settings(home=tmp_path))
    logger = logging.getLogger("forge.test")
    logger.warning("token=abc123")
    logging.getLogger("forge").removeHandler(handler)
    handler.close()
    text = (tmp_path / "logs" / "forge.log").read_text("utf-8")
    assert "abc123" not in text and "[redacted]" in text
