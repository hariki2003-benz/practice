from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import html

"""
Simple HTTP server that displays student data taken from query parameters.

Save as: .vscode/main.py
Run (Windows PowerShell):
    python .vscode\main.py

Example:
    http://localhost:8000/?name=Alice&age=21&city=Seattle&degree=BSc
"""


HOST = "0.0.0.0"
PORT = 8000

class StudentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        def get_param(key, default="Unknown"):
            return html.escape(params.get(key, [default])[0])

        name = get_param("name", "Hannah")
        age = get_param("age", "22")
        city = get_param("city", "Gotham")
        degree = get_param("degree", "MBBS")

        name = get_param("name", "Hiroshi")
        age = get_param("age", "24")
        city = get_param("city", "Tokyo")
        degree = get_param("degree", "Inventor")

        content = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Student Info</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 2rem; }}
    table {{ border-collapse: collapse; width: 50%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
    th {{ background: #f5f5f5; }}
  </style>
</head>
<body>
  <h1>Student Information</h1>
  <table>
    <tr><th>Name</th><td>{name}</td></tr>
    <tr><th>Age</th><td>{age}</td></tr>
    <tr><th>City</th><td>{city}</td></tr>
    <tr><th>Degree</th><td>{degree}</td></tr>
  </table>
  <p>To change values, update the URL query string.
     <code>name=Alice&age=21&city=Seattle&degree=BSc</code>
  </p>
</body>
</html>"""

        encoded = content.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, format, *args):
        # keep logs concise and on one line
        print("%s - - [%s] %s" % (self.client_address[0], self.log_date_time_string(), format%args))

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), StudentHandler)
    print(f"Serving on http://localhost:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        server.server_close()