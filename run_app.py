import http.server
import socketserver
import webbrowser
import os
import time

PORT = 8000

Handler = http.server.SimpleHTTPRequestHandler
Handler.extensions_map.update({
    ".js": "application/javascript",
})

print(f"Starting Habit Tracker on http://localhost:{PORT}")
print("Opening browser...")

try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        # Open browser to login page after a slight delay to ensure server is ready
        webbrowser.open(f'http://localhost:{PORT}/login.html')
        print("Server running. Press Ctrl+C to stop.")
        httpd.serve_forever()
except OSError:
    print(f"Port {PORT} is busy. Trying {PORT+1}...")
    with socketserver.TCPServer(("", PORT+1), Handler) as httpd:
        webbrowser.open(f'http://localhost:{PORT+1}/login.html')
        print(f"Server running on port {PORT+1}. Press Ctrl+C to stop.")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
