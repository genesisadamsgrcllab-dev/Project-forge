# Development

I require Python 3.11 or later, because I use the standard `tomllib` module.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
forge            # opens the desktop application
forge --check    # verifies the core without a window
pytest
ruff check .
```

The first installation needs network access to download dependencies.

Secrets go to the operating system credential store through `keyring` (MIT). On Linux this needs a running secret service. The audit log rejects updates and deletions through SQL triggers; this prevents mistakes but is not tamper-proof against someone with access to the file.

Forge stores its data in `~/.forge`; set `FORGE_HOME` to use another directory. The optional `config.toml` there accepts `log_level`.

Log redaction is a safety net for common patterns, not a guarantee. I must never log secrets on purpose.
