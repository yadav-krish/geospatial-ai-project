from google.generativeai.types import Tool
import google.generativeai as genai
import json
import os

from Geospatial.geospatial_service import execute_tool

# Configure Gemini - use environment variable for security
api_key = os.getenv("GEMINI_API_KEY", "AIzaSyBcrGJDW0kWQYku_tw2oh9lzJevMBlqs3M")  # fallback for now
genai.configure(api_key=api_key)
# Define the available geospatial tools for Gemini
geospatial_tools = [
    Tool(
        function_declarations=[
            {
                "name": "load_river",
                "description": "Loads river geometry by name from local data.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "river_name": {"type": "string", "description": "Name of the river to analyze"}
                    },
                    "required": ["river_name"]
                }
            },
            {
                "name": "load_agricultural_land_data",
                "description": "Loads agricultural land polygons within a bounding box.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "bounding_box": {
                            "type": "array",
                            "items": {"type": "number"},
                            "description": "Bounding coordinates [minx, miny, maxx, maxy]"
                        }
                    },
                    "required": ["bounding_box"]
                }
            },
            {
                "name": "calculate_buffer",
                "description": "Creates a buffer around a geographical feature.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "input_feature_type": {"type": "string", "description": "Type of input (e.g., 'point', 'line', 'polygon')"},
                        "coordinates": {"type": "array", "items": {"type": "number"}, "description": "Coordinates of the feature"},
                        "distance_km": {"type": "number", "description": "Buffer distance in kilometers"}
                    },
                    "required": ["input_feature_type", "coordinates", "distance_km"]
                }
            },
            {
                "name": "perform_intersection",
                "description": "Finds overlapping areas between two geographical layers.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "layer1_path": {"type": "string", "description": "Path to the first layer"},
                        "layer2_path": {"type": "string", "description": "Path to the second layer"}
                    },
                    "required": ["layer1_path", "layer2_path"]
                }
            },
            {
                "name": "calculate_area",
                "description": "Calculates the area of a geometry.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "geometry": {"type": "object", "description": "Input geometry to measure"},
                        "unit": {"type": "string", "enum": ["km²", "ha", "m²"], "description": "Unit for area measurement"}
                    },
                    "required": ["geometry"]
                }
            }
        ]
    )
]

def main():
    print("🌍 Geospatial LLM Orchestrator")
    print("=" * 40)
    
    user_query = input("Enter your geospatial query: ")

    prompt_parts = [
        "You are an expert geospatial AI assistant for ISRO scientists.",
        "Break down complex geospatial requests into step-by-step reasoning, then provide tool calls.",
        "Available tools: load_river, load_agricultural_land_data, calculate_buffer, perform_intersection, calculate_area",
        f"User Request: {user_query}"
    ]

    model = genai.GenerativeModel('gemini-1.5-flash')

    try:
        response = model.generate_content(
            prompt_parts,
            tools=geospatial_tools,
            tool_config={"function_calling_config": {"mode": "ANY"}}
        )

        # Check if LLM wants to call a tool
        tool_call = None
        if response.candidates and response.candidates[0].content.parts:
            for part in response.candidates[0].content.parts:
                if hasattr(part, 'function_call') and part.function_call.name:
                    tool_call = part.function_call
                    break
        
        if tool_call:
            tool_name = tool_call.name
            tool_args = {}
            if tool_call.args:
                # Convert protobuf args to dict
                for key, value in tool_call.args.items():
                    tool_args[key] = value
            
            print(f"\n🔧 Calling tool: {tool_name}")
            print(f"📋 Parameters: {tool_args}")
            
            try:
                # Execute the tool
                result = execute_tool(tool_name, tool_args)
                print(f"\n✅ Result:\n{result}")
            except Exception as e:
                print(f"\n❌ Tool execution error: {e}")
            
        else:
            print("💬 LLM Response:")
            print("No function call found in response")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()