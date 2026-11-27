"""Local development HTTP server using Python standard library only.

WARNING: http.server is for local development only and is not production-grade.
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
import os
from pathlib import Path
import sys
from urllib.parse import unquote, urlparse

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import db  # noqa: E402

MAX_BODY_BYTES = 4096
MAX_TITLE_LENGTH = 120


def load_config() -> tuple[str, int, Path]:
    """Read and validate HOST, PORT, and DB_PATH from os.environ."""
    host = os.environ.get("HOST", "127.0.0.1").strip() or "127.0.0.1"
    raw_port = os.environ.get("PORT", "8000").strip()
    try:
        port = int(raw_port)
    except ValueError as exc:
        raise ValueError(f"Invalid PORT '{raw_port}': must be an integer 1-65535.") from exc
    if not (1 <= port <= 65535):
        raise ValueError(f"Invalid PORT {port}: must be between 1 and 65535.")

    raw_db = os.environ.get("DB_PATH", "data/app.db").strip() or "data/app.db"
    db_path = Path(raw_db)
    if not db_path.is_absolute():
        db_path = PROJECT_ROOT / db_path
    return host, port, db_path


def resolve_static_path(url_path: str) -> Path | None:
    """Resolve a URL path safely inside FRONTEND_DIR, preventing path traversal."""
    clean_path = unquote(url_path).lstrip("/")
    if clean_path == "":
        clean_path = "index.html"
    frontend_root = FRONTEND_DIR.resolve()
    candidate = (frontend_root / clean_path).resolve()
    if not candidate.is_relative_to(frontend_root) or not candidate.is_file():
        return None
    return candidate


class LocalAppHandler(BaseHTTPRequestHandler):
    """HTTP handler for static frontend assets and local JSON API routes."""

    db_path: Path = PROJECT_ROOT / "data" / "app.db"

    def send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> tuple[dict | None, tuple[int, str] | None]:
        raw_len = self.headers.get("Content-Length")
        if raw_len is None:
            return None, (400, "Missing Content-Length header.")
        try:
            length = int(raw_len)
        except ValueError:
            return None, (400, "Invalid Content-Length header.")
        if length <= 0:
            return None, (400, "Request body must not be empty.")
        if length > MAX_BODY_BYTES:
            return None, (413, f"Request body exceeds {MAX_BODY_BYTES} bytes.")

        raw_bytes = self.rfile.read(length)
        try:
            data = json.loads(raw_bytes.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None, (400, "Invalid JSON payload.")
        if not isinstance(data, dict):
            return None, (400, "JSON body must be an object.")
        return data, None

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        try:
            if parsed.path == "/api/health":
                self.send_json(200, {"status": "ok"})
                return
            if parsed.path == "/api/items":
                items = db.list_items(self.db_path)
                self.send_json(200, {"items": items})
                return
            if parsed.path.startswith("/api/"):
                self.send_json(404, {"error": "Endpoint not found."})
                return

            file_path = resolve_static_path(parsed.path)
            if file_path is None:
                self.send_json(404, {"error": "File not found."})
                return
            mime_type, _ = mimetypes.guess_type(str(file_path))
            content = file_path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", mime_type or "application/octet-stream")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except Exception as exc:
            print(f"Server error during GET {parsed.path}: {exc}", file=sys.stderr)
            self.send_json(500, {"error": "Internal server error."})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        try:
            if parsed.path != "/api/items":
                self.send_json(404, {"error": "Endpoint not found."})
                return
            data, err = self.read_json_body()
            if err is not None:
                self.send_json(err[0], {"error": err[1]})
                return
            title = data.get("title")
            if not isinstance(title, str) or not title.strip():
                self.send_json(400, {"error": "Field 'title' must be a non-empty string."})
                return
            clean_title = title.strip()
            if len(clean_title) > MAX_TITLE_LENGTH:
                self.send_json(400, {"error": f"Field 'title' must be <= {MAX_TITLE_LENGTH} characters."})
                return
            item = db.create_item(self.db_path, clean_title)
            self.send_json(201, {"item": item})
        except Exception as exc:
            print(f"Server error during POST {parsed.path}: {exc}", file=sys.stderr)
            self.send_json(500, {"error": "Internal server error."})

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        try:
            if not parsed.path.startswith("/api/items/"):
                self.send_json(404, {"error": "Endpoint not found."})
                return
            raw_id = parsed.path[len("/api/items/"):]
            try:
                item_id = int(raw_id)
            except ValueError:
                self.send_json(400, {"error": "Item ID must be an integer."})
                return
            if item_id <= 0:
                self.send_json(400, {"error": "Item ID must be positive."})
                return
            deleted = db.delete_item(self.db_path, item_id)
            if not deleted:
                self.send_json(404, {"error": "Item not found."})
                return
            self.send_json(200, {"deleted": True})
        except Exception as exc:
            print(f"Server error during DELETE {parsed.path}: {exc}", file=sys.stderr)
            self.send_json(500, {"error": "Internal server error."})


def main() -> None:
    try:
        host, port, db_path = load_config()
    except ValueError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        sys.exit(1)

    db.init_db(db_path)
    LocalAppHandler.db_path = db_path
    server = ThreadingHTTPServer((host, port), LocalAppHandler)
    print(f"Local dev server running at http://{host}:{port} (not production-grade)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
