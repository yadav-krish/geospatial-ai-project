from google.generativeai.types import Tool
import google.generativeai as genai

from Geospatial.geospatial_service import (
    calculate_buffer,
    perform_intersection,
    load_river,
    load_agricultural_land_data,
    calculate_area
)

# Define your geospatial tools/functions for the LLM
# This is how you tell the LLM what functions exist and how they work
genai.configure(api_key="AIzaSyBcrGJDW0kWQYku_tw2oh9lzJevMBlqs3M")
geospatial_tools = [
    Tool(
        function_declarations=[
            {
                "name": "calculate_buffer",
                "description": "Calculates a buffer zone around input geographical features.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "input_feature_type": {"type": "string", "description": "Type of input (e.g., 'point', 'line', 'polygon')"},
                        "coordinates": {"type": "array", "items": {"type": "number"}, "description": "Coordinates of the feature (e.g., [lon, lat])"},
                        "distance_km": {"type": "number", "description": "Buffer distance in kilometers"}
                    },
                    "required": ["input_feature_type", "coordinates", "distance_km"]
                }
            },
            {
                "name": "perform_intersection",
                "description": "Finds the overlapping areas between two geographical layers.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "layer1_name": {"type": "string", "description": "Name or ID of the first input layer"},
                        "layer2_name": {"type": "string", "description": "Name or ID of the second input layer"}
                    },
                    "required": ["layer1_name", "layer2_name"]
                }
            },
            {
                "name": "load_river",
                "description": "Loads a predefined river layer for analysis.",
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
                "description": "Loads agricultural land use data for the region of interest",
                "parameters": {
                    "type": "object",
                    "properties": {
                    "bounding_box": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Bounding coordinates [minx, miny, maxx, maxy]"
                    }
                    }
                }
            },
            {
                "name": "calculate_area",
                "description": "Calculates the area of a geometry",
                "parameters": {
                    "type": "object",
                    "properties": {
                    "geometry": {
                        "type": "object",
                        "description": "Input geometry to measure"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["km²", "ha", "m²"],
                        "description": "Unit for area measurement"
                    }
                    },
                    "required": ["geometry"]
                }
            },
            # Add more tools as defined with your geospatial teammate
        ]
    )
]

user_query = "Find the agricultural area around the river Bharamaputra."
#isro_campus_coords = [77.5857, 12.9716] # Example coordinates for Bengaluru ISRO HQ

prompt_parts = [
    "You are an expert geospatial AI assistant for ISRO scientists.",
    "Your task is to break down complex natural language geospatial analysis requests into a step-by-step reasoning process (Chain-of-Thought) and then provide the exact sequence of geoprocessing tool calls in a structured JSON format.",
    "The JSON must have two top-level keys: 'thought_process' (an array of strings explaining your reasoning) and 'tool_calls' (an array of objects, where each object has 'tool_name' and 'parameters').",
    "Available Tools:",
    # The actual tool definitions are passed separately in the API call,
    # but mentioning them here helps reinforce the instruction.
    "  - calculate_buffer(input_feature_type, coordinates, distance_km)",
    "  - perform_intersection(layer1_name, layer2_name)",
    "  - get_layer_by_name(layer_name)",
    "  - load-river(river_name)"
    "  - load_agricultural_land_data()",
    "  - calculate_area(geometry)" # A utility tool to fetch predefined layers
    "",
    f"User Request: {user_query}"
]
# Assuming genai.configure() is done with your API key
model = genai.GenerativeModel('gemini-1.5-flash') # Or 'gemini-1.5-flash' etc.

response = model.generate_content(
    prompt_parts,
    tools=geospatial_tools, # THIS IS HOW YOU "LINK" YOUR TOOLS
    tool_config={
        "function_calling_config": {
            "mode": "auto"
        }
     } # Automatically decide if a tool should be called
)

# The LLM's response will contain "candidates"
# You need to check if it returned text, or tool calls
try:
    # If the LLM decided to call tools
    tool_call_response = response.candidates[0].content.parts[0].function_call
    print("LLM decided to call a tool!")
    print(f"Tool Name: {tool_call_response.name}")
    print(f"Parameters: {tool_call_response.args}") # This will be the dictionary of parameters

    # If you instructed it to output full JSON with CoT and tool calls:
    # You might need to parse the raw text output if it's not directly a function_call object
    # This is where iteration comes in. Sometimes LLMs give direct function_call, sometimes raw JSON string.
    # If it's a raw JSON string, you'll use json.loads()
    # For this hackathon, just getting a valid JSON string output is a great start.
    print("\nFull raw response content (for manual JSON parsing if needed):")
    print(response.text) # This might contain the JSON string you designed

except AttributeError:
    # If the LLM responded with just text (e.g., it didn't find a tool call appropriate)
    print("LLM responded with text, not a tool call:")
    print(response.text)