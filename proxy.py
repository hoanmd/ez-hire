#!/usr/bin/env python3
"""
Simple OpenAI proxy for EZ Hire.
Forwards requests from the browser to OpenAI, adding the API key server-side.

Usage:
  python3 proxy.py YOUR_OPENAI_API_KEY
  python3 proxy.py  (will prompt for the key)
"""

import http.server
import json
import sys
import urllib.request
import urllib.error

PORT = 8788
OPENAI_URL = "https://api.openai.com/v1/chat/completions"

api_key = ""


class ProxyHandler(http.server.BaseHTTPRequestHandler):

    def do_OPTIONS(self):
        self._send_cors_headers(200)

    def do_POST(self):
        if self.path != "/proxy":
            self._send_cors_headers(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        req = urllib.request.Request(
            OPENAI_URL,
            data=body,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(req) as resp:
                response_body = resp.read()
            self._send_cors_headers(200)
            self.wfile.write(response_body)
        except urllib.error.HTTPError as e:
            error_body = e.read()
            self._send_cors_headers(e.code)
            self.wfile.write(error_body)
        except Exception as e:
            self._send_cors_headers(500)
            self.wfile.write(json.dumps({"error": {"message": str(e)}}).encode())

    def _send_cors_headers(self, status):
        self.send_response(status)
        self.send_header("Access-Control-Allow-Origin", "http://localhost:8787")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Content-Type", "application/json")
        self.end_headers()

    def log_message(self, format, *args):
        # Only log errors, not every request
        if args and str(args[1]) not in ("200", "204"):
            super().log_message(format, *args)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        api_key = sys.argv[1]
    else:
        try:
            import getpass
            api_key = getpass.getpass("Enter your OpenAI API key: ")
        except KeyboardInterrupt:
            print("\nCancelled.")
            sys.exit(0)

    if not api_key.strip():
        print("Error: API key is required.")
        sys.exit(1)

    api_key = api_key.strip()
    print(f"Proxy running on http://localhost:{PORT}/proxy")
    print("Keep this terminal open while using EZ Hire.")
    print("Press Ctrl+C to stop.\n")

    httpd = http.server.HTTPServer(("localhost", PORT), ProxyHandler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nProxy stopped.")
