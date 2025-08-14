import geopandas as gpd
from shapely.geometry import Point, LineString, Polygon
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

def analyze_water_quality(river_name: str, analysis_type: str = "pollution"):
    """Analyze water quality for a given river"""
    print(f"🌊 Analyzing water quality for {river_name} river...")
    
    # Load river data
    from tools import load_river
    river_gdf = load_river(river_name)
    
    if river_gdf.empty:
        return "❌ River not found"
    
    # Mock water quality data based on river
    water_quality_data = {
        "ganges": {"ph": 7.2, "dissolved_oxygen": 4.5, "pollution_level": "High", "quality_score": 3.2},
        "brahmaputra": {"ph": 7.8, "dissolved_oxygen": 6.8, "pollution_level": "Moderate", "quality_score": 6.1},
        "yamuna": {"ph": 6.9, "dissolved_oxygen": 3.2, "pollution_level": "Very High", "quality_score": 2.1},
        "krishna": {"ph": 7.5, "dissolved_oxygen": 5.4, "pollution_level": "Moderate", "quality_score": 5.3},
        "narmada": {"ph": 7.6, "dissolved_oxygen": 6.2, "pollution_level": "Low", "quality_score": 7.2},
        "godavari": {"ph": 7.4, "dissolved_oxygen": 5.8, "pollution_level": "Moderate", "quality_score": 5.9}
    }
    
    river_key = river_name.lower()
    quality_data = water_quality_data.get(river_key, {
        "ph": 7.0, "dissolved_oxygen": 5.0, "pollution_level": "Unknown", "quality_score": 5.0
    })
    
    result = f"""
🌊 Water Quality Analysis for {river_name.title()} River:

📊 Quality Metrics:
• pH Level: {quality_data['ph']}
• Dissolved Oxygen: {quality_data['dissolved_oxygen']} mg/L
• Pollution Level: {quality_data['pollution_level']}
• Overall Quality Score: {quality_data['quality_score']}/10

🚨 Assessment:
"""
    
    if quality_data['quality_score'] >= 7:
        result += "✅ Good water quality - Suitable for most uses\n"
    elif quality_data['quality_score'] >= 5:
        result += "⚠️ Moderate water quality - Requires treatment for drinking\n"
    else:
        result += "❌ Poor water quality - Significant pollution detected\n"
    
    result += f"\n📍 Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    
    return result


def assess_flood_risk(river_name: str, region: str = None, season: str = "monsoon"):
    """Assess flood risk for areas around a river"""
    print(f"🌧️ Assessing flood risk for {river_name} river...")
    
    from tools import load_river
    river_gdf = load_river(river_name)
    
    if river_gdf.empty:
        return "❌ River not found"
    
    # Mock flood risk data
    flood_risk_data = {
        "ganges": {"risk_level": "High", "flood_frequency": "Annual", "last_major_flood": "2020", "affected_area_km2": 15000},
        "brahmaputra": {"risk_level": "Very High", "flood_frequency": "Annual", "last_major_flood": "2022", "affected_area_km2": 25000},
        "yamuna": {"risk_level": "Moderate", "flood_frequency": "Every 3-5 years", "last_major_flood": "2019", "affected_area_km2": 8000},
        "krishna": {"risk_level": "Moderate", "flood_frequency": "Every 5-7 years", "last_major_flood": "2018", "affected_area_km2": 12000},
        "narmada": {"risk_level": "Low", "flood_frequency": "Every 10+ years", "last_major_flood": "2015", "affected_area_km2": 5000},
        "godavari": {"risk_level": "High", "flood_frequency": "Every 2-3 years", "last_major_flood": "2021", "affected_area_km2": 18000}
    }
    
    river_key = river_name.lower()
    risk_data = flood_risk_data.get(river_key, {
        "risk_level": "Unknown", "flood_frequency": "Unknown", "last_major_flood": "Unknown", "affected_area_km2": 0
    })
    
    # Seasonal adjustment
    risk_multiplier = {"monsoon": 1.5, "post-monsoon": 1.2, "winter": 0.8, "summer": 0.6}
    seasonal_factor = risk_multiplier.get(season, 1.0)
    
    result = f"""
🌧️ Flood Risk Assessment for {river_name.title()} River:

⚠️ Risk Level: {risk_data['risk_level']} (Season: {season.title()})
📊 Flood Statistics:
• Frequency: {risk_data['flood_frequency']}
• Last Major Flood: {risk_data['last_major_flood']}
• Potential Affected Area: {risk_data['affected_area_km2']:,} km²
• Seasonal Risk Factor: {seasonal_factor}x

🏘️ Vulnerable Areas:
• Low-lying agricultural lands
• Riverside settlements
• Urban drainage systems
• Transportation infrastructure

📋 Recommendations:
"""
    
    if risk_data['risk_level'] in ['Very High', 'High']:
        result += "🚨 Immediate flood preparedness required\n"
        result += "• Early warning systems activation\n"
        result += "• Evacuation route planning\n"
        result += "• Emergency shelter preparation\n"
    else:
        result += "ℹ️ Monitor weather conditions regularly\n"
        result += "• Maintain drainage systems\n"
        result += "• Update emergency contacts\n"
    
    return result


def analyze_irrigation_potential(region_bbox, river_name: str = None):
    """Analyze irrigation potential in a region"""
    print(f"🚜 Analyzing irrigation potential in region...")
    
    minx, miny, maxx, maxy = region_bbox
    area_km2 = (maxx - minx) * (maxy - miny) * 111 * 111  # Rough conversion to km²
    
    # Mock soil and climate data
    soil_quality = np.random.choice(['Excellent', 'Good', 'Fair', 'Poor'], 
                                   p=[0.2, 0.4, 0.3, 0.1])
    rainfall_mm = np.random.randint(600, 1500)
    water_availability = np.random.choice(['High', 'Moderate', 'Low'], 
                                         p=[0.3, 0.5, 0.2])
    
    # Calculate irrigation potential
    base_potential = area_km2 * 0.6  # 60% of area potentially irrigable
    
    # Adjust based on factors
    soil_factor = {'Excellent': 1.2, 'Good': 1.0, 'Fair': 0.8, 'Poor': 0.5}[soil_quality]
    water_factor = {'High': 1.2, 'Moderate': 1.0, 'Low': 0.6}[water_availability]
    
    irrigation_potential = base_potential * soil_factor * water_factor
    
    result = f"""
🚜 Irrigation Potential Analysis:

📍 Region: [{minx:.2f}, {miny:.2f}, {maxx:.2f}, {maxy:.2f}]
📊 Analysis Results:
• Total Area: {area_km2:.2f} km²
• Soil Quality: {soil_quality}
• Annual Rainfall: {rainfall_mm} mm
• Water Availability: {water_availability}
• Irrigation Potential: {irrigation_potential:.2f} km²

🌾 Crop Recommendations:
"""
    
    if rainfall_mm > 1200:
        result += "• Rice, Sugarcane, Jute (High water crops)\n"
    elif rainfall_mm > 800:
        result += "• Wheat, Maize, Cotton (Moderate water crops)\n"
    else:
        result += "• Millets, Pulses, Oilseeds (Low water crops)\n"
    
    result += f"\n💧 Water Management:\n"
    if water_availability == 'High':
        result += "• Surface irrigation systems recommended\n"
    elif water_availability == 'Moderate':
        result += "• Drip irrigation systems recommended\n"
    else:
        result += "• Rainwater harvesting essential\n"
    
    return result


def analyze_crop_suitability(region_bbox, crop_type: str = "rice"):
    """Analyze crop suitability for a specific region"""
    print(f"🌾 Analyzing {crop_type} suitability...")
    
    # Mock climate and soil data
    temperature_avg = np.random.randint(15, 35)
    humidity_avg = np.random.randint(40, 90)
    soil_ph = round(np.random.uniform(5.5, 8.5), 1)
    
    # Crop requirements database
    crop_requirements = {
        "rice": {"temp_range": (20, 30), "humidity_min": 70, "ph_range": (5.5, 7.0)},
        "wheat": {"temp_range": (15, 25), "humidity_min": 50, "ph_range": (6.0, 7.5)},
        "maize": {"temp_range": (18, 27), "humidity_min": 60, "ph_range": (6.0, 8.0)},
        "cotton": {"temp_range": (21, 30), "humidity_min": 50, "ph_range": (5.8, 8.0)},
        "sugarcane": {"temp_range": (26, 32), "humidity_min": 75, "ph_range": (6.5, 7.5)}
    }
    
    requirements = crop_requirements.get(crop_type, crop_requirements["rice"])
    
    # Calculate suitability score
    temp_score = 100 if requirements["temp_range"][0] <= temperature_avg <= requirements["temp_range"][1] else 50
    humidity_score = 100 if humidity_avg >= requirements["humidity_min"] else 50
    ph_score = 100 if requirements["ph_range"][0] <= soil_ph <= requirements["ph_range"][1] else 50
    
    overall_score = (temp_score + humidity_score + ph_score) / 3
    
    if overall_score >= 80:
        suitability = "Excellent"
    elif overall_score >= 60:
        suitability = "Good"
    elif overall_score >= 40:
        suitability = "Fair"
    else:
        suitability = "Poor"
    
    result = f"""
🌾 Crop Suitability Analysis for {crop_type.title()}:

🌡️ Environmental Conditions:
• Average Temperature: {temperature_avg}°C
• Humidity: {humidity_avg}%
• Soil pH: {soil_ph}

📊 Suitability Assessment:
• Temperature Suitability: {temp_score}%
• Humidity Suitability: {humidity_score}%
• Soil pH Suitability: {ph_score}%
• Overall Suitability: {suitability} ({overall_score:.1f}%)

📋 Recommendations:
"""
    
    if suitability == "Excellent":
        result += "✅ Ideal conditions for cultivation\n"
        result += "• Proceed with planned cultivation\n"
        result += "• Expect high yield potential\n"
    elif suitability == "Good":
        result += "✅ Suitable for cultivation with minor adjustments\n"
        result += "• Monitor weather conditions\n"
        result += "• Consider soil amendments if needed\n"
    else:
        result += "⚠️ Consider alternative crops or soil improvements\n"
        result += "• Soil testing recommended\n"
        result += "• Irrigation planning essential\n"
    
    return result
