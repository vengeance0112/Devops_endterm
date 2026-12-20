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
* {{ box-sizing: border-box }}
body {{ margin: 0; background: #f3f7f7; color: #172f3d; font: 1rem/1.55 system-ui, sans-serif }}
main {{ max-width: 65rem; margin: clamp(2rem, 7vw, 4.5rem) auto; padding: 0 1.25rem }}
h1 {{ margin: 0 0 .75rem; font-size: clamp(2rem, 5vw, 3.25rem); line-height: 1.1; letter-spacing: -.045em }}
p {{ color: #425c68; margin: 0 0 1rem }}
.flow {{ display: grid; grid-template-columns: 1fr 2.6rem 1fr 2.6rem 1fr; align-items: stretch; margin: 1.75rem 0 1.25rem }}
.node {{ min-width: 0; padding: 1rem; border: 1px solid #c8d9db; border-radius: .65rem; background: white }}
.node strong, .node span {{ display: block }}
.node strong {{ line-height: 1.2 }}
.node span {{ margin-top: .45rem; color: #425c68; font-size: .9rem }}
.node code {{ overflow-wrap: anywhere }}
.link {{ align-self: center; position: relative; height: 2px; background: #8aabab }}
.link::before {{
  content: ""; position: absolute; right: 2px; top: -3px; width: 6px; height: 6px;
  border-top: 2px solid #668e8e; border-right: 2px solid #668e8e; transform: rotate(45deg);
}}
.to-app::before, .to-response::before {{ right: auto; left: 2px; transform: rotate(225deg) }}
.turn::before {{ right: auto; left: -3px; top: auto; bottom: 2px; transform: rotate(135deg) }}
.link::after {{
  content: ""; position: absolute; top: -3px; left: var(--start, 0%); width: 8px; height: 8px;
  border-radius: 50%; background: #176b62; opacity: 0;
  animation: across 8s linear infinite var(--delay, 0s);
}}
.handoff {{ --delay: 1.35s }}
.turn {{ grid-area: 2 / 5; justify-self: center; width: 2px; height: 2rem; --delay: 2.7s }}
.turn::after {{ left: -3px; top: 0; animation-name: down }}
.gunicorn {{ grid-area: 3 / 5 }}
.to-app {{ grid-area: 3 / 4; --start: calc(100% - 8px); --end: 0%; --delay: 4.05s }}
.app {{ grid-area: 3 / 3 }}
.to-response {{ grid-area: 3 / 2; --start: calc(100% - 8px); --end: 0%; --delay: 5.4s }}
.response {{ grid-area: 3 / 1; background: #eaf4f1 }}
@keyframes across {{
  0% {{ left: var(--start, 0%); opacity: 0 }}
  2% {{ opacity: 1 }}
  15% {{ opacity: 1 }}
  17%, 100% {{ left: var(--end, calc(100% - 8px)); opacity: 0 }}
}}
@keyframes down {{
  0% {{ top: 0; opacity: 0 }}
  2% {{ opacity: 1 }}
  15% {{ opacity: 1 }}
  17%, 100% {{ top: calc(100% - 8px); opacity: 0 }}
}}
.actions {{ display: flex; flex-wrap: wrap; align-items: center; gap: .8rem 1.2rem }}
.health {{ padding: .55rem .85rem; border-radius: .4rem; background: #176b62; color: white }}
.motion {{ color: #425c68; font-size: .875rem }}
main:has(#pause:checked) .link::before {{
  content: ""; position: absolute; right: 2px; top: -3px; width: 6px; height: 6px;
  border-top: 2px solid #668e8e; border-right: 2px solid #668e8e; transform: rotate(45deg);
}}
.to-app::before, .to-response::before {{ right: auto; left: 2px; transform: rotate(225deg) }}
.turn::before {{ right: auto; left: -3px; top: auto; bottom: 2px; transform: rotate(135deg) }}
.link::after {{ animation-play-state: paused }}
@media (max-width: 45rem) {{
  .flow {{ grid-template-columns: 1fr }}
  .flow > * {{ grid-area: auto }}
  .link {{ width: 2px; height: 1.25rem; justify-self: center }}
  .link::before {{
  content: ""; position: absolute; right: 2px; top: -3px; width: 6px; height: 6px;
  border-top: 2px solid #668e8e; border-right: 2px solid #668e8e; transform: rotate(45deg);
}}
.to-app::before, .to-response::before {{ right: auto; left: 2px; transform: rotate(225deg) }}
.turn::before {{ right: auto; left: -3px; top: auto; bottom: 2px; transform: rotate(135deg) }}
.link::after {{ left: -3px; top: 0; animation-name: down }}
}}
@media (prefers-reduced-motion: reduce) {{
  .link::before {{
  content: ""; position: absolute; right: 2px; top: -3px; width: 6px; height: 6px;
  border-top: 2px solid #668e8e; border-right: 2px solid #668e8e; transform: rotate(45deg);
}}
.to-app::before, .to-response::before {{ right: auto; left: 2px; transform: rotate(225deg) }}
.turn::before {{ right: auto; left: -3px; top: auto; bottom: 2px; transform: rotate(135deg) }}
.link::after {{ animation: none }}
  .motion {{ display: none }}
}}
</style>
<main>
<h1>{name}</h1>
<p>Follow a request from Windows into Ubuntu WSL 2 and back to the browser.</p>
<section class="flow" aria-label="HTTP request and response path">
  <div class="node"><strong>Windows client</strong><span>The browser or curl sends <code>GET /health</code> to <code>127.0.0.1:80</code>.</span></div>
  <div class="link" aria-hidden="true"></div>
  <div class="node"><strong>WSL localhost forwarding</strong><span>Passes the Windows connection to the listener inside Ubuntu.</span></div>
  <div class="link handoff" aria-hidden="true"></div>
  <div class="node"><strong>nginx reverse proxy</strong><span>Receives HTTP on port 80 and opens a separate connection to <code>127.0.0.1:8000</code>.</span></div>
  <div class="link turn" aria-hidden="true"></div>
  <div class="node gunicorn"><strong>Gunicorn</strong><span>Listens on Ubuntu loopback and passes the request to the Python app through WSGI.</span></div>
  <div class="link to-app" aria-hidden="true"></div>
  <div class="node app"><strong>Python route</strong><span>Handles <code>/health</code> and creates an HTTP 200 response with a JSON body.</span></div>
  <div class="link to-response" aria-hidden="true"></div>
  <div class="node response"><strong>Response to Windows</strong><span>Gunicorn returns the result to nginx, which relays it to the original client.</span></div>
</section>
<div class="actions">
  <a class="health" href="/health">Check live health</a>
  <label class="motion"><input id="pause" type="checkbox"> Pause illustration</label>
</div>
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
