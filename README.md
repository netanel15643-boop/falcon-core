# Falcon

Production-grade SaaS platform built with Python.

## Overview

Falcon is a modular platform designed for scalable data collection, processing, scoring, and API delivery. The architecture separates concerns into distinct layers so each component can evolve independently.

## Project Structure

```
falcon-core/
├── backend/
│   ├── api/          # HTTP routes, schemas, middleware
│   ├── engine/       # Core processing pipeline
│   ├── scraper/      # Playwright-based web scraping
│   ├── scoring/      # Ranking and scoring logic
│   ├── database/     # Connection management and migrations
│   ├── models/       # SQLAlchemy ORM models
│   ├── services/     # Application services and use cases
│   ├── utils/        # Shared utilities
│   └── main.py       # FastAPI application entry point
├── frontend/         # Client application (TBD)
├── docs/             # Documentation
├── tests/            # Test suite
├── scripts/          # Operational and maintenance scripts
└── .github/workflows/  # CI/CD pipelines
```

## Tech Stack

| Layer        | Technology                          |
|--------------|-------------------------------------|
| API          | FastAPI, Uvicorn, Pydantic          |
| Database     | SQLAlchemy, Alembic, PostgreSQL     |
| Scraping     | Playwright, BeautifulSoup4, Requests |
| Data         | Pandas                              |
| Config       | python-dotenv                       |

## Getting Started

### Prerequisites

- Python 3.12+
- Docker & Docker Compose (optional, for local PostgreSQL)
- Git

### Local Development

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd falcon-core
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux / macOS
   .venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   playwright install               # Browser binaries for scraping
   ```

4. **Configure environment**

   ```bash
   cp .env.example .env
   # Edit .env with your local settings
   ```

5. **Start the API**

   ```bash
   uvicorn backend.main:app --reload
   ```

   The API will be available at `http://localhost:8000`. Interactive docs at `/docs`.

### Docker

Start the full stack (API + PostgreSQL):

```bash
cp .env.example .env
docker compose up --build
```

## Testing

```bash
pytest tests/ -v
```

## Environment Variables

See [`.env.example`](.env.example) for the full list of configuration options.

| Variable         | Description                          | Default     |
|------------------|--------------------------------------|-------------|
| `APP_ENV`        | Runtime environment                  | development |
| `APP_PORT`       | API listen port                      | 8000        |
| `DATABASE_URL`   | PostgreSQL connection string         | —           |
| `SECRET_KEY`     | Application secret for signing       | —           |
| `LOG_LEVEL`      | Logging verbosity                    | INFO        |

## Development Guidelines

- Keep business logic in `services/`; routes in `api/` should stay thin.
- Database models live in `models/`; session and engine setup in `database/`.
- Scraping and scoring are isolated modules — do not cross-import between them.
- All new features require tests under `tests/`.
- Run CI locally with `pytest` before opening a pull request.

## License

Proprietary — All rights reserved.
