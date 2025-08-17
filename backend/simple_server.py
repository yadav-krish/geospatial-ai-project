from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from datetime import datetime

app = FastAPI(title="GeoSpatial LLM Backend")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {
        "message": "🌍 GeoSpatial LLM Backend is running!", 
        "status": "online",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/chat")
def chat(request: ChatRequest):
    message = request.message.lower()
    
    if "hello" in message or "hi" in message:
        response = "Hello! I'm your GeoSpatial AI assistant. I can help you with spatial data analysis, mapping, and visualization."
    elif "map" in message:
        response = "I can help you create interactive maps and visualizations. What kind of map would you like to create?"
    elif "data" in message or "analyze" in message:
        response = "I can analyze geospatial data and identify patterns. What data would you like me to analyze?"
    elif "upload" in message:
        response = "I can process geospatial files like GeoJSON, CSV with coordinates, and KML files. What data do you want to upload?"
    else:
        response = f"I understand you said: '{request.message}'. I'm here to help with geospatial analysis and mapping tasks."
    
    return {"response": response}

def start_server():
    print("🚀 Starting GeoSpatial LLM Backend...")
    print("🌐 Server URL: http://localhost:8000")
    print("🌐 Alternative: http://127.0.0.1:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/health")
    print("💬 Chat endpoint: http://localhost:8000/api/chat")
    print("\n✅ Server starting...")
    
    try:
        uvicorn.run(
            app, 
            host="0.0.0.0", 
            port=8000, 
            log_level="info",
            reload=False  # Disable reload to avoid warnings
        )
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        print("💡 Try running on a different port:")
        print("   uvicorn simple_server:app --host 0.0.0.0 --port 8001")

if __name__ == "__main__":
    start_server()
