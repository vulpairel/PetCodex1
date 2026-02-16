from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


class SquareHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        number_raw = params.get("number", [""])[0]
        result = None
        error = ""

        if number_raw != "":
            try:
                number = float(number_raw)
                result = number**2
            except ValueError:
                error = "Please enter a valid number."

        html = f"""
<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>Square Calculator</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      max-width: 480px;
      margin: 2.5rem auto;
      line-height: 1.5;
      padding: 0 1rem;
    }}
    h1 {{ margin-bottom: 1rem; }}
    form {{ display: flex; gap: 0.5rem; margin-bottom: 1rem; }}
    input[type=number], input[type=text] {{
      flex: 1;
      padding: 0.5rem;
      font-size: 1rem;
    }}
    button {{
      padding: 0.5rem 1rem;
      font-size: 1rem;
      cursor: pointer;
    }}
    .error {{ color: #b42318; }}
    .result {{ font-weight: bold; color: #0c7a43; }}
  </style>
</head>
<body>
  <h1>Square Calculator</h1>
  <form method=\"get\" action=\"/\">
    <input name=\"number\" type=\"text\" placeholder=\"Enter a number\" value=\"{number_raw}\" />
    <button type=\"submit\">Square it</button>
  </form>
  {f'<p class="error">{error}</p>' if error else ''}
  {f'<p class="result">Result: {result}</p>' if result is not None else ''}
</body>
</html>
"""

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


def run(server_class=HTTPServer, handler_class=SquareHandler):
    server_address = ("", 8000)
    httpd = server_class(server_address, handler_class)
    print("Serving on http://localhost:8000")
    httpd.serve_forever()


if __name__ == "__main__":
    run()
