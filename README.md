# DBS Google ADK + LangSmith

A weather agent built with [Google ADK](https://google.github.io/adk-docs/) and traced via [LangSmith](https://docs.smith.langchain.com/).

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

## Setup

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Copy `.env.example` to `.env` and fill in your keys:

   ```bash
   cp .env.example .env
   ```

## Environment Variables

| Variable | Description |
| --- | --- |
| `GOOGLE_API_KEY` | Your Google API key for Gemini model access |
| `LANGSMITH_TRACING` | Enable LangSmith tracing (`true` / `false`) |
| `LANGSMITH_API_KEY` | Your LangSmith API key |
| `LANGSMITH_PROJECT` | LangSmith project name (defaults to `dbs-google-adk`) |

## Usage

### Notebook

Open `main.ipynb` and run the cells.

### Script

```bash
uv run python main.py
```

Traces will appear in your [LangSmith](https://smith.langchain.com) project.
