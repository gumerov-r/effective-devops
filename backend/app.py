from http.server import SimpleHTTPRequestHandler, HTTPServer

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Set response status code (200 OK)
        self.send_response(200)
        # Set headers
        self.send_header("Content-type", "text/html")
        self.end_headers()
        # Define the custom answer
        response_text = "Hello from Effective Mobile!"
        self.wfile.write(bytes(response_text, "utf8"))

def run():
    # Bind to 0.0.0.0 to be accessible outside the container
    server_address = ('0.0.0.0', 8080)
    httpd = HTTPServer(server_address, MyHandler)
    print("Server running on port 8080...")
    httpd.serve_forever()

if __name__ == "__main__":
    run()
