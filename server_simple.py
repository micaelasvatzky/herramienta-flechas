import json
import http.server
import socketserver
import urllib.parse
from pathlib import Path

# Variables globales para almacenar el estado
ultima_flecha = None
historial_flechas = []

class ArrowHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/set_arrow':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            global ultima_flecha, historial_flechas
            arrow = data.get('arrow')
            
            if arrow in ['up', 'down', 'left', 'right']:
                ultima_flecha = arrow
                historial_flechas.append(arrow)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
                self.send_header('Access-Control-Allow-Headers', 'Content-Type')
                self.end_headers()
                
                response = json.dumps({'success': True, 'arrow': arrow})
                self.wfile.write(response.encode())
            else:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = json.dumps({'error': 'Invalid arrow'})
                self.wfile.write(response.encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_GET(self):
        if self.path == '/get_arrow':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = json.dumps({
                'arrow': ultima_flecha,
                'historial': historial_flechas
            })
            self.wfile.write(response.encode())
        elif self.path == '/':
            self.path = '/usuario.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        elif self.path in ['/usuario', '/anfitrion']:
            # Redirigir a los archivos HTML
            if self.path == '/usuario':
                self.path = '/usuario.html'
            else:
                self.path = '/anfitrion.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        else:
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == '__main__':
    PORT = 5000
    
    with socketserver.TCPServer(("", PORT), ArrowHandler) as httpd:
        print(f"🚀 Servidor iniciado en http://localhost:{PORT}")
        print(f"📱 Página de usuario: http://localhost:{PORT}/")
        print(f"🖥️  Pantalla anfitriona: http://localhost:{PORT}/anfitrion")
        print("⏹️  Presiona Ctrl+C para detener el servidor")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Servidor detenido")
            httpd.shutdown()
