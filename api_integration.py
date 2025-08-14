import requests
import json
from datetime import datetime, timedelta
import numpy as np

class APIIntegration:
    """Integration with external APIs for real data"""
    
    def __init__(self):
        self.base_urls = {
            "weather": "https://api.openweathermap.org/data/2.5",
            "nasa": "https://api.nasa.gov",
            "sentinel": "https://scihub.copernicus.eu/dhus/api"
        }
    
    def get_weather_data(self, lat: float, lon: float, api_key: str = None):
        """Get weather data from OpenWeatherMap API"""
        print(f"🌤️ Fetching weather data for coordinates ({lat}, {lon})...")
        
        # Mock weather data (replace with real API call when you have API key)
        mock_weather = {
            "temperature": round(np.random.uniform(15, 35), 1),
            "humidity": np.random.randint(40, 90),
            "rainfall_mm": round(np.random.uniform(0, 50), 1),
            "wind_speed": round(np.random.uniform(5, 25), 1),
            "pressure": np.random.randint(980, 1020),
            "conditions": np.random.choice(["Clear", "Cloudy", "Rainy", "Partly Cloudy"]),
            "timestamp": datetime.now().isoformat()
        }
        
        if api_key:
            try:
                url = f"{self.base_urls['weather']}/weather"
                params = {
                    "lat": lat,
                    "lon": lon,
                    "appid": api_key,
                    "units": "metric"
                }
                response = requests.get(url, params=params, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    return {
                        "temperature": data["main"]["temp"],
                        "humidity": data["main"]["humidity"],
                        "pressure": data["main"]["pressure"],
                        "conditions": data["weather"][0]["description"],
                        "wind_speed": data["wind"]["speed"],
                        "timestamp": datetime.now().isoformat()
                    }
            except Exception as e:
                print(f"⚠️ API call failed, using mock data: {e}")
        
        return mock_weather
    
    def get_satellite_data(self, bbox: list, date_range: tuple = None):
        """Get satellite imagery data (mock implementation)"""
        print(f"🛰️ Fetching satellite data for bbox: {bbox}...")
        
        if date_range is None:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=30)
        else:
            start_date, end_date = date_range
        
        # Mock satellite data
        satellite_data = {
            "acquisition_date": end_date.strftime("%Y-%m-%d"),
            "cloud_coverage": np.random.randint(0, 30),
            "resolution_m": 10,
            "ndvi_average": round(np.random.uniform(0.2, 0.8), 3),
            "ndwi_average": round(np.random.uniform(-0.5, 0.5), 3),
            "land_surface_temp": round(np.random.uniform(20, 40), 1),
            "vegetation_health": np.random.choice(["Excellent", "Good", "Fair", "Poor"]),
            "water_stress_level": np.random.choice(["Low", "Moderate", "High"]),
            "source": "Mock Sentinel-2 Data"
        }
        
        return satellite_data
    
    def get_soil_data(self, lat: float, lon: float):
        """Get soil data from government APIs (mock implementation)"""
        print(f"🏞️ Fetching soil data for coordinates ({lat}, {lon})...")
        
        # Mock soil data based on location
        soil_types = ["Alluvial", "Red", "Black", "Laterite", "Desert", "Mountain"]
        soil_data = {
            "soil_type": np.random.choice(soil_types),
            "ph_level": round(np.random.uniform(5.5, 8.5), 1),
            "organic_carbon": round(np.random.uniform(0.3, 2.5), 2),
            "nitrogen_kg_ha": np.random.randint(150, 400),
            "phosphorus_kg_ha": np.random.randint(10, 50),
            "potassium_kg_ha": np.random.randint(80, 300),
            "drainage": np.random.choice(["Well drained", "Moderately drained", "Poorly drained"]),
            "erosion_risk": np.random.choice(["Low", "Moderate", "High"]),
            "fertility_rating": np.random.choice(["High", "Medium", "Low"]),
            "source": "Mock Government Soil Survey"
        }
        
        return soil_data
    
    def get_population_density(self, bbox: list):
        """Get population density data"""
        print(f"👥 Fetching population data for region...")
        
        # Calculate area for density calculation
        minx, miny, maxx, maxy = bbox
        area_km2 = (maxx - minx) * (maxy - miny) * 111 * 111
        
        # Mock population data
        total_population = np.random.randint(50000, 2000000)
        population_density = total_population / area_km2
        
        population_data = {
            "total_population": total_population,
            "population_density_per_km2": round(population_density, 2),
            "urban_percentage": round(np.random.uniform(20, 80), 1),
            "rural_percentage": round(100 - np.random.uniform(20, 80), 1),
            "literacy_rate": round(np.random.uniform(60, 95), 1),
            "main_occupation": np.random.choice(["Agriculture", "Services", "Manufacturing", "Mixed"]),
            "development_index": round(np.random.uniform(0.4, 0.8), 2),
            "source": "Mock Census Data"
        }
        
        return population_data

def integrated_analysis(river_name: str, analysis_type: str = "comprehensive"):
    """Perform integrated analysis using multiple data sources"""
    print(f"🔄 Performing integrated analysis for {river_name}...")
    
    # Initialize API integration
    api = APIIntegration()
    
    # Load river data
    from tools import load_river
    river_gdf = load_river(river_name)
    
    if river_gdf.empty:
        return "❌ River not found"
    
    # Get river bbox for data fetching
    bbox = river_gdf.iloc[0]['bbox']
    center_lat = (bbox[1] + bbox[3]) / 2
    center_lon = (bbox[0] + bbox[2]) / 2
    
    # Fetch integrated data
    weather_data = api.get_weather_data(center_lat, center_lon)
    satellite_data = api.get_satellite_data(bbox)
    soil_data = api.get_soil_data(center_lat, center_lon)
    population_data = api.get_population_density(bbox)
    
    # Comprehensive analysis
    result = f"""
🌍 Integrated Analysis for {river_name.title()} River:

📍 Location: [{center_lat:.2f}, {center_lon:.2f}]

🌤️ Current Weather:
• Temperature: {weather_data['temperature']}°C
• Humidity: {weather_data['humidity']}%
• Conditions: {weather_data['conditions']}
• Rainfall: {weather_data.get('rainfall_mm', 'N/A')} mm

🛰️ Satellite Analysis:
• NDVI (Vegetation): {satellite_data['ndvi_average']}
• NDWI (Water): {satellite_data['ndwi_average']}
• Cloud Coverage: {satellite_data['cloud_coverage']}%
• Vegetation Health: {satellite_data['vegetation_health']}

🏞️ Soil Analysis:
• Soil Type: {soil_data['soil_type']}
• pH Level: {soil_data['ph_level']}
• Fertility: {soil_data['fertility_rating']}
• Drainage: {soil_data['drainage']}

👥 Demographics:
• Population Density: {population_data['population_density_per_km2']}/km²
• Urban/Rural: {population_data['urban_percentage']}% / {population_data['rural_percentage']}%
• Main Occupation: {population_data['main_occupation']}

🎯 Integrated Insights:
"""
    
    # Generate insights based on combined data
    if satellite_data['ndvi_average'] > 0.6 and soil_data['fertility_rating'] == 'High':
        result += "✅ Excellent agricultural potential detected\n"
    elif weather_data['humidity'] > 70 and satellite_data['vegetation_health'] == 'Good':
        result += "✅ Good conditions for crop cultivation\n"
    else:
        result += "⚠️ Moderate agricultural conditions - optimization recommended\n"
    
    if population_data['population_density_per_km2'] > 500:
        result += "🏘️ High population density - water management critical\n"
    
    if soil_data['erosion_risk'] == 'High' and weather_data.get('rainfall_mm', 0) > 30:
        result += "⚠️ Erosion risk detected - soil conservation measures needed\n"
    
    result += f"\n📊 Analysis completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    return result
