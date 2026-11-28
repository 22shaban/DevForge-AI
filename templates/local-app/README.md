# Local App Template

A lightweight, zero-dependency full-stack starter using **Python 3** (`http.server` + `sqlite3`) for the backend and **HTML5, CSS3, and vanilla JavaScript** for the frontend.

> [!WARNING]
> Python's built-in `http.server` is for **local development and learning only**—it is **not production-grade** and should not be exposed directly to the public internet.

## What Is Included

```text
local-app/
├── README.md            # Windows setup, run, and verification guide
├── .gitignore           # Excludes .env*, local SQLite DBs, __pycache__/, logs
├── .env.example         # Reference config (HOST, PORT, DB_PATH)
├── backend/
│   ├── db.py            # SQLite initialization and parameterized CRUD helpers
│   └── server.py        # Local HTTP server (127.0.0.1) serving frontend/ + JSON API
├── frontend/
│   ├── index.html       # Semantic HTML5 UI with loading/empty/error/success states
│   ├── styles.css       # Mobile-first CSS3 with system fonts and focus styles
│   └── app.js           # Vanilla JS fetch() client using safe textContent rendering
└── tests/
    ├── test_db.py       # Zero-dependency unittest suite using temporary SQLite DBs
    └── test_server.py   # In-memory HTTP handler/API tests (no network port required)
```

## How to Copy into a New Project (Windows PowerShell)

1. Create your project folder and copy all files from `templates/local-app/` (including dotfiles like `.gitignore` and `.env.example`):
   ```powershell
   New-Item -ItemType Directory -Force -Path "D:\Projects\my-local-app" | Out-Null
   Get-ChildItem -Force "D:\Projects\DevForge-AI\templates\local-app" | Copy-Item -Destination "D:\Projects\my-local-app" -Recurse -Force
   ```
   *(If using File Explorer, enable **View → Show → Hidden items** before copying.)*
2. Copy `templates/ai-memory/.ai/` into your project root:
   ```powershell
   Copy-Item "D:\Projects\DevForge-AI\templates\ai-memory\.ai" -Destination "D:\Projects\my-local-app" -Recurse -Force
   ```
3. Connect **Google Antigravity** or **OpenCode** using `adapters/antigravity/README.md` or `adapters/opencode/README.md`.

## Running Locally on Windows

1. Open PowerShell in your project root and verify Python 3 is installed:
   ```powershell
   python --version
   ```
2. Start the local server (defaults to `127.0.0.1:8000` and `data/app.db`):
   ```powershell
   python backend/server.py
   ```
3. Open `http://127.0.0.1:8000` in your browser. Press `Ctrl + C` in PowerShell to stop.

### Optional Configuration (`os.environ`)

`.env.example` is reference documentation only—Python does **not** automatically read `.env` files. To override settings in your current PowerShell session:

```powershell
$env:HOST = "127.0.0.1"
$env:PORT = "8080"
$env:DB_PATH = "data/my-app.db"
python backend/server.py
```

## Verification & Tests (Zero Dependencies)

Run Python compilation and the complete unit test suite (`test_db.py` and `test_server.py`) from the project root:

```powershell
python -m py_compile backend/db.py backend/server.py tests/test_db.py tests/test_server.py
python -m unittest discover -s tests -v
```

### Manual Mobile & Accessibility Checklist

1. Open `http://127.0.0.1:8000` in your browser and open DevTools (`F12`).
2. Test at `320px`, `375px`, and desktop (`1280px`) widths:
   - Confirm there is no horizontal scrolling (`scrollWidth <= clientWidth`).
   - Add a long unbroken item title and confirm it wraps cleanly inside the list row.
   - Confirm the form input, **Add** button, and **Delete** buttons are easy to tap (`>= 44px` height).
3. Test keyboard focus after deletion:
   - Tab to a **Delete** button and press `Enter`/`Space` on the first, middle, and last items—confirm focus moves cleanly to the next button (or previous button when deleting the last item, or the title input when the list is empty).
