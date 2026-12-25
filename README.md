# Quick Notes

A one-page note app. Flask serves the page and a small JSON API, and notes are stored in a SQLite database, so they survive server restarts.

![Quick Notes screenshot](docs/screenshot.png)

## Requirements

- Python 3.9 or newer
- pip

## Setup

```bash
git clone https://github.com/<your-username>/quick-notes.git
cd quick-notes

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser. The database file `notes.db` is created automatically on first start.

## API

| Method | Route    | Body                | Response                                  |
|--------|----------|---------------------|-------------------------------------------|
| GET    | `/notes` |                     | `200` JSON array of notes, newest first   |
| POST   | `/notes` | `{"text": "hello"}` | `201` with the saved note                 |

Empty or whitespace-only notes, and notes over 2000 characters, are refused by the server with `400` and `{"error": "..."}`.

Try it from the terminal:

```bash
curl -X POST http://127.0.0.1:5000/notes -H "Content-Type: application/json" -d '{"text": ""}'
# {"error":"Note text can't be empty."}

curl -X POST http://127.0.0.1:5000/notes -H "Content-Type: application/json" -d '{"text": "Buy milk"}'
curl http://127.0.0.1:5000/notes
```

## Check persistence

1. Save a note in the page.
2. Stop the server with Ctrl+C and start it again with `python app.py`.
3. Reload the page. The note is still listed.

## Project layout

```
app.py               Flask app, database setup, API routes
templates/index.html The page (HTML, CSS and fetch() code)
requirements.txt     Python dependencies
notes.db             SQLite database (created on first run, not committed)
```
