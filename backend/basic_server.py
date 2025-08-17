from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
from datetime import datetime

class GeoSpatialHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        if self.path == '/':
            response = {"message": "GeoSpatial LLM Backend", "status": "running"}
        elif self.path == '/health':
            response = {"status": "healthy", "timestamp": datetime.now().isoformat()}
        else:
            response = {"error": "Not found"}
            
        self.wfile.write(json.dumps(response).encode())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        try:
            data = json.loads(post_data.decode('utf-8'))
            message = data.get('message', '').lower()
            
            if "hello" in message:
                response_text = "Hello! I'm your GeoSpatial AI assistant ready to help with mapping and analysis."
            elif "map" in message:
                response_text = "I can create interactive maps and spatial visualizations for your data."
            else:
                response_text = f"I received your message: '{data.get('message', '')}'. I'm here to help with geospatial tasks!"
                
            response = {"response": response_text}
        except:
            response = {"response": "I'm ready to help with geospatial analysis!"}
            
        self.wfile.write(json.dumps(response).encode())

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8000), GeoSpatialHandler)
    print("🚀 Basic GeoSpatial Server running on http://localhost:8000")
    print("🔍 Health check: http://localhost:8000/health")
    print("💬 Chat endpoint: POST to http://localhost:8000/api/chat")
    server.serve_forever()
