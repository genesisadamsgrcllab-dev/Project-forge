# Development

I require Python 3.11 or later, because I use the standard `tomllib` module.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
forge
pytest
ruff check .
```

The first installation needs network access to download the development tools.

Forge stores its data in `~/.forge`; set `FORGE_HOME` to use another directory. The optional `config.toml` there accepts `log_level`.

Log redaction is a safety net for common patterns, not a guarantee. I must never log secrets on purpose.
