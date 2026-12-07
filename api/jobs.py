# Small HTTP server for search(): GET /jobs?city=Pune&q=analyst
# Run locally with: python api/jobs.py  (on Vercel the `handler` class is used)
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from jobfeed.feed import load, search

JOBS = load(os.path.join(ROOT, "data", "jobs.json"))


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path.rstrip("/") not in ("/jobs", "/api/jobs"):
            return self.send_json(404, {"error": "not found"})
        params = parse_qs(url.query)
        city = params.get("city", [None])[0]
        q = params.get("q", [None])[0]
        self.send_json(200, search(JOBS, city=city, role_contains=q))

    def send_json(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"running on http://localhost:{port}/jobs")
    HTTPServer(("", port), handler).serve_forever()
