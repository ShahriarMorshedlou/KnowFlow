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

## Test

```bash
uv run python -m unittest discover -s tests -v
```
