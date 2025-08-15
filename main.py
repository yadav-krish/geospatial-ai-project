from google.generativeai.types import Tool
import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from tools import (
    load_river,
    load_agricultural_land_data,
    calculate_buffer,
    perform_intersection,
    calculate_area
)

# Import enhanced tools
from enhanced_tools import (
    analyze_water_quality,
    assess_flood_risk,
    analyze_irrigation_potential,
    analyze_crop_suitability
)

from export_tools import (
    export_to_geojson,
    export_to_shapefile,
    create_interactive_map,
    batch_process_queries,
    generate_analysis_report
)

from api_integration import (
    APIIntegration,
    integrated_analysis
)

from performance_tools import (
    cached,
    parallel_process_regions,
    optimize_geodataframe,
    benchmark_performance,
    cache_manager
)

# Import new comprehensive data providers
from satellite_data import SatelliteDataProvider
from weather_integration import WeatherDataProvider
from soil_data import SoilDataProvider
from population_analysis import PopulationDataProvider

def execute_tool(tool_name: str, tool_args: dict):
    """Execute geospatial tools based on tool name and arguments"""
    if tool_name == "load_river":
        return load_river(tool_args.get("river_name"))

    elif tool_name == "load_agricultural_land_data":
        return load_agricultural_land_data(tool_args.get("bounding_box"))

    elif tool_name == "calculate_buffer":
        return calculate_buffer(
            tool_args.get("input_feature_type"),
            tool_args.get("coordinates"),
            tool_args.get("distance_km")
        )

    elif tool_name == "perform_intersection":
        return perform_intersection(
            tool_args.get("layer1"),
            tool_args.get("layer2")
        )

    elif tool_name == "calculate_area":
        return calculate_area(
            tool_args.get("geometry_gdf"),
            tool_args.get("unit", "km²")
        )
    
    elif tool_name == "find_agricultural_around_river":
        # Special combined function for your use case
        return find_agricultural_around_river(
            tool_args.get("river_name"),
            tool_args.get("buffer_distance_km", 10)
        )
    
    # Enhanced analysis tools
    elif tool_name == "analyze_water_quality":
        return analyze_water_quality(
            tool_args.get("river_name"),
            tool_args.get("analysis_type", "pollution")
        )
    
    elif tool_name == "assess_flood_risk":
        return assess_flood_risk(
            tool_args.get("river_name"),
            tool_args.get("region"),
            tool_args.get("season", "monsoon")
        )
    
    elif tool_name == "analyze_irrigation_potential":
        return analyze_irrigation_potential(
            tool_args.get("region_bbox"),
            tool_args.get("river_name")
        )
    
    elif tool_name == "analyze_crop_suitability":
        return analyze_crop_suitability(
            tool_args.get("region_bbox"),
            tool_args.get("crop_type", "rice")
        )
    
    elif tool_name == "integrated_analysis":
        return integrated_analysis(
            tool_args.get("river_name"),
            tool_args.get("analysis_type", "comprehensive")
        )
    
    # New comprehensive data analysis tools
    elif tool_name == "get_satellite_data":
        satellite_provider = SatelliteDataProvider()
        return satellite_provider.search_sentinel_data(
            tool_args.get("bbox"),
            tool_args.get("start_date"),
            tool_args.get("end_date"),
            tool_args.get("cloud_coverage", 30)
        )
    
    elif tool_name == "get_weather_data":
        weather_provider = WeatherDataProvider()
        return weather_provider.get_current_weather(
            tool_args.get("lat"),
            tool_args.get("lon"),
            tool_args.get("source", "openweather")
        )
    
    elif tool_name == "get_agricultural_weather":
        weather_provider = WeatherDataProvider()
        return weather_provider.get_agricultural_weather(
            tool_args.get("lat"),
            tool_args.get("lon"),
            tool_args.get("start_date"),
            tool_args.get("end_date")
        )
    
    elif tool_name == "get_soil_analysis":
        soil_provider = SoilDataProvider()
        return soil_provider.get_soil_fertility_assessment(
            tool_args.get("lat"),
            tool_args.get("lon")
        )
    
    elif tool_name == "get_soil_health":
        soil_provider = SoilDataProvider()
        return soil_provider.get_soil_health_indicators(
            tool_args.get("lat"),
            tool_args.get("lon")
        )
    
    elif tool_name == "get_population_density":
        population_provider = PopulationDataProvider()
        return population_provider.get_population_density(
            tool_args.get("lat"),
            tool_args.get("lon"),
            tool_args.get("radius_km", 10)
        )
    
    elif tool_name == "get_demographic_profile":
        population_provider = PopulationDataProvider()
        return population_provider.get_demographic_profile(
            tool_args.get("lat"),
            tool_args.get("lon"),
            tool_args.get("radius_km", 10)
        )
    
    elif tool_name == "get_comprehensive_analysis":
        api_integration = APIIntegration()
        return api_integration.get_comprehensive_location_data(
            tool_args.get("lat"),
            tool_args.get("lon"),
            tool_args.get("analysis_radius_km", 10)
        )
    
    elif tool_name == "export_results":
        # Handle export functionality
        gdf = tool_args.get("geodataframe")
        export_format = tool_args.get("format", "geojson")
        
        if export_format == "geojson":
            return export_to_geojson(gdf, tool_args.get("filename"))
        elif export_format == "shapefile":
            return export_to_shapefile(gdf, tool_args.get("filename"))
        else:
            return "❌ Unsupported export format"

    else:
        raise ValueError(f"Unknown tool name: {tool_name}")

@cached
def find_agricultural_around_river(river_name: str, buffer_distance_km: float = 10):
    """Find agricultural areas around a river - simplified workflow"""
    # Clean up river name (remove "river" if it's in the name)
    clean_river_name = river_name.replace(" river", "").replace(" River", "").strip()
    print(f"🔍 Finding agricultural areas around {clean_river_name} river...")
    
    # Step 1: Load river data
    river_gdf = load_river(clean_river_name)
    if river_gdf.empty:
        return "❌ River not found"
    
    # Step 2: Get the river's bounding box to search for agriculture
    river_bbox = river_gdf.iloc[0]['bbox']  # Get bbox from river data
    print(f"🗺️ Searching agricultural areas in river region...")
    
    # Step 3: Load agricultural data in the region
    agri_gdf = load_agricultural_land_data(river_bbox)
    
    # Step 4: Calculate total agricultural area
    if not agri_gdf.empty:
        # Convert to projected CRS for area calculation
        agri_projected = agri_gdf.to_crs(epsg=3857)  # Web Mercator for area calc
        total_area_m2 = agri_projected.geometry.area.sum()
        total_area_km2 = total_area_m2 / 1_000_000  # Convert to km²
        
        result = f"""
✅ Agricultural Analysis for {clean_river_name.title()} River:

📊 Summary:
• River: {clean_river_name.title()}
• Agricultural areas found: {len(agri_gdf)}
• Total agricultural area: {total_area_km2:.2f} km²
• Region analyzed: {river_bbox}

🌾 Agricultural Areas:
"""
        for i, farm in agri_gdf.iterrows():
            result += f"• {farm['name']}: {farm['area_hectares']} hectares\n"
        
        return result
    else:
        return f"❌ No agricultural areas found around {clean_river_name} river"

# Configure Gemini API
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set. Please add it to your .env file")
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
                        "layer1": {"type": "object", "description": "First GeoDataFrame layer"},
                        "layer2": {"type": "object", "description": "Second GeoDataFrame layer"}
                    },
                    "required": ["layer1", "layer2"]
                }
            },
            {
                "name": "calculate_area",
                "description": "Calculates the area of a geometry.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "geometry_gdf": {"type": "object", "description": "GeoDataFrame with geometry to measure"},
                        "unit": {"type": "string", "enum": ["km²", "ha", "m²"], "description": "Unit for area measurement"}
                    },
                    "required": ["geometry_gdf"]
                }
            },
            {
                "name": "find_agricultural_around_river",
                "description": "Find agricultural areas around a specific river. This is the main function for analyzing agriculture near rivers.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "river_name": {"type": "string", "description": "Name of the river to analyze"},
                        "buffer_distance_km": {"type": "number", "description": "Buffer distance in kilometers (optional, default 10km)"}
                    },
                    "required": ["river_name"]
                }
            },
            {
                "name": "analyze_water_quality",
                "description": "Analyze water quality parameters for a river including pH, pollution levels, and quality scores.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "river_name": {"type": "string", "description": "Name of the river to analyze"},
                        "analysis_type": {"type": "string", "description": "Type of analysis (pollution, chemical, biological)"}
                    },
                    "required": ["river_name"]
                }
            },
            {
                "name": "assess_flood_risk",
                "description": "Assess flood risk for areas around a river based on historical data and seasonal factors.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "river_name": {"type": "string", "description": "Name of the river to analyze"},
                        "region": {"type": "string", "description": "Specific region name (optional)"},
                        "season": {"type": "string", "description": "Season for analysis (monsoon, post-monsoon, winter, summer)"}
                    },
                    "required": ["river_name"]
                }
            },
            {
                "name": "analyze_irrigation_potential",
                "description": "Analyze irrigation potential for a given region based on soil, water, and climate factors.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "region_bbox": {"type": "array", "items": {"type": "number"}, "description": "Bounding box [minx, miny, maxx, maxy]"},
                        "river_name": {"type": "string", "description": "Associated river name (optional)"}
                    },
                    "required": ["region_bbox"]
                }
            },
            {
                "name": "analyze_crop_suitability",
                "description": "Analyze suitability of specific crops for a region based on climate and soil conditions.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "region_bbox": {"type": "array", "items": {"type": "number"}, "description": "Bounding box [minx, miny, maxx, maxy]"},
                        "crop_type": {"type": "string", "description": "Type of crop (rice, wheat, maize, cotton, sugarcane)"}
                    },
                    "required": ["region_bbox"]
                }
            },
            {
                "name": "integrated_analysis",
                "description": "Perform comprehensive analysis using weather, satellite, soil, and demographic data.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "river_name": {"type": "string", "description": "Name of the river to analyze"},
                        "analysis_type": {"type": "string", "description": "Type of integrated analysis"}
                    },
                    "required": ["river_name"]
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