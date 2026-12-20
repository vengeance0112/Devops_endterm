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
* {{ box-sizing:border-box }}
body {{ font:1rem/1.6 system-ui; color:#172f3d; background:#f3f7f7; margin:0 }}
main {{ max-width:55rem; padding:0 1.25rem; margin:clamp(2rem,8vw,5rem) auto }}
h1 {{ font-size:clamp(2rem,5vw,3.25rem); line-height:1.1; letter-spacing:-.04em }}
p {{ color:#425c68 }}
.flow {{ display:grid; grid-template-columns:1fr 2rem 1fr 2rem 1fr; align-items:center; margin:2rem 0 }}
.node {{ border:1px solid #cad9de; border-radius:.6rem; background:white; padding:1.1rem }}
.node span {{ display:block; margin-top:.4rem; font-size:.875rem; color:#425c68 }}
.link {{ height:2px; margin:0 .2rem; background:#87a9aa; position:relative }}
.link::after {{ content:""; position:absolute; top:-3px; width:8px; height:8px; background:#176b62; border-radius:50%; animation:packet 1.2s ease-in-out 4 }}
.link:nth-child(4)::after {{ animation-delay:.6s }}
@keyframes packet {{ from {{ left:0 }} to {{ left:calc(100% - 8px) }} }}
@media (max-width:40rem) {{
  .flow {{ grid-template-columns:1fr }}
  .link {{ height:1.3rem; width:2px; margin:0 auto }}
  .link::after {{ left:-3px; animation-name:down }}
}}
@keyframes down {{ from {{ top:0 }} to {{ top:calc(100% - 8px) }} }}
@media (prefers-reduced-motion:reduce) {{ .link::after {{ animation:none }} }}
a {{ display:inline-block; padding:.6rem 1rem; background:#176b62; color:white; border-radius:.45rem }}
</style>
<main>
<h1>{name}</h1>
<p>Follow an HTTP request from Windows to the Python app running on Ubuntu WSL 2.</p>
<section class="flow" aria-label="HTTP request path">
<div class="node"><strong>Windows client</strong><span>A browser or curl sends the request.</span></div>
<div class="link" aria-hidden="true"></div>
<div class="node"><strong>nginx · TCP 80</strong><span>The proxy forwards it to the backend.</span></div>
<div class="link" aria-hidden="true"></div>
<div class="node"><strong>Gunicorn · TCP 8000</strong><span>Calls the Python app on loopback.</span></div>
</section>
<p>The Python response returns through nginx. The moving dots illustrate the request path.</p>
<a href="/health">Check live health</a>
</main>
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
