#!/usr/bin/env python3
"""Local-only server (127.0.0.1) with /Portfolio/ subpath + SPA fallback: python serve.py [port]"""
import os, sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
ROOT = os.path.dirname(os.path.abspath(__file__))
class H(SimpleHTTPRequestHandler):
    def send_head(self):
        if self.path == "/Portfolio":
            self.path = "/"
        elif self.path.startswith("/Portfolio/"):
            self.path = self.path[len("/Portfolio"):]
        if not os.path.exists(self.translate_path(self.path)) and "." not in self.path.rsplit("/", 1)[-1]:
            self.path = "/index.html"
        return super().send_head()
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); super().end_headers()
ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8779), partial(H, directory=ROOT)).serve_forever()
