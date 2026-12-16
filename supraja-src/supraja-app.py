from http.server import HTTPServer, BaseHTTPRequestHandler

class AssessmentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Intern Assessment</title>
        </head>
        <body>
            <h1>Intern Assessment — Supraja</h1>
            <p>Its running goissss!</p>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

server = HTTPServer(("0.0.0.0", 8080), AssessmentHandler)
print("Intern Assessment application running on port 8080")
server.serve_forever()
