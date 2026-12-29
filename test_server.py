from http.server import HTTPServer, BaseHTTPRequestHandler


class TestServer(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/insecure":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Insecure test page")

        elif self.path == "/secure":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Content-Security-Policy", "default-src 'self'")
            self.end_headers()
            self.wfile.write(b"Secure test page")

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Page not found")


server = HTTPServer(("127.0.0.1", 8000), TestServer)

print("Local test server is running...")
print("Insecure page: http://127.0.0.1:8000/insecure")
print("Secure page: http://127.0.0.1:8000/secure")

server.serve_forever()
