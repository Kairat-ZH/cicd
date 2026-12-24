import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def health():
    return {"status": "broken"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        found = self.path == "/health"
        body = json.dumps(health() if found else {"error": "not found"}).encode()
        self.send_response(200 if found else 404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    HTTPServer((host, 8080), Handler).serve_forever()
