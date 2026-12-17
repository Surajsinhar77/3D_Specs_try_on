"""Local server for the model viewer (2026-12-17). Python's built-in http.server takes file types from the Windows
registry, which on this PC serves .js as text/plain, so Chrome refuses the viewer's module scripts (found in a headless
run: "Failed to load module script ... MIME type of text/plain"). This server sets the types explicitly.
Serves the try-ON folder on 127.0.0.1 only (this computer). Usage: python serve.py [port]"""
import functools, http.server, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]          # the try-ON folder
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8796


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".mjs": "text/javascript", ".glb": "model/gltf-binary",
                      ".json": "application/json", ".html": "text/html"}


print(f"Model viewer server: http://127.0.0.1:{PORT} serving {ROOT} (this computer only). Close this window to stop.")
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Handler, directory=str(ROOT))).serve_forever()
