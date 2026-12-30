"""Servidor local para ver las webs de los juegos como se verán subidas.

Uso (en esta carpeta):   python serve.py        -> http://localhost:8000/antena/ y /mokete/
                          python serve.py 9000   -> otro puerto
"""
import http.server
import os
import socketserver
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

os.chdir(os.path.dirname(os.path.abspath(__file__)))
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
    print(f"Sirviendo en http://localhost:{PORT}/antena/ y http://localhost:{PORT}/mokete/  (Ctrl+C para parar)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
