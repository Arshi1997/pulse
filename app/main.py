import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer

ENV = os.getenv("APP_ENV", "unknown")
MSG = os.getenv("MESSAGE", "hello")

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            body, code, content_type = b"ok", 200, "text/plain"
        else:
            body = json.dumps({"env": ENV, "message": MSG,
                               "pod": os.getenv("HOSTNAME")}).encode()
            code = 200
            content_type = "application/json"
        self.send_response(code)
        self.send_header("Content-type", content_type)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        if self.path == "/healthz":
            print(f"{self.address_string()} {self.command} {self.path}", flush=True)

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
