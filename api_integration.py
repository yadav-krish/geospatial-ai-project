import requests
import json
from datetime import datetime, timedelta
import numpy as np

# Import the new comprehensive data providers
from satellite_data import SatelliteDataProvider
from weather_integration import WeatherDataProvider
from soil_data import SoilDataProvider
from population_analysis import PopulationDataProvider

class APIIntegration:
    """Enhanced integration with real external APIs for comprehensive geospatial data"""
    
    def __init__(self, api_keys: dict = None):
        # Initialize all data providers
        self.satellite_provider = SatelliteDataProvider(api_keys)
        self.weather_provider = WeatherDataProvider(api_keys)
        self.soil_provider = SoilDataProvider(api_keys)
        self.population_provider = PopulationDataProvider(api_keys)
        
        self.base_urls = {
            "weather": "https://api.openweathermap.org/data/2.5",
            "nasa": "https://api.nasa.gov",
            "sentinel": "https://scihub.copernicus.eu/dhus/api",
            "usda_soil": "https://sdmdataaccess.sc.egov.usda.gov",
            "census": "https://api.census.gov/data",
            "worldbank": "https://api.worldbank.org/v2"
        }
    
    def get_comprehensive_location_data(self, lat: float, lon: float, 
                                      analysis_radius_km: float = 10) -> dict:
        """Get comprehensive data for a location including all data types"""
        print(f"🌍 Conducting comprehensive analysis for location ({lat}, {lon})")
        
        comprehensive_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_radius_km': analysis_radius_km,
            'analysis_timestamp': datetime.now().isoformat(),
            'satellite_data': {},
            'weather_data': {},
            'soil_data': {},
            'population_data': {},
            'integrated_assessment': {}
        }
        
        try:
            # Get satellite data
            print("📡 Fetching satellite data...")
            bbox = [lon - 0.1, lat - 0.1, lon + 0.1, lat + 0.1]
            comprehensive_data['satellite_data'] = {
                'sentinel_search': self.satellite_provider.search_sentinel_data(
                    bbox, 
                    (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d"),
                    datetime.now().strftime("%Y-%m-%d")
                ),
                'modis_ndvi': self.satellite_provider.get_modis_data(lat, lon, "MOD13Q1"),
                'landsat_scenes': self.satellite_provider.get_landsat_data(
                    int((180 + lon) / 6) + 1,  # Approximate path
                    int((90 - lat) / 6) + 1    # Approximate row
                )
            }
            
            # Get weather data
            print("🌤️ Fetching weather data...")
            comprehensive_data['weather_data'] = {
                'current_conditions': self.weather_provider.get_current_weather(lat, lon),
                'forecast': self.weather_provider.get_weather_forecast(lat, lon, 7),
                'agricultural_weather': self.weather_provider.get_agricultural_weather(
                    lat, lon,
                    (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d"),
                    datetime.now().strftime("%Y-%m-%d")
                ),
                'extreme_alerts': self.weather_provider.get_extreme_weather_alerts(lat, lon)
            }
            
            # Get soil data
            print("🏞️ Fetching soil data...")
            comprehensive_data['soil_data'] = {
                'soil_profile': self.soil_provider.get_soil_profile(lat, lon),
                'fertility_assessment': self.soil_provider.get_soil_fertility_assessment(lat, lon),
                'health_indicators': self.soil_provider.get_soil_health_indicators(lat, lon),
                'erosion_risk': self.soil_provider.get_soil_erosion_risk(lat, lon, 5.0)  # 5% slope
            }
            
            # Get population data
            print("👥 Fetching population data...")
            comprehensive_data['population_data'] = {
                'density_analysis': self.population_provider.get_population_density(lat, lon, analysis_radius_km),
                'demographic_profile': self.population_provider.get_demographic_profile(lat, lon, analysis_radius_km),
                'growth_analysis': self.population_provider.get_population_growth_analysis(lat, lon),
                'urban_planning': self.population_provider.get_urban_planning_analysis(lat, lon)
            }
            
            # Generate integrated assessment
            comprehensive_data['integrated_assessment'] = self._generate_integrated_assessment(
                comprehensive_data
            )
            
        except Exception as e:
            print(f"⚠️ Error in comprehensive data collection: {e}")
            comprehensive_data['error'] = str(e)
        
        return comprehensive_data
    
    def get_agricultural_suitability_analysis(self, lat: float, lon: float) -> dict:
        """Comprehensive agricultural suitability analysis using all data sources"""
        print(f"🌾 Conducting agricultural suitability analysis for ({lat}, {lon})")
        
        # Get relevant data from all providers
        soil_data = self.soil_provider.get_soil_fertility_assessment(lat, lon)
        weather_data = self.weather_provider.get_agricultural_weather(
            lat, lon,
            (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d"),
            datetime.now().strftime("%Y-%m-%d")
        )
        satellite_data = self.satellite_provider.get_modis_data(lat, lon, "MOD13Q1")
        
        # Analyze agricultural suitability
        suitability_analysis = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_date': datetime.now().isoformat(),
            'overall_suitability': 'Medium',
            'crop_recommendations': {},
            'limiting_factors': [],
            'enhancement_opportunities': [],
            'seasonal_recommendations': {},
            'risk_factors': []
        }
        
        # Assess soil suitability
        soil_limitations = []
        if soil_data['overall_fertility'] == 'Low':
            soil_limitations.append('Low soil fertility')
        if 'Acidic soil' in soil_data['limitations']:
            soil_limitations.append('Soil acidity issues')
        if 'Low nitrogen' in soil_data['limitations']:
            soil_limitations.append('Nitrogen deficiency')
        
        # Assess weather suitability
        weather_limitations = []
        total_precipitation = sum(day['precipitation'] for day in weather_data['daily_data'])
        if total_precipitation < 400:
            weather_limitations.append('Insufficient rainfall')
        elif total_precipitation > 2000:
            weather_limitations.append('Excessive rainfall')
        
        avg_temp = np.mean([day['temperature_max'] for day in weather_data['daily_data']])
        if avg_temp < 15:
            weather_limitations.append('Low temperatures')
        elif avg_temp > 35:
            weather_limitations.append('High temperatures')
        
        # Combine all limiting factors
        suitability_analysis['limiting_factors'] = soil_limitations + weather_limitations
        
        # Overall suitability assessment
        limitation_count = len(suitability_analysis['limiting_factors'])
        if limitation_count == 0:
            suitability_analysis['overall_suitability'] = 'High'
        elif limitation_count <= 2:
            suitability_analysis['overall_suitability'] = 'Medium'
        else:
            suitability_analysis['overall_suitability'] = 'Low'
        
        # Crop recommendations based on conditions
        suitability_analysis['crop_recommendations'] = self._generate_crop_recommendations(
            soil_data, weather_data, satellite_data
        )
        
        return suitability_analysis
    
    def get_environmental_monitoring_report(self, lat: float, lon: float) -> dict:
        """Generate comprehensive environmental monitoring report"""
        print(f"🌱 Generating environmental monitoring report for ({lat}, {lon})")
        
        # Collect environmental data
        soil_health = self.soil_provider.get_soil_health_indicators(lat, lon)
        contamination = self.soil_provider.get_soil_contamination_assessment(lat, lon)
        weather_extremes = self.weather_provider.get_extreme_weather_alerts(lat, lon)
        
        # Get satellite-based vegetation data
        satellite_data = self.satellite_provider.get_modis_data(lat, lon, "MOD13Q1")
        
        monitoring_report = {
            'location': {'lat': lat, 'lon': lon},
            'report_date': datetime.now().isoformat(),
            'environmental_status': 'Good',
            'soil_health_status': soil_health['health_rating'],
            'contamination_status': contamination['contamination_risk'],
            'vegetation_health': 'Good',
            'climate_risks': [],
            'monitoring_recommendations': [],
            'intervention_priorities': []
        }
        
        # Assess vegetation health from satellite data
        if 'pixel_values' in satellite_data:
            recent_ndvi = satellite_data['pixel_values'][-1]['ndvi'] if satellite_data['pixel_values'] else 0.5
            if recent_ndvi > 0.6:
                monitoring_report['vegetation_health'] = 'Excellent'
            elif recent_ndvi > 0.4:
                monitoring_report['vegetation_health'] = 'Good'
            elif recent_ndvi > 0.2:
                monitoring_report['vegetation_health'] = 'Fair'
            else:
                monitoring_report['vegetation_health'] = 'Poor'
        
        # Identify climate risks
        for alert in weather_extremes['active_alerts']:
            monitoring_report['climate_risks'].append({
                'type': alert['type'],
                'severity': alert['severity'],
                'recommendations': alert['recommendations']
            })
        
        # Generate monitoring recommendations
        recommendations = []
        if soil_health['health_rating'] in ['Poor', 'Fair']:
            recommendations.append('Implement soil health improvement measures')
        if contamination['contamination_risk'] == 'High':
            recommendations.append('Conduct soil remediation assessment')
        if monitoring_report['vegetation_health'] in ['Poor', 'Fair']:
            recommendations.append('Monitor vegetation stress factors')
        
        monitoring_report['monitoring_recommendations'] = recommendations
        
        return monitoring_report
    
    def _generate_integrated_assessment(self, comprehensive_data: dict) -> dict:
        """Generate integrated assessment from all data sources"""
        assessment = {
            'overall_condition': 'Good',
            'key_findings': [],
            'opportunities': [],
            'risks': [],
            'priority_actions': []
        }
        
        # Analyze key findings from each data source
        try:
            # Soil findings
            if comprehensive_data['soil_data']['fertility_assessment']['overall_fertility'] == 'High':
                assessment['key_findings'].append('Excellent soil fertility conditions')
                assessment['opportunities'].append('Suitable for high-value crop production')
            elif comprehensive_data['soil_data']['fertility_assessment']['overall_fertility'] == 'Low':
                assessment['key_findings'].append('Soil fertility requires improvement')
                assessment['priority_actions'].append('Implement soil fertility enhancement program')
            
            # Weather findings
            weather_data = comprehensive_data['weather_data']['current_conditions']
            if 'temperature' in weather_data and weather_data['temperature'] > 30:
                assessment['key_findings'].append('High temperature conditions observed')
                if 'High' in str(comprehensive_data['weather_data']['extreme_alerts']['risk_assessment']):
                    assessment['risks'].append('Heat stress risk for crops and livestock')
            
            # Population findings
            density_data = comprehensive_data['population_data']['density_analysis']
            if density_data['population_statistics']['population_density_per_km2'] > 500:
                assessment['key_findings'].append('High population density area')
                assessment['opportunities'].append('Strong market demand for agricultural products')
                assessment['risks'].append('Land competition and development pressure')
            
            # Overall condition assessment
            risk_count = len(assessment['risks'])
            if risk_count == 0:
                assessment['overall_condition'] = 'Excellent'
            elif risk_count <= 2:
                assessment['overall_condition'] = 'Good'
            elif risk_count <= 4:
                assessment['overall_condition'] = 'Fair'
            else:
                assessment['overall_condition'] = 'Poor'
                
        except Exception as e:
            assessment['key_findings'].append(f'Assessment generation error: {str(e)}')
        
        return assessment
    
    def _generate_crop_recommendations(self, soil_data: dict, weather_data: dict, satellite_data: dict) -> dict:
        """Generate specific crop recommendations based on integrated data"""
        recommendations = {}
        
        # Base recommendations on soil pH
        soil_ph = soil_data.get('soil_profile', {}).get('properties', {}).get('ph', 7.0)
        
        if 6.0 <= soil_ph <= 7.5:
            recommendations['highly_suitable'] = ['wheat', 'corn', 'soybeans']
        elif 5.5 <= soil_ph < 6.0:
            recommendations['highly_suitable'] = ['potatoes', 'blueberries', 'tea']
        elif soil_ph > 7.5:
            recommendations['highly_suitable'] = ['alfalfa', 'barley', 'sugar_beets']
        else:
            recommendations['highly_suitable'] = ['rice', 'cranberries']
        
        # Adjust based on weather patterns
        if weather_data and 'daily_data' in weather_data:
            avg_temp = np.mean([day.get('temperature_max', 25) for day in weather_data['daily_data']])
            total_rain = sum([day.get('precipitation', 0) for day in weather_data['daily_data']])
            
            if avg_temp > 30:
                recommendations['heat_tolerant'] = ['sorghum', 'millet', 'cotton']
            if total_rain > 1000:
                recommendations['water_loving'] = ['rice', 'sugarcane', 'vegetables']
            elif total_rain < 300:
                recommendations['drought_tolerant'] = ['millet', 'sorghum', 'barley']
        
        return recommendations
    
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
