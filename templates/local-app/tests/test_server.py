"""In-memory HTTP handler and API tests using Python standard library only."""

from email.message import Message
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import db  # noqa: E402
import server  # noqa: E402


class InMemoryHandler(server.LocalAppHandler):
    """Testable LocalAppHandler that captures responses in memory without a socket."""

    def __init__(
        self,
        db_path: Path,
        method: str,
        path: str,
        body: bytes = b"",
        headers: dict[str, str] | None = None,
    ) -> None:
        self.db_path = db_path
        self.command = method
        self.path = path
        self.request_version = "HTTP/1.1"
        self.rfile = io.BytesIO(body)
        self.wfile = io.BytesIO()
        self.status_code: int | None = None
        self.response_headers: dict[str, str] = {}

        msg = Message()
        if headers is not None:
            for key, value in headers.items():
                msg[key] = value
        elif body:
            msg["Content-Length"] = str(len(body))
        self.headers = msg

    def send_response(self, code: int, message: str | None = None) -> None:
        self.status_code = code

    def send_header(self, keyword: str, value: str) -> None:
        self.response_headers[keyword] = value

    def end_headers(self) -> None:
        return None

    def json_body(self) -> dict:
        return json.loads(self.wfile.getvalue().decode("utf-8"))


class TestLocalAppServer(unittest.TestCase):
    """Verify HTTP routes, input validation, error handling, and traversal protection."""

    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmpdir.name) / "test_server.db"
        db.init_db(self.db_path)

    def tearDown(self) -> None:
        self.tmpdir.cleanup()

    def dispatch(
        self,
        method: str,
        path: str,
        body: bytes = b"",
        headers: dict[str, str] | None = None,
    ) -> InMemoryHandler:
        handler = InMemoryHandler(self.db_path, method, path, body=body, headers=headers)
        if method == "GET":
            handler.do_GET()
        elif method == "POST":
            handler.do_POST()
        elif method == "DELETE":
            handler.do_DELETE()
        return handler

    def test_get_health_and_items(self) -> None:
        health = self.dispatch("GET", "/api/health")
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json_body(), {"status": "ok"})

        empty_list = self.dispatch("GET", "/api/items")
        self.assertEqual(empty_list.status_code, 200)
        self.assertEqual(empty_list.json_body(), {"items": []})

    def test_post_and_delete_item_lifecycle(self) -> None:
        created = self.dispatch(
            "POST", "/api/items", json.dumps({"title": "Study SQLite"}).encode("utf-8")
        )
        self.assertEqual(created.status_code, 201)
        item = created.json_body()["item"]
        self.assertEqual(item["title"], "Study SQLite")

        listed = self.dispatch("GET", "/api/items")
        self.assertEqual(listed.status_code, 200)
        self.assertEqual(len(listed.json_body()["items"]), 1)

        deleted = self.dispatch("DELETE", f"/api/items/{item['id']}")
        self.assertEqual(deleted.status_code, 200)
        self.assertEqual(deleted.json_body(), {"deleted": True})

        missing = self.dispatch("DELETE", f"/api/items/{item['id']}")
        self.assertEqual(missing.status_code, 404)

    def test_post_body_header_and_json_validation(self) -> None:
        no_len = self.dispatch("POST", "/api/items", b"{}", headers={})
        self.assertEqual(no_len.status_code, 400)

        bad_len = self.dispatch(
            "POST", "/api/items", b"{}", headers={"Content-Length": "abc"}
        )
        self.assertEqual(bad_len.status_code, 400)

        empty_body = self.dispatch(
            "POST", "/api/items", b"", headers={"Content-Length": "0"}
        )
        self.assertEqual(empty_body.status_code, 400)

        oversized = self.dispatch(
            "POST",
            "/api/items",
            b"a" * (server.MAX_BODY_BYTES + 1),
            headers={"Content-Length": str(server.MAX_BODY_BYTES + 1)},
        )
        self.assertEqual(oversized.status_code, 413)

        malformed = self.dispatch("POST", "/api/items", b"{bad")
        self.assertEqual(malformed.status_code, 400)

        non_obj = self.dispatch("POST", "/api/items", b"[]")
        self.assertEqual(non_obj.status_code, 400)

    def test_post_title_validation(self) -> None:
        for payload in (
            {},
            {"title": ""},
            {"title": "   "},
            {"title": 123},
            {"title": "x" * (server.MAX_TITLE_LENGTH + 1)},
        ):
            res = self.dispatch(
                "POST", "/api/items", json.dumps(payload).encode("utf-8")
            )
            self.assertEqual(res.status_code, 400)

    def test_delete_id_validation_and_unknown_routes(self) -> None:
        for bad_id in ("abc", "0", "-5"):
            res = self.dispatch("DELETE", f"/api/items/{bad_id}")
            self.assertEqual(res.status_code, 400)

        for method, route in (
            ("GET", "/api/unknown"),
            ("POST", "/api/unknown"),
            ("DELETE", "/api/unknown"),
        ):
            res = self.dispatch(method, route)
            self.assertEqual(res.status_code, 404)

    def test_static_files_and_path_traversal(self) -> None:
        index_res = self.dispatch("GET", "/")
        self.assertEqual(index_res.status_code, 200)
        self.assertIn(b"<!DOCTYPE html>", index_res.wfile.getvalue())

        for traversal in ("/../backend/db.py", "/%2e%2e/backend/db.py"):
            res = self.dispatch("GET", traversal)
            self.assertEqual(res.status_code, 404)


if __name__ == "__main__":
    unittest.main()
