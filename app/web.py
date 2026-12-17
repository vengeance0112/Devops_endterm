"""Small WSGI app for the deployment and health-check demonstration."""

import json
import os
from html import escape


def application(environ, start_response):
    path = environ["PATH_INFO"]
    method = environ["REQUEST_METHOD"]
    if method not in ("GET", "HEAD"):
        status, content_type, body = "405 Method Not Allowed", "text/plain", "Use GET or HEAD.\n"
    elif path == "/health":
        status, content_type = "200 OK", "application/json"
        body = json.dumps({"status": "ok"}) + "\n"
    elif path == "/":
        name = escape(os.environ["APP_NAME"])
        status, content_type = "200 OK", "text/html"
        body = f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title>
<style>
body {{ font: 1.125rem/1.6 system-ui; max-width: 48rem; margin: 10vh auto; padding: 0 1.5rem; }}
h1 {{ line-height: 1.2; }}
</style>
<h1>{name}</h1>
<p>The application is running on Ubuntu WSL 2 behind nginx.</p>
<p><a href="/health">View application health</a></p>
</html>
"""
    else:
        status, content_type, body = "404 Not Found", "text/plain", "Page not found.\n"

    payload = body.encode("utf-8")
    headers = [("Content-Type", f"{content_type}; charset=utf-8"),
               ("Content-Length", str(len(payload)))]
    if status.startswith("405"):
        headers.append(("Allow", "GET, HEAD"))
    start_response(status, headers)
    return [b"" if method == "HEAD" else payload]
