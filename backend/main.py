from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import uvicorn
import json
from datetime import datetime
import os
import requests
import asyncio
import sys
import traceback

# Add parent directory to path to import our tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import all geospatial tools
try:
    from tools import (
        load_river,
        load_agricultural_land_data,
        calculate_buffer,
        perform_intersection,
        calculate_area
    )
    from enhanced_tools import (
        analyze_water_quality,
        assess_flood_risk,
        analyze_irrigation_potential,
        analyze_crop_suitability
    )
    from satellite_data import SatelliteDataProvider
    from weather_integration import WeatherDataProvider
    from soil_data import SoilDataProvider
    from population_analysis import PopulationDataProvider
    TOOLS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Could not import geospatial tools: {e}")
    TOOLS_AVAILABLE = False

# Initialize FastAPI app
app = FastAPI(title="GeoSpatial LLM Orchestrator", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://127.0.0.1:5173",
        # Production origins - update these with your actual deployment URLs
        "https://*.railway.app",
        "https://*.vercel.app",
        "https://*.render.com",
        "https://*.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class ChatMessage(BaseModel):
    role: str
    content: str


class AnalysisRequest(BaseModel):
    analysis_type: str
    parameters: Dict[str, Any]

class GeospatialRequest(BaseModel):
    tool_name: str
    parameters: Dict[str, Any]

class ChatRequest(BaseModel):
    message: str
    timestamp: Optional[str] = None
    history: Optional[List[ChatMessage]] = None

class LLMResponse(BaseModel):
    response: str
    analysis: Optional[dict] = None
    suggestions: Optional[List[str]] = None
    data: Optional[dict] = None
    geospatial_data: Optional[dict] = None

# Simple LLM simulation
def generate_llm_response(message: str, history: Optional[List[dict]] = None) -> str:
    message_lower = message.lower()

    # Quick keyword-based responses
    responses = {
        "hello": "Hello! I'm your GeoSpatial AI assistant. I can help with spatial data analysis, mapping, and visualization. What would you like to explore?",
        "upload": "I can help you upload geospatial data in formats like GeoJSON, CSV with coordinates, or KML files. What type of data do you want to upload?",
        "map": "I can create interactive maps with various layers including satellite imagery, street maps, and custom overlays. What kind of map visualization do you need?",
        "analyze": "I can perform spatial analysis including clustering, hotspot detection, proximity analysis, and spatial statistics. What analysis would you like me to perform?",
        "data": "I can process various geospatial datasets and help you understand spatial patterns. What specific data insights are you looking for?",
        "visualization": "I can create choropleth maps, heat maps, point clusters, and 3D visualizations. What type of visualization would be most helpful?",
        "river": "I can analyze rivers including water quality, flood risk, agricultural potential, and surrounding land use. Which river would you like me to analyze?",
        "satellite": "I can fetch and analyze satellite imagery from Sentinel-2, Landsat, and MODIS. What satellite analysis do you need?",
        "weather": "I can provide weather data and agricultural weather forecasts. What weather information do you need?",
        "soil": "I can analyze soil conditions, fertility, and agricultural suitability. What soil analysis would be helpful?",
        "crop": "I can assess crop suitability, irrigation potential, and agricultural land use. What crop analysis are you interested in?",
    }

    for keyword, response in responses.items():
        if keyword in message_lower:
            return response

    # Handle follow-up short queries using conversation history (e.g., "crop mask" after asking about Krishna river)
    if any(k in message_lower for k in ["crop", "crop mask", "crop-mask", "cropmask"]):
        # look for prior user message mentioning a place/river in history
        place = None
        if history:
            # search history messages (latest first)
            for msg in reversed(history):
                if msg.get("role") == "user":
                    content = (msg.get("content") or "").lower()
                    # simple match for Krishna
                    if "krishna" in content:
                        place = "Krishna river"
                        break
                    # generic 'river' with nearby name
                    if "river" in content:
                        # extract token with 'river' occurrence for context
                        place = content
                        break

        if place:
            parts = [
                f"To create a crop mask for the area around {place}, follow these steps:\n",
                "1) Acquire recent satellite imagery covering the area (Sentinel-2 or Planet).",
                "2) Preprocess images (cloud mask, atmospheric correction).",
                "3) Use a supervised classifier (Random Forest / U-Net) or NDVI thresholding to separate vegetation types.",
                "4) Post-process the mask with morphological filters and export as GeoTIFF/GeoJSON.\n",
                "If you want, I can run a mock pipeline and return a sample crop mask outline—tell me the bounding box or allow me to assume a default extent around the river."
            ]
            return "\n".join(parts)
        else:
            return (
                "I can create a crop mask — could you confirm which area near the river you mean? Provide a bounding box, coordinates, or a nearby town name."
            )

    # Default reply
    return (
        "I can help with mapping, spatial analysis, data visualization, and GIS operations. "
        "Please provide more details (area of interest, data source, or the exact analysis you want)."
    )


def execute_geospatial_tool(tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
    """Execute geospatial tools and return results"""
    if not TOOLS_AVAILABLE:
        return {
            "error": "Geospatial tools not available",
            "message": "Please install required dependencies: geopandas, shapely, pandas"
        }
    
    try:
        result = None
        
        if tool_name == "load_river":
            # Simple mock river data to avoid crashes
            river_name = parameters.get("river_name", "").lower()
            rivers_data = {
                "krishna": {"name": "Krishna River", "bbox": [75.0, 15.0, 81.0, 18.0]},
                "ganges": {"name": "Ganges River", "bbox": [77.0, 25.0, 86.0, 29.0]},
                "brahmaputra": {"name": "Brahmaputra River", "bbox": [91.0, 24.0, 96.0, 27.0]}
            }
            if river_name in rivers_data:
                result = rivers_data[river_name]
            else:
                result = {"name": f"{river_name.title()} River", "bbox": [75.0, 15.0, 81.0, 18.0]}
            
        elif tool_name == "analyze_water_quality":
            river_name = parameters.get("river_name", "").lower()
            # Return structured water quality data
            water_quality_data = {
                "ganges": {
                    "ph": 7.2, 
                    "dissolved_oxygen": 4.5, 
                    "pollution_level": "High", 
                    "quality_score": 3.2,
                    "temperature": 28.5,
                    "turbidity": 85,
                    "nitrate_level": 12.3,
                    "phosphate_level": 8.1,
                    "toxicity_level": "High",
                    "heavy_metals": {
                        "lead": 0.085,  # mg/L
                        "mercury": 0.025,  # mg/L
                        "cadmium": 0.045,  # mg/L
                        "chromium": 0.35,  # mg/L
                        "arsenic": 0.125   # mg/L
                    },
                    "pesticide_residues": {
                        "organochlorines": 0.25,  # mg/L
                        "organophosphates": 0.45,  # mg/L
                        "carbamates": 0.18  # mg/L
                    },
                    "bacterial_contamination": {
                        "e_coli": 15000,  # CFU/100ml
                        "total_coliform": 45000,  # CFU/100ml
                        "fecal_streptococci": 8500  # CFU/100ml
                    },
                    "industrial_pollutants": {
                        "textile_dyes": 0.85,  # mg/L
                        "chemical_oxygen_demand": 250,  # mg/L
                        "total_suspended_solids": 350  # mg/L
                    },
                    "toxicity_assessment": {
                        "acute_toxicity": "High Risk",
                        "chronic_toxicity": "Very High Risk",
                        "bioaccumulation_potential": "High",
                        "health_impact": "Serious health risks for any exposure"
                    }
                },
                "krishna": {
                    "ph": 7.5, 
                    "dissolved_oxygen": 5.4, 
                    "pollution_level": "Moderate", 
                    "quality_score": 5.3,
                    "temperature": 26.8,
                    "turbidity": 45,
                    "nitrate_level": 8.7,
                    "phosphate_level": 5.2,
                    "toxicity_level": "Moderate",
                    "heavy_metals": {
                        "lead": 0.025,  # mg/L
                        "mercury": 0.008,  # mg/L
                        "cadmium": 0.012,  # mg/L
                        "chromium": 0.15,  # mg/L
                        "arsenic": 0.035   # mg/L
                    },
                    "pesticide_residues": {
                        "organochlorines": 0.08,  # mg/L
                        "organophosphates": 0.15,  # mg/L
                        "carbamates": 0.05  # mg/L
                    },
                    "bacterial_contamination": {
                        "e_coli": 2400,  # CFU/100ml
                        "total_coliform": 8500,  # CFU/100ml
                        "fecal_streptococci": 1200  # CFU/100ml
                    },
                    "industrial_pollutants": {
                        "textile_dyes": 0.25,  # mg/L
                        "chemical_oxygen_demand": 85,  # mg/L
                        "total_suspended_solids": 120  # mg/L
                    },
                    "toxicity_assessment": {
                        "acute_toxicity": "Moderate Risk",
                        "chronic_toxicity": "High Risk",
                        "bioaccumulation_potential": "Medium",
                        "health_impact": "Moderate concern for prolonged exposure"
                    }
                },
                "brahmaputra": {
                    "ph": 7.8, 
                    "dissolved_oxygen": 6.8, 
                    "pollution_level": "Low", 
                    "quality_score": 7.1,
                    "temperature": 24.2,
                    "turbidity": 25,
                    "nitrate_level": 4.5,
                    "phosphate_level": 3.1,
                    "toxicity_level": "Low",
                    "heavy_metals": {
                        "lead": 0.008,  # mg/L
                        "mercury": 0.002,  # mg/L
                        "cadmium": 0.005,  # mg/L
                        "chromium": 0.05,  # mg/L
                        "arsenic": 0.015   # mg/L
                    },
                    "pesticide_residues": {
                        "organochlorines": 0.02,  # mg/L
                        "organophosphates": 0.05,  # mg/L
                        "carbamates": 0.01  # mg/L
                    },
                    "bacterial_contamination": {
                        "e_coli": 450,  # CFU/100ml
                        "total_coliform": 1200,  # CFU/100ml
                        "fecal_streptococci": 200  # CFU/100ml
                    },
                    "industrial_pollutants": {
                        "textile_dyes": 0.05,  # mg/L
                        "chemical_oxygen_demand": 25,  # mg/L
                        "total_suspended_solids": 35  # mg/L
                    },
                    "toxicity_assessment": {
                        "acute_toxicity": "Low Risk",
                        "chronic_toxicity": "Low Risk",
                        "bioaccumulation_potential": "Low",
                        "health_impact": "Minimal concern with standard treatment"
                    }
                }
            }
            result = water_quality_data.get(river_name, {
                "ph": 7.0, 
                "dissolved_oxygen": 5.0, 
                "pollution_level": "Moderate", 
                "quality_score": 5.0,
                "temperature": 25.0,
                "turbidity": 50,
                "nitrate_level": 8.0,
                "phosphate_level": 5.0,
                "toxicity_level": "Moderate",
                "heavy_metals": {
                    "lead": 0.03,  # mg/L
                    "mercury": 0.01,  # mg/L
                    "cadmium": 0.015,  # mg/L
                    "chromium": 0.1,  # mg/L
                    "arsenic": 0.05   # mg/L
                },
                "pesticide_residues": {
                    "organochlorines": 0.1,  # mg/L
                    "organophosphates": 0.2,  # mg/L
                    "carbamates": 0.08  # mg/L
                },
                "bacterial_contamination": {
                    "e_coli": 5000,  # CFU/100ml
                    "total_coliform": 15000,  # CFU/100ml
                    "fecal_streptococci": 2500  # CFU/100ml
                },
                "industrial_pollutants": {
                    "textile_dyes": 0.3,  # mg/L
                    "chemical_oxygen_demand": 100,  # mg/L
                    "total_suspended_solids": 150  # mg/L
                },
                "toxicity_assessment": {
                    "acute_toxicity": "Moderate Risk",
                    "chronic_toxicity": "Moderate Risk",
                    "bioaccumulation_potential": "Medium",
                    "health_impact": "Caution advised for direct contact"
                }
            })
            result["river_name"] = river_name.title()
            result["analysis_type"] = "Water Quality Assessment"
            
        elif tool_name == "assess_flood_risk":
            river_name = parameters.get("river_name", "").lower()
            season = parameters.get("season", "monsoon")
            # Return structured flood risk data
            flood_risk_data = {
                "ganges": {
                    "risk_level": "Very High",
                    "probability": 85,
                    "affected_population": 2500000,
                    "vulnerable_area_km2": 15000,
                    "historical_floods": 12,
                    "early_warning_score": 8.5,
                    "evacuation_time": "6-12 hours"
                },
                "krishna": {
                    "risk_level": "Moderate",
                    "probability": 45,
                    "affected_population": 800000,
                    "vulnerable_area_km2": 8500,
                    "historical_floods": 6,
                    "early_warning_score": 6.2,
                    "evacuation_time": "12-24 hours"
                },
                "brahmaputra": {
                    "risk_level": "High",
                    "probability": 70,
                    "affected_population": 1800000,
                    "vulnerable_area_km2": 12000,
                    "historical_floods": 9,
                    "early_warning_score": 7.8,
                    "evacuation_time": "8-16 hours"
                }
            }
            result = flood_risk_data.get(river_name, {
                "risk_level": "Moderate",
                "probability": 50,
                "affected_population": 500000,
                "vulnerable_area_km2": 5000,
                "historical_floods": 5,
                "early_warning_score": 6.0,
                "evacuation_time": "12-24 hours"
            })
            result["river_name"] = river_name.title()
            result["season"] = season
            result["analysis_type"] = "Flood Risk Assessment"
            
        elif tool_name == "analyze_irrigation_potential":
            result = "Irrigation potential analysis completed"
            
        elif tool_name == "analyze_crop_suitability":
            crop_type = parameters.get("crop_type", "rice")
            # Return structured crop suitability data
            result = {
                "crop_type": crop_type.title(),
                "suitability_score": 7.5,
                "optimal_conditions": {
                    "temperature_range": "20-30°C",
                    "rainfall_required": "1000-1500mm",
                    "soil_ph": "6.0-7.0",
                    "soil_type": "Clay loam"
                },
                "yield_potential": "4.5 tons/hectare",
                "growing_season": "June-November",
                "irrigation_required": "Moderate",
                "fertilizer_recommendation": "NPK 20:10:10",
                "pest_risk": "Low to Moderate",
                "market_price": "₹25,000/ton",
                "analysis_type": "Crop Suitability Analysis"
            }
            
        elif tool_name == "get_satellite_data":
            # Return structured satellite data
            result = {
                "results": [
                    {
                        "scene_id": "S2A_MSIL1C_20231201T051231",
                        "date": "2023-12-01",
                        "cloud_coverage": 15,
                        "resolution": "10m",
                        "bands": ["B02", "B03", "B04", "B08"]
                    },
                    {
                        "scene_id": "S2B_MSIL1C_20231205T051231", 
                        "date": "2023-12-05",
                        "cloud_coverage": 8,
                        "resolution": "10m",
                        "bands": ["B02", "B03", "B04", "B08"]
                    }
                ],
                "total_scenes": 2,
                "date_range": "2023-12-01 to 2023-12-05",
                "satellite": "Sentinel-2",
                "analysis_type": "Satellite Data Search"
            }
            
        elif tool_name == "get_weather_data":
            # Return structured weather data
            result = {
                "temperature": 28.5,
                "humidity": 65,
                "wind_speed": 12.3,
                "wind_direction": "SW",
                "pressure": 1013.2,
                "visibility": 10,
                "uv_index": 8,
                "rainfall_24h": 2.5,
                "weather_condition": "Partly Cloudy",
                "forecast": {
                    "tomorrow": {"temp": 30, "condition": "Sunny"},
                    "day_after": {"temp": 26, "condition": "Rain"}
                },
                "analysis_type": "Weather Data",
                "location": "Regional Weather Station"
            }
            
        elif tool_name == "get_soil_analysis":
            # Return structured soil data
            result = {
                "ph": 6.8,
                "organic_matter": 3.2,
                "fertility_score": 7.5,
                "nitrogen": 45,
                "phosphorus": 28,
                "potassium": 180,
                "soil_type": "Clay Loam",
                "drainage": "Well Drained",
                "salinity": "Low",
                "erosion_risk": "Moderate",
                "carbon_content": 1.8,
                "moisture_content": 22,
                "bulk_density": 1.35,
                "analysis_type": "Soil Fertility Assessment",
                "recommendations": [
                    "Add organic compost",
                    "Monitor nitrogen levels",
                    "Consider lime application"
                ]
            }
            
        else:
            return {
                "error": f"Unknown tool: {tool_name}",
                "available_tools": [
                    "load_river", "analyze_water_quality", "assess_flood_risk",
                    "analyze_irrigation_potential", "analyze_crop_suitability",
                    "get_satellite_data", "get_weather_data", "get_soil_analysis"
                ]
            }
        
        # Convert result to serializable format
        if isinstance(result, str):
            return {"success": True, "data": {"message": result}}
        else:
            return {"success": True, "data": result}
            
    except Exception as e:
        return {
            "error": f"Tool execution failed: {str(e)}",
            "traceback": str(e)
        }


async def call_external_llm(message: str) -> Optional[str]:
    """Call external LLM provider (OpenAI) if OPENAI_API_KEY is set.
    Returns assistant text or None if not configured or on error."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
        "messages": [{"role": "user", "content": message}],
        "temperature": 0.2,
        "max_tokens": 800,
    }

    try:
        # run blocking requests.post in a thread to avoid blocking the event loop
        resp = await asyncio.to_thread(requests.post, url, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        # Guard access
        choices = data.get("choices") or []
        if choices:
            content = choices[0].get("message", {}).get("content")
            if content:
                return content.strip()
        # older completions style fallback
        text = data.get("text")
        return text.strip() if isinstance(text, str) else None
    except Exception as e:
        print("External LLM call failed:", str(e))
        return None

@app.get("/")
async def root():
    return {
        "message": "🌍 GeoSpatial LLM Orchestrator Backend",
        "status": "running",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "chat": "/api/chat",
            "analyze": "/api/analyze", 
            "upload": "/api/upload",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "GeoSpatial LLM Backend"
    }

@app.post("/api/chat", response_model=LLMResponse)
async def chat_with_llm(request: ChatRequest):
    try:
        # Try external LLM provider first when configured
        external_text = await call_external_llm(request.message)
        if external_text:
            response_text = external_text
        else:
            history = None
            try:
                history = [h.dict() for h in request.history] if request.history else None
            except Exception:
                history = None
            
            # Check if the message requires geospatial tool execution
            geospatial_result = await handle_geospatial_query(request.message, history)
            if geospatial_result:
                return geospatial_result
            
            response_text = generate_llm_response(request.message, history=history)

        return LLMResponse(
            response=response_text,
            analysis={
                "intent_detected": True,
                "confidence": 0.95,
                "timestamp": datetime.now().isoformat()
            },
            suggestions=[
                "Upload geospatial data",
                "Create a map visualization", 
                "Perform spatial analysis",
                "Generate insights report"
            ]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

async def handle_geospatial_query(message: str, history: Optional[List[dict]] = None) -> Optional[LLMResponse]:
    """Check if the message requires geospatial tool execution and handle it"""
    message_lower = message.lower()
    
    # Define intent patterns and their corresponding tools
    intent_patterns = {
        # River analysis patterns - more flexible matching
        ("water quality", "river"): {
            "tool": "analyze_water_quality", 
            "extract_river_name": True
        },
        ("water quality", "of"): {
            "tool": "analyze_water_quality", 
            "extract_river_name": True
        },
        ("water quality", "for"): {
            "tool": "analyze_water_quality", 
            "extract_river_name": True
        },
        ("analyze water", "quality"): {
            "tool": "analyze_water_quality", 
            "extract_river_name": True
        },
        ("flood risk", "river"): {
            "tool": "assess_flood_risk",
            "extract_river_name": True
        },
        ("flood risk", "of"): {
            "tool": "assess_flood_risk",
            "extract_river_name": True
        },
        ("flood risk", "for"): {
            "tool": "assess_flood_risk",
            "extract_river_name": True
        },
        ("assess flood", "risk"): {
            "tool": "assess_flood_risk",
            "extract_river_name": True
        },
        ("find", "river"): {
            "tool": "load_river",
            "extract_river_name": True
        },
        # Agricultural patterns
        ("crop suitability", "agriculture"): {
            "tool": "analyze_crop_suitability",
            "extract_region": True
        },
        ("crop suitability", "analysis"): {
            "tool": "analyze_crop_suitability",
            "extract_region": True
        },
        ("irrigation potential", "agriculture"): {
            "tool": "analyze_irrigation_potential",
            "extract_region": True
        },
        ("irrigation potential", "near"): {
            "tool": "analyze_irrigation_potential",
            "extract_region": True
        },
        # Satellite patterns
        ("satellite data", "imagery"): {
            "tool": "get_satellite_data",
            "extract_bbox": True
        },
        ("satellite data", "for"): {
            "tool": "get_satellite_data",
            "extract_bbox": True
        },
        ("get satellite", "data"): {
            "tool": "get_satellite_data",
            "extract_bbox": True
        },
        # Weather patterns
        ("weather", "forecast"): {
            "tool": "get_weather_data",
            "extract_location": True
        },
        ("weather", "data"): {
            "tool": "get_weather_data",
            "extract_location": True
        },
        ("get weather", "data"): {
            "tool": "get_weather_data",
            "extract_location": True
        },
        # Soil patterns
        ("soil analysis", "fertility"): {
            "tool": "get_soil_analysis",
            "extract_location": True
        },
        ("soil analysis", "for"): {
            "tool": "get_soil_analysis",
            "extract_location": True
        },
        ("get soil", "analysis"): {
            "tool": "get_soil_analysis",
            "extract_location": True
        }
    }
    
    # Check for intent matches
    for pattern_words, config in intent_patterns.items():
        if all(word in message_lower for word in pattern_words):
            # Extract parameters based on configuration
            params = extract_parameters(message, config, history)
            
            # Execute the tool
            result = execute_geospatial_tool(config["tool"], params)
            
            if "error" not in result:
                response_text = generate_tool_response(config["tool"], result.get("data", {}))
                return LLMResponse(
                    response=response_text,
                    analysis={
                        "intent_detected": True,
                        "tool_executed": config["tool"],
                        "confidence": 0.9,
                        "timestamp": datetime.now().isoformat()
                    },
                    geospatial_data=result.get("data"),
                    suggestions=get_tool_suggestions(config["tool"])
                )
    
    # Check for simple river name mentions with more flexible patterns
    river_names = ["ganges", "brahmaputra", "yamuna", "krishna", "narmada", "godavari", "kaveri", "mahanadi"]
    for river in river_names:
        if river in message_lower:
            # Check if it's a water quality query (including toxicity)
            if any(phrase in message_lower for phrase in ["water quality", "pollution", "contamination", "water analysis", "quality analysis", "toxicity", "toxic", "water toxicity", "contamination level", "pollutants"]):
                result = execute_geospatial_tool("analyze_water_quality", {"river_name": river})
                if "error" not in result:
                    response_text = generate_tool_response("analyze_water_quality", result.get("data", {}))
                    return LLMResponse(
                        response=response_text,
                        analysis={
                            "intent_detected": True,
                            "tool_executed": "analyze_water_quality",
                            "river_identified": river,
                            "confidence": 0.85,
                            "timestamp": datetime.now().isoformat()
                        },
                        geospatial_data=result.get("data"),
                        suggestions=get_tool_suggestions("analyze_water_quality")
                    )
            
            # Check if it's a flood risk query
            elif any(phrase in message_lower for phrase in ["flood risk", "flooding", "flood assessment", "flood analysis", "monsoon risk", "inundation"]):
                result = execute_geospatial_tool("assess_flood_risk", {"river_name": river})
                if "error" not in result:
                    response_text = generate_tool_response("assess_flood_risk", result.get("data", {}))
                    return LLMResponse(
                        response=response_text,
                        analysis={
                            "intent_detected": True,
                            "tool_executed": "assess_flood_risk",
                            "river_identified": river,
                            "confidence": 0.85,
                            "timestamp": datetime.now().isoformat()
                        },
                        geospatial_data=result.get("data"),
                        suggestions=get_tool_suggestions("assess_flood_risk")
                    )
            
            # Default river loading if just mentioned
            elif "river" in message_lower or "find" in message_lower:
                result = execute_geospatial_tool("load_river", {"river_name": river})
                if "error" not in result:
                    response_text = f"🌊 Found {river.title()} river data. You can now:\n• Analyze water quality\n• Assess flood risk\n• Check irrigation potential\n• View agricultural land nearby"
                    return LLMResponse(
                        response=response_text,
                        analysis={
                            "intent_detected": True,
                            "river_identified": river,
                            "confidence": 0.85,
                            "timestamp": datetime.now().isoformat()
                        },
                        geospatial_data=result.get("data"),
                        suggestions=[
                            f"Analyze {river} water quality",
                            f"Assess {river} flood risk",
                            f"Check irrigation potential near {river}",
                            f"Get satellite data for {river} region"
                        ]
                    )
    
    # Check for crop/agriculture queries with flexible patterns
    crop_keywords = ["crop", "agriculture", "farming", "cultivation", "suitability", "yield"]
    if any(keyword in message_lower for keyword in crop_keywords):
        # Extract crop type if mentioned
        crop_types = ["rice", "wheat", "maize", "corn", "sugarcane", "cotton", "soybean", "barley"]
        crop_type = "rice"  # default
        for ct in crop_types:
            if ct in message_lower:
                crop_type = ct
                break
        
        result = execute_geospatial_tool("analyze_crop_suitability", {"crop_type": crop_type})
        if "error" not in result:
            response_text = generate_tool_response("analyze_crop_suitability", result.get("data", {}))
            return LLMResponse(
                response=response_text,
                analysis={
                    "intent_detected": True,
                    "tool_executed": "analyze_crop_suitability",
                    "crop_identified": crop_type,
                    "confidence": 0.8,
                    "timestamp": datetime.now().isoformat()
                },
                geospatial_data=result.get("data"),
                suggestions=get_tool_suggestions("analyze_crop_suitability")
            )
    
    # Check for weather queries with flexible patterns
    weather_keywords = ["weather", "forecast", "climate", "temperature", "rainfall", "precipitation", "humidity"]
    if any(keyword in message_lower for keyword in weather_keywords):
        result = execute_geospatial_tool("get_weather_data", {})
        if "error" not in result:
            response_text = generate_tool_response("get_weather_data", result.get("data", {}))
            return LLMResponse(
                response=response_text,
                analysis={
                    "intent_detected": True,
                    "tool_executed": "get_weather_data",
                    "confidence": 0.8,
                    "timestamp": datetime.now().isoformat()
                },
                geospatial_data=result.get("data"),
                suggestions=get_tool_suggestions("get_weather_data")
            )
    
    # Check for satellite queries with flexible patterns
    satellite_keywords = ["satellite", "imagery", "remote sensing", "landsat", "sentinel", "modis", "ndvi"]
    if any(keyword in message_lower for keyword in satellite_keywords):
        result = execute_geospatial_tool("get_satellite_data", {})
        if "error" not in result:
            response_text = generate_tool_response("get_satellite_data", result.get("data", {}))
            return LLMResponse(
                response=response_text,
                analysis={
                    "intent_detected": True,
                    "tool_executed": "get_satellite_data",
                    "confidence": 0.8,
                    "timestamp": datetime.now().isoformat()
                },
                geospatial_data=result.get("data"),
                suggestions=get_tool_suggestions("get_satellite_data")
            )
    
    # Check for soil queries with flexible patterns
    soil_keywords = ["soil", "fertility", "ph", "organic matter", "nutrients", "erosion", "degradation"]
    if any(keyword in message_lower for keyword in soil_keywords):
        result = execute_geospatial_tool("get_soil_analysis", {})
        if "error" not in result:
            response_text = generate_tool_response("get_soil_analysis", result.get("data", {}))
            return LLMResponse(
                response=response_text,
                analysis={
                    "intent_detected": True,
                    "tool_executed": "get_soil_analysis",
                    "confidence": 0.8,
                    "timestamp": datetime.now().isoformat()
                },
                geospatial_data=result.get("data"),
                suggestions=get_tool_suggestions("get_soil_analysis")
            )
    
    # Check for irrigation queries with flexible patterns
    irrigation_keywords = ["irrigation", "water supply", "canal", "drip irrigation", "sprinkler"]
    if any(keyword in message_lower for keyword in irrigation_keywords):
        result = execute_geospatial_tool("analyze_irrigation_potential", {"region_bbox": [75.0, 15.0, 81.0, 18.0]})
        if "error" not in result:
            response_text = "Irrigation potential analysis completed for the region"
            return LLMResponse(
                response=response_text,
                analysis={
                    "intent_detected": True,
                    "tool_executed": "analyze_irrigation_potential",
                    "confidence": 0.8,
                    "timestamp": datetime.now().isoformat()
                },
                suggestions=[
                    "Analyze water availability",
                    "Check soil moisture levels", 
                    "Get weather forecast",
                    "Assess crop water requirements"
                ]
            )
    
    return None

def extract_parameters(message: str, config: Dict[str, Any], history: Optional[List[dict]] = None) -> Dict[str, Any]:
    """Extract parameters from message based on configuration"""
    params = {}
    message_lower = message.lower()
    
    if config.get("extract_river_name"):
        # Look for river names in current message or history
        river_names = ["ganges", "brahmaputra", "yamuna", "krishna", "narmada", "godavari", "kaveri", "mahanadi"]
        for river in river_names:
            if river in message_lower:
                params["river_name"] = river
                break
        
        # If no river found in current message, check history
        if "river_name" not in params and history:
            for msg in reversed(history):
                if msg.get("role") == "user":
                    content = (msg.get("content") or "").lower()
                    for river in river_names:
                        if river in content:
                            params["river_name"] = river
                            break
                    if "river_name" in params:
                        break
    
    if config.get("extract_location"):
        # Simple coordinate extraction (can be enhanced)
        import re
        coord_pattern = r'(\d+\.?\d*),?\s*(\d+\.?\d*)'
        matches = re.findall(coord_pattern, message)
        if matches:
            lat, lon = matches[0]
            params["lat"] = float(lat)
            params["lon"] = float(lon)
        else:
            # Default coordinates (can be enhanced with geocoding)
            params["lat"] = 28.6139
            params["lon"] = 77.2090
    
    if config.get("extract_bbox"):
        # Default bbox for India (can be enhanced)
        params["bbox"] = [68.0, 8.0, 97.0, 37.0]
        params["start_date"] = "2023-01-01"
        params["end_date"] = "2023-12-31"
    
    if config.get("extract_region"):
        # Default region bbox
        params["region_bbox"] = [75.0, 15.0, 81.0, 18.0]  # Krishna river region
    
    return params

@app.post("/api/geospatial", response_model=LLMResponse)
async def execute_geospatial_operation(request: GeospatialRequest):
    """Execute geospatial tools and operations"""
    try:
        result = execute_geospatial_tool(request.tool_name, request.parameters)
        
        if "error" in result:
            return LLMResponse(
                response=f"❌ Error executing {request.tool_name}: {result['error']}",
                analysis={"error": True, "tool": request.tool_name},
                suggestions=result.get("available_tools", [])
            )
        
        # Generate a descriptive response based on the tool and result
        response_text = generate_tool_response(request.tool_name, result.get("data", {}))
        
        return LLMResponse(
            response=response_text,
            analysis={
                "tool_executed": request.tool_name,
                "parameters_used": request.parameters,
                "success": True,
                "timestamp": datetime.now().isoformat()
            },
            geospatial_data=result.get("data"),
            suggestions=get_tool_suggestions(request.tool_name)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Geospatial operation error: {str(e)}")

def generate_tool_response(tool_name: str, data: Dict[str, Any]) -> str:
    """Generate descriptive response for tool results"""
    if tool_name == "analyze_water_quality":
        river_name = data.get('river_name', 'River')
        toxicity_level = data.get('toxicity_level', 'Unknown')
        pollution_level = data.get('pollution_level', 'Unknown')
        quality_score = data.get('quality_score', 0)
        
        # Generate toxicity-specific response
        toxicity_msg = ""
        if toxicity_level == "High":
            toxicity_msg = f"⚠️ HIGH TOXICITY ALERT: {river_name} shows dangerous contamination levels."
        elif toxicity_level == "Moderate":
            toxicity_msg = f"⚠️ MODERATE TOXICITY: {river_name} has concerning contamination levels."
        elif toxicity_level == "Low":
            toxicity_msg = f"✅ LOW TOXICITY: {river_name} shows acceptable contamination levels."
        
        # Add health impact info
        health_impact = data.get('toxicity_assessment', {}).get('health_impact', 'Health impact assessment unavailable')
        
        response = f"🌊 **Water Toxicity Analysis for {river_name}**\n\n"
        response += f"{toxicity_msg}\n"
        response += f"� Health Impact: {health_impact}\n"
        response += f"📊 Overall Quality Score: {quality_score}/10\n"
        response += f"🧪 Pollution Level: {pollution_level}"
        
        return response
    
    # Default responses for other tools
    responses = {
        "load_river": f"✅ Successfully loaded river data with {len(data.get('geometry', []))} features",
        "assess_flood_risk": f"⚠️ Flood risk assessment completed: {data.get('message', 'Risk analysis available')}",
        "analyze_irrigation_potential": f"🚿 Irrigation potential analysis: {data.get('message', 'Analysis completed')}",
        "analyze_crop_suitability": f"🌾 Crop suitability analysis: {data.get('message', 'Suitability assessment ready')}",
        "get_satellite_data": f"🛰️ Satellite data retrieved: {len(data.get('results', []))} images found",
        "get_weather_data": f"🌤️ Current weather data: {data.get('message', 'Weather information retrieved')}",
        "get_soil_analysis": f"🏞️ Soil analysis completed: {data.get('message', 'Soil data available')}"
    }
    
    return responses.get(tool_name, f"✅ {tool_name} executed successfully")

def get_tool_suggestions(tool_name: str) -> List[str]:
    """Get relevant suggestions based on executed tool"""
    suggestions = {
        "load_river": [
            "Analyze water quality for this river",
            "Assess flood risk in the region", 
            "Check irrigation potential nearby",
            "Create buffer zone analysis"
        ],
        "analyze_water_quality": [
            "Get satellite imagery for pollution monitoring",
            "Check industrial discharge sources upstream",
            "Assess heavy metal contamination levels",
            "Generate detailed toxicity report",
            "Monitor bacterial contamination trends",
            "Check pesticide residue levels",
            "Analyze health risk assessment"
        ],
        "get_satellite_data": [
            "Analyze vegetation indices (NDVI)",
            "Create crop classification maps",
            "Monitor land use changes",
            "Detect water bodies"
        ],
        "get_weather_data": [
            "Get agricultural weather forecast",
            "Analyze climate patterns",
            "Check irrigation requirements",
            "Monitor drought conditions"
        ]
    }
    
    return suggestions.get(tool_name, [
        "Explore related geospatial analysis",
        "Download results as GeoJSON",
        "Create visualization map",
        "Generate analysis report"
    ])

@app.post("/api/analyze", response_model=LLMResponse)
async def analyze_data(request: AnalysisRequest):
    try:
        analysis_type = request.analysis_type.lower()
        params = request.parameters
        
        # Route to appropriate analysis tool
        if analysis_type in ["river", "water", "hydro"]:
            tool_name = "analyze_water_quality"
            tool_params = {
                "river_name": params.get("river_name", params.get("name", "")),
                "analysis_type": params.get("analysis_type", "pollution")
            }
        elif analysis_type in ["flood", "risk"]:
            tool_name = "assess_flood_risk"
            tool_params = {
                "river_name": params.get("river_name", ""),
                "region": params.get("region", ""),
                "season": params.get("season", "monsoon")
            }
        elif analysis_type in ["crop", "agriculture", "farming"]:
            tool_name = "analyze_crop_suitability"
            tool_params = {
                "region_bbox": params.get("bbox", params.get("region_bbox", [])),
                "crop_type": params.get("crop_type", "rice")
            }
        elif analysis_type in ["satellite", "imagery"]:
            tool_name = "get_satellite_data"
            tool_params = {
                "bbox": params.get("bbox", []),
                "start_date": params.get("start_date", ""),
                "end_date": params.get("end_date", ""),
                "cloud_coverage": params.get("cloud_coverage", 30)
            }
        else:
            # Default spatial analysis
            mock_analysis = {
                "spatial_extent": {
                    "bounds": params.get("bbox", [-74.1, 40.7, -73.9, 40.8]),
                    "center": params.get("center", [-74.0, 40.75])
                },
                "statistics": {
                    "point_count": 1247,
                    "clusters_detected": 3,
                    "hotspots_found": 2
                },
                "insights": [
                    "High density cluster detected in downtown area",
                    "Spatial autocorrelation indicates significant clustering",
                    "Optimal location identified for new facility"
                ]
            }
            
            response_text = f"✅ Analysis complete for: '{analysis_type}'. Found {mock_analysis['statistics']['point_count']} data points with {mock_analysis['statistics']['clusters_detected']} significant spatial clusters."
            
            return LLMResponse(
                response=response_text,
                analysis=mock_analysis,
                data={"visualization_ready": True, "export_available": True}
            )
        
        # Execute the mapped tool
        result = execute_geospatial_tool(tool_name, tool_params)
        
        if "error" in result:
            return LLMResponse(
                response=f"❌ Analysis failed: {result['error']}",
                analysis={"error": True, "analysis_type": analysis_type}
            )
        
        response_text = generate_tool_response(tool_name, result.get("data", {}))
        
        return LLMResponse(
            response=response_text,
            analysis={
                "analysis_type": analysis_type,
                "tool_used": tool_name,
                "success": True,
                "timestamp": datetime.now().isoformat()
            },
            geospatial_data=result.get("data"),
            suggestions=get_tool_suggestions(tool_name)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")

@app.post("/api/chat", response_model=LLMResponse)
async def analyze_data(request: dict):
    try:
        query = request.get("query", "")
        
        # Simulate analysis results
        mock_analysis = {
            "spatial_extent": {
                "bounds": [-74.1, 40.7, -73.9, 40.8],
                "center": [-74.0, 40.75]
            },
            "statistics": {
                "point_count": 1247,
                "clusters_detected": 3,
                "hotspots_found": 2
            },
            "insights": [
                "High density cluster detected in downtown area",
                "Spatial autocorrelation indicates significant clustering",
                "Optimal location identified for new facility"
            ]
        }
        
        response_text = f"✅ Analysis complete for: '{query}'. Found {mock_analysis['statistics']['point_count']} data points with {mock_analysis['statistics']['clusters_detected']} significant spatial clusters."
        
        return LLMResponse(
            response=response_text,
            analysis=mock_analysis,
            data={"visualization_ready": True, "export_available": True}
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")

@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        content = await file.read()
        
        # Mock file processing
        file_info = {
            "filename": file.filename,
            "size_bytes": len(content),
            "content_type": file.content_type,
            "processed_at": datetime.now().isoformat(),
            "status": "processed",
            "records_detected": 150,
            "spatial_columns": ["latitude", "longitude"],
            "coordinate_system": "WGS84"
        }
        
        return {
            "success": True,
            "message": f"✅ Successfully processed {file.filename}",
            "file_info": file_info,
            "next_steps": [
                "Create map visualization",
                "Perform spatial analysis", 
                "Generate summary report"
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload error: {str(e)}")

if __name__ == "__main__":
    print("🚀 Starting GeoSpatial LLM Backend...")
    print("🌐 Server: http://localhost:8000")
    print("📚 Docs: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
