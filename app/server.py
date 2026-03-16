#!/usr/bin/env python3

import http.client
import json
import socket
import urllib.parse
import traceback
from http.server import HTTPServer, BaseHTTPRequestHandler

API_HOST = "api.chucknorris.io"
API_PATH = "/jokes/random"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang=\"en\">
  <head>
    <meta charset=\"utf-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
    <title>Chuck Norris Joke</title>
    <style>
      body {{ font-family: system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif; padding: 2rem; background: #0e0f12; color: #f0f0f0; }}
      .card {{ padding: 1.5rem; border-radius: 12px; background: rgba(255,255,255,0.08); max-width: 720px; margin: auto; }}
      a {{ color: #89cff0; }}
      .footer {{ margin-top: 1.5rem; font-size: 0.9rem; opacity: 0.8; }}
    </style>
  </head>
  <body>
    <div class=\"card\">
      <h1>Chuck Norris Joke</h1>
      <p>{joke}</p>
      <div class=\"footer\">
        <a href=\"/\">Refresh</a> · <a href=\"https://api.chucknorris.io\">API</a>
      </div>
    </div>
  </body>
</html>
"""


class JokeHandler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self._serve(send_body=False)

    def do_GET(self):
        self._serve(send_body=True)

    def _serve(self, send_body: bool):
        if self.path != "/":
            self.send_error(404)
            return

        try:
            joke = fetch_joke()
            body = HTML_TEMPLATE.format(joke=escape_html(joke)).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()

            if send_body:
                self.wfile.write(body)
        except Exception:
            # Catch exceptions so the server can continue running
            print("[server] error while handling request:")
            traceback.print_exc()
            self.send_error(500)

    def log_message(self, format, *args):
        # Keep logs minimal
        print(f"[server] {self.address_string()} - {format % args}")


def escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )


def fetch_joke() -> str:
    conn = http.client.HTTPSConnection(API_HOST, timeout=10)
    conn.request("GET", API_PATH)
    response = conn.getresponse()

    if response.status != 200:
        return f"(unable to fetch joke: {response.status} {response.reason})"

    payload = response.read()
    try:
        data = json.loads(payload)
        return data.get("value", "(no joke found)")
    except Exception:
        return "(failed to parse response)"


def run_server(host: str = "0.0.0.0", port: int = 5000):
    server = HTTPServer((host, port), JokeHandler)
    print(f"[server] Listening on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
