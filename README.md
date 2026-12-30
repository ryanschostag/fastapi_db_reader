# FastAPI DB Reader

A lightweight FastAPI application for querying and serving data from a SQLite database using RESTful endpoints. Built with simplicity and modularity in mind.

## Features

- FastAPI-based REST API
- SQLite database backend (Chinook)
- Pydantic models for request/response validation
- Configurable via `.ini` files
- Logging configuration support
- Unit tests included

## Requirements

- Python 3.9+
- pip

## Installation

```bash
git clone https://github.com/ryanschostag/fastapi_db_reader.git
cd fastapi_db_reader
pip install -r requirements.txt
```

## Configuration

- `config.ini`: Application settings (e.g., database path)
- `logging.ini`: Logging behavior (format, level, etc.)

## Running the App

```bash
uvicorn app:app --reload
```

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive Swagger documentation.

## Limiting query results

Add an optional non-negative integer `limit` to the JSON body of `POST /query/` to cap the rows returned after filtering.

```json
{"table": "Album", "fields": ["Title"], "filters": {"ArtistId": 1}, "limit": 5}
```

A limit of zero returns no rows. Omit `limit` to return all matching rows.

## Paginating query results

Add positive integers `page` (1-based, defaults to `1` when omitted) and `page_size` to the JSON body of `POST /query/` to paginate results after filtering.

```json
{"table": "Album", "fields": ["AlbumId", "Title"], "page": 2, "page_size": 10}
```

Paginated responses include a `pagination` object with `page`, `page_size`, `total_items`, and `total_pages`. Pagination cannot be combined with `limit`.

## Project Structure

```
fastapi_db_reader/
├── app.py               # FastAPI app setup and routes
├── db_interface.py      # DB query interface logic
├── models.py            # Pydantic models
├── settings.py          # Settings/config parsing
├── config.ini           # Application configuration
├── logging.ini          # Logging configuration
├── requirements.txt     # Project dependencies
├── db/
│   └── chinook.db       # SQLite database file
└── tests/
    ├── test_app.py      # Tests for app endpoints
    └── app_test_vars.py # Test fixtures/config
```

## Running Tests

```bash
pytest tests/
```

## License

MIT License. See [LICENSE](LICENSE) for details.

## Author

[Ryan Schostag](https://github.com/ryanschostag)
