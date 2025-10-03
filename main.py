from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import mimetypes


hostName = "localhost"
serverPort = 8080


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            file_path = 'contacts.html'
        else:
            file_path = self.path.lstrip('/')

        full_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), file_path)

        if not os.path.exists(full_path):
            self.send_error(404, "File not found")
            return

        # mime_type, _ = mimetypes.guess_type(full_path)
        # if mime_type is None:
        #     mime_type = 'application/octet-stream'
        # self.send_response(200)
        # self.send_header('Content-type', mime_type)
        # self.end_headers()

        try:
            with open(full_path, 'rb') as file:
                content = file.read()
                self.wfile.write(content)
        except Exception as e:
            self.send_error(500, f"Server error: {str(e)}")


if __name__ == "__main__":
    server_address = ("", 8000)
    httpd =  HTTPServer((hostName, serverPort), MyHandler)
    print(f"http://{hostName}:{serverPort}")
    print("Сервер запущен")
    httpd.serve_forever()