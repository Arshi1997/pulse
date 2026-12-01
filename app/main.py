import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer

ENV = os.getenv("APP_ENV", "unknown")
MSG = os.getenv("MESSAGE", "hello")

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            body, code = b"ok", 200
        else:
            body = json.dumps({"env": ENV, "message": MSG,
                               "pod": os.getenv("HOSTNAME")}).encode()
            code = 200
        self.send_response(code)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
