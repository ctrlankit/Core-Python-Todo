import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from controllers.task_controller import (
    task_controller,
)

controller = task_controller()  # create instance


class handler(BaseHTTPRequestHandler):

    def set_header(self, code=200, content_type="application/json"):
        """Set HTTP response headers"""
        self.send_response(code)
        self.send_header("Content-type", content_type)
        self.end_headers()

    def do_GET(self):
        """Handle GET requests"""
        if self.path == "/":
            self.set_header(200, "text/html")
            with open("views/index.html", "rb") as f:
                self.wfile.write(f.read())

        elif self.path == "/script.js":
            self.set_header(200, "application/javascript")
            with open("views/scripts/script.js", "rb") as f:
                self.wfile.write(f.read())

        elif self.path == "/all/tasks":
            tasks = controller.get_tasks()  # returns a list of dicts
            self.set_header(200, "application/json")
            self.wfile.write(json.dumps(tasks).encode("utf-8"))

        elif self.path.startswith("/task/detail/"):
            task_id = self.path.split("/task/detail/")[1]
            task = controller.get_task_detail(task_id)
            self.set_header(200, "application/json")
            self.wfile.write(json.dumps(task).encode("utf-8"))

        else:
            self.set_header(404, "text/html")
            self.wfile.write(b"<h1>404 Not Found</h1>")

    def do_POST(self):
        if self.path == "/create/task":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length).decode()  # decode bytes to str

            # Parse URL-encoded form data
            data = parse_qs(post_data)
            title = data.get("title", [""])[0]
            description = data.get("description", [""])[0]

            # Call your controller to create task
            task = controller.create_task(title, description)

            # Respond with simple HTML or redirect
            self.send_response(303)  # 303 redirect after POST
            self.send_header("Location", "/")  # redirect back to main page
            self.end_headers()

        elif self.path.startswith("/update/task"):
            task_id = self.path.split("/update/task/")[1]
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length).decode()  # decode bytes to str

            # Parse URL-encoded form data
            data = parse_qs(post_data)
            title = data.get("title", [""])[0]
            description = data.get("description", [""])[0]

            # Call your controller to update task
            task = controller.update_task(task_id, title, description)
            self.set_header(200, "application/json")
            self.wfile.write(json.dumps(task).encode("utf-8"))

        else:
            self.set_header(404)
            self.wfile.write(b"<h1>404 Not Found</h1>")

    def do_DELETE(self):
        if self.path.startswith("/delete/task/"):
            task_id = self.path.split("/delete/task/")[1]
            task = controller.delete_task(task_id)
            self.set_header(200, "application/json")
            self.wfile.write(json.dumps(task).encode("utf-8"))
        else:
            self.set_header(404)
            self.wfile.write(b"<h1>404 Not Found</h1>")


def run(server_class=HTTPServer, handler_class=handler, port=8000):
    server_address = ("", port)
    httpd = server_class(server_address, handler_class)
    print(f"Server running at http://localhost:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run()
