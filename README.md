# SocialMediaFastApi

A lightweight social media REST API built with FastAPI. Supports creating posts and comments with full CRUD operations.

## Features

- Create and list posts
- Create and list comments on posts
- Retrieve a post with all its comments
- Input validation via Pydantic models
- Async test suite with pytest + httpx

## Project Structure

```
src/
├── main.py           # FastAPI app entry point
├── models/
│   └── post.py       # Pydantic models (Post, Comment)
├── routers/
│   └── post.py       # API endpoints
└── tests/
    ├── conftest.py
    └── routers/
        └── test_post.py
```

## Requirements

- Python 3.12+

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running

```bash
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

Interactive docs available at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint                          | Description                   |
|--------|-----------------------------------|-------------------------------|
| POST   | `/posts/post`                     | Create a post                 |
| GET    | `/posts/post`                     | List all posts                |
| POST   | `/posts/comment`                  | Create a comment              |
| GET    | `/posts/post/{post_id}/comments`  | List comments for a post      |
| GET    | `/posts/post/{post_id}/with-comments` | Get post with its comments |

## Development

Install dev dependencies:

```bash
pip install -r requirements-dev.txt
```

Run tests:

```bash
pytest
```

Lint and format:

```bash
ruff check src/
ruff format src/
```

## Notes

Data is stored in-memory and does not persist between restarts.
