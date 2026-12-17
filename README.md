# KnowFlow

KnowFlow is a personal AI-powered workspace for managing resources, documents,
knowledge, projects, and tasks.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Structure

```text
KnowFlow/
├── src/knowflow/       # Application package
│   ├── __init__.py
│   ├── config.py       # Runtime configuration
│   ├── logging_config.py # Centralized logging configuration
│   └── main.py         # Application entry point
├── tests/              # Test suite
├── .env.example        # Environment variable template
├── pyproject.toml      # Project metadata and packaging
└── uv.lock             # Locked dependency versions
```

## Setup

```bash
uv sync
```

## Run

```bash
uv run knowflow
```

To load local environment variables from `.env` without adding a dependency:

```bash
uv run --env-file .env knowflow
```

## Logging

Logging is configured once in the entry point via
`knowflow.logging_config.configure_logging()`. Logs are written to stderr and
to a rotating file at `logs/knowflow.log`. Control the level with
`KNOWFLOW_LOG_LEVEL` (defaults to `DEBUG` when `KNOWFLOW_DEBUG` is enabled,
otherwise `INFO`) and the directory with `KNOWFLOW_LOG_DIR`.

Other modules should only obtain a logger and never configure handlers:

```python
from knowflow.logging_config import get_logger

logger = get_logger(__name__)
logger.info("Something happened")
```

## Test

```bash
uv run python -m unittest discover -s tests -v
```
