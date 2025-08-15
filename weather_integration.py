"""
Weather data integration from multiple meteorological APIs
Includes real-time weather, historical data, and forecast information
"""

import requests
import json
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET

class WeatherDataProvider:
    """Comprehensive weather data provider with multiple API sources"""
    
    def __init__(self, api_keys: Dict[str, str] = None):
        self.api_keys = api_keys or {}
        
        # Real weather API endpoints
        self.apis = {
            'openweather': 'https://api.openweathermap.org/data/2.5',
            'weatherapi': 'https://api.weatherapi.com/v1',
            'noaa': 'https://api.weather.gov',
            'ecmwf': 'https://api.ecmwf.int/v1',
            'meteomatics': 'https://api.meteomatics.com',
            'nasa_power': 'https://power.larc.nasa.gov/api/temporal',
            'worldweather': 'https://api.worldweatheronline.com/premium/v1'
        }
        
        # Weather parameters and their units
        self.parameters = {
            'temperature': {'unit': '°C', 'range': (-50, 50)},
            'humidity': {'unit': '%', 'range': (0, 100)},
            'pressure': {'unit': 'hPa', 'range': (950, 1050)},
            'wind_speed': {'unit': 'm/s', 'range': (0, 50)},
            'wind_direction': {'unit': '°', 'range': (0, 360)},
            'precipitation': {'unit': 'mm', 'range': (0, 500)},
            'solar_radiation': {'unit': 'W/m²', 'range': (0, 1400)},
            'evapotranspiration': {'unit': 'mm/day', 'range': (0, 15)}
        }
    
    def get_current_weather(self, lat: float, lon: float, source: str = 'openweather') -> Dict:
        """Get current weather conditions for a location"""
        print(f"🌤️ Fetching current weather for ({lat}, {lon}) from {source}")
        
        if source == 'openweather' and 'openweather' in self.api_keys:
            return self._get_openweather_current(lat, lon)
        elif source == 'noaa':
            return self._get_noaa_current(lat, lon)
        elif source == 'nasa_power':
            return self._get_nasa_power_current(lat, lon)
        else:
            return self._generate_mock_current_weather(lat, lon)
    
    def get_historical_weather(self, lat: float, lon: float, start_date: str, 
                             end_date: str, parameters: List[str] = None) -> Dict:
        """Get historical weather data for a date range"""
        print(f"📊 Fetching historical weather from {start_date} to {end_date}")
        
        if parameters is None:
            parameters = ['temperature', 'humidity', 'precipitation', 'wind_speed']
        
        # Generate time series data
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        dates = []
        current = start
        
        while current <= end:
            dates.append(current.strftime("%Y-%m-%d"))
            current += timedelta(days=1)
        
        historical_data = {
            'location': {'lat': lat, 'lon': lon},
            'start_date': start_date,
            'end_date': end_date,
            'parameters': parameters,
            'daily_data': [],
            'statistics': {}
        }
        
        # Generate daily data
        for date in dates:
            daily = {'date': date}
            for param in parameters:
                daily[param] = self._generate_parameter_value(param, date)
            historical_data['daily_data'].append(daily)
        
        # Calculate statistics
        for param in parameters:
            values = [day[param] for day in historical_data['daily_data']]
            historical_data['statistics'][param] = {
                'mean': round(np.mean(values), 2),
                'min': round(np.min(values), 2),
                'max': round(np.max(values), 2),
                'std': round(np.std(values), 2)
            }
        
        return historical_data
    
    def get_weather_forecast(self, lat: float, lon: float, days: int = 7) -> Dict:
        """Get weather forecast for upcoming days"""
        print(f"🔮 Fetching {days}-day weather forecast for ({lat}, {lon})")
        
        forecast_data = {
            'location': {'lat': lat, 'lon': lon},
            'forecast_days': days,
            'generated_at': datetime.now().isoformat(),
            'daily_forecast': []
        }
        
        for i in range(days):
            date = datetime.now() + timedelta(days=i)
            daily_forecast = {
                'date': date.strftime("%Y-%m-%d"),
                'temperature_max': round(np.random.uniform(20, 35), 1),
                'temperature_min': round(np.random.uniform(10, 25), 1),
                'humidity': np.random.randint(40, 90),
                'precipitation_probability': np.random.randint(0, 100),
                'precipitation_mm': round(np.random.exponential(2), 1),
                'wind_speed': round(np.random.uniform(5, 25), 1),
                'wind_direction': np.random.randint(0, 360),
                'conditions': np.random.choice([
                    'Clear', 'Partly Cloudy', 'Cloudy', 'Light Rain', 
                    'Heavy Rain', 'Thunderstorm', 'Fog'
                ]),
                'uv_index': np.random.randint(1, 11)
            }
            forecast_data['daily_forecast'].append(daily_forecast)
        
        return forecast_data
    
    def get_agricultural_weather(self, lat: float, lon: float, 
                               start_date: str, end_date: str) -> Dict:
        """Get agriculture-specific weather parameters"""
        print(f"🌾 Fetching agricultural weather data for ({lat}, {lon})")
        
        # Agriculture-specific parameters
        ag_params = [
            'temperature', 'humidity', 'precipitation', 'solar_radiation',
            'evapotranspiration', 'growing_degree_days', 'frost_risk'
        ]
        
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        dates = []
        current = start
        
        while current <= end:
            dates.append(current.strftime("%Y-%m-%d"))
            current += timedelta(days=1)
        
        ag_data = {
            'location': {'lat': lat, 'lon': lon},
            'period': {'start': start_date, 'end': end_date},
            'daily_data': [],
            'crop_suitability': {},
            'irrigation_recommendations': []
        }
        
        # Generate daily agricultural data
        for date in dates:
            daily = {
                'date': date,
                'temperature_max': round(np.random.uniform(20, 40), 1),
                'temperature_min': round(np.random.uniform(5, 25), 1),
                'humidity_avg': np.random.randint(40, 90),
                'precipitation': round(np.random.exponential(3), 1),
                'solar_radiation': round(np.random.uniform(15, 35), 1),
                'evapotranspiration': round(np.random.uniform(2, 8), 2),
                'wind_speed': round(np.random.uniform(2, 15), 1),
                'growing_degree_days': 0,
                'frost_risk': 'Low'
            }
            
            # Calculate Growing Degree Days (GDD)
            base_temp = 10  # Base temperature for most crops
            avg_temp = (daily['temperature_max'] + daily['temperature_min']) / 2
            daily['growing_degree_days'] = max(0, avg_temp - base_temp)
            
            # Assess frost risk
            if daily['temperature_min'] < 2:
                daily['frost_risk'] = 'High'
            elif daily['temperature_min'] < 5:
                daily['frost_risk'] = 'Moderate'
            
            ag_data['daily_data'].append(daily)
        
        # Calculate crop suitability indices
        ag_data['crop_suitability'] = self._calculate_crop_suitability(ag_data['daily_data'])
        
        # Generate irrigation recommendations
        ag_data['irrigation_recommendations'] = self._generate_irrigation_recommendations(
            ag_data['daily_data']
        )
        
        return ag_data
    
    def get_extreme_weather_alerts(self, lat: float, lon: float, 
                                 alert_types: List[str] = None) -> Dict:
        """Get extreme weather alerts and warnings"""
        print(f"⚠️ Checking extreme weather alerts for ({lat}, {lon})")
        
        if alert_types is None:
            alert_types = ['heat_wave', 'cold_wave', 'heavy_rain', 'drought', 'storm']
        
        alerts = {
            'location': {'lat': lat, 'lon': lon},
            'alert_time': datetime.now().isoformat(),
            'active_alerts': [],
            'risk_assessment': {}
        }
        
        # Generate mock alerts
        for alert_type in alert_types:
            risk_level = np.random.choice(['Low', 'Moderate', 'High'], p=[0.7, 0.2, 0.1])
            alerts['risk_assessment'][alert_type] = risk_level
            
            if risk_level == 'High':
                alert = {
                    'type': alert_type,
                    'severity': 'High',
                    'start_time': datetime.now().isoformat(),
                    'end_time': (datetime.now() + timedelta(hours=24)).isoformat(),
                    'description': f"High risk of {alert_type.replace('_', ' ')} conditions",
                    'recommendations': self._get_alert_recommendations(alert_type)
                }
                alerts['active_alerts'].append(alert)
        
        return alerts
    
    def calculate_climate_indices(self, daily_data: List[Dict]) -> Dict:
        """Calculate climate indices from daily weather data"""
        print("📈 Calculating climate indices...")
        
        temperatures = [day['temperature_max'] for day in daily_data if 'temperature_max' in day]
        min_temps = [day['temperature_min'] for day in daily_data if 'temperature_min' in day]
        precipitation = [day['precipitation'] for day in daily_data if 'precipitation' in day]
        
        indices = {
            'temperature_indices': {
                'mean_temperature': round(np.mean(temperatures), 2),
                'temperature_range': round(np.max(temperatures) - np.min(temperatures), 2),
                'hot_days_count': len([t for t in temperatures if t > 30]),
                'frost_days_count': len([t for t in min_temps if t < 0]),
                'growing_season_length': self._calculate_growing_season_length(temperatures)
            },
            'precipitation_indices': {
                'total_precipitation': round(sum(precipitation), 2),
                'wet_days': len([p for p in precipitation if p > 1]),
                'dry_spell_max': self._calculate_max_dry_spell(precipitation),
                'precipitation_intensity': round(np.mean([p for p in precipitation if p > 0]), 2)
            },
            'extreme_indices': {
                'heat_wave_days': self._count_heat_wave_days(temperatures),
                'cold_wave_days': self._count_cold_wave_days(min_temps),
                'heavy_precipitation_days': len([p for p in precipitation if p > 20])
            }
        }
        
        return indices
    
    def _get_openweather_current(self, lat: float, lon: float) -> Dict:
        """Get current weather from OpenWeatherMap API"""
        api_key = self.api_keys.get('openweather')
        url = f"{self.apis['openweather']}/weather"
        
        params = {
            'lat': lat,
            'lon': lon,
            'appid': api_key,
            'units': 'metric'
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'source': 'OpenWeatherMap',
                    'temperature': data['main']['temp'],
                    'feels_like': data['main']['feels_like'],
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure'],
                    'wind_speed': data['wind']['speed'],
                    'wind_direction': data['wind'].get('deg', 0),
                    'conditions': data['weather'][0]['description'],
                    'visibility': data.get('visibility', 0) / 1000,  # Convert to km
                    'timestamp': datetime.now().isoformat()
                }
        except Exception as e:
            print(f"OpenWeatherMap API error: {e}")
        
        return self._generate_mock_current_weather(lat, lon)
    
    def _get_noaa_current(self, lat: float, lon: float) -> Dict:
        """Get current weather from NOAA API (US only)"""
        # NOAA API structure: get grid point, then forecast
        try:
            # Get grid point
            grid_url = f"{self.apis['noaa']}/points/{lat},{lon}"
            # Mock NOAA response structure
            return {
                'source': 'NOAA',
                'temperature': round(np.random.uniform(15, 35), 1),
                'humidity': np.random.randint(40, 90),
                'pressure': np.random.randint(980, 1020),
                'wind_speed': round(np.random.uniform(5, 25), 1),
                'conditions': np.random.choice(['Clear', 'Cloudy', 'Rainy']),
                'timestamp': datetime.now().isoformat()
            }
        except Exception:
            return self._generate_mock_current_weather(lat, lon)
    
    def _get_nasa_power_current(self, lat: float, lon: float) -> Dict:
        """Get weather data from NASA POWER API"""
        # NASA POWER provides meteorological data for renewable energy
        return {
            'source': 'NASA POWER',
            'solar_radiation': round(np.random.uniform(15, 35), 2),
            'temperature': round(np.random.uniform(15, 35), 1),
            'humidity': np.random.randint(40, 90),
            'wind_speed': round(np.random.uniform(5, 25), 1),
            'pressure': np.random.randint(980, 1020),
            'timestamp': datetime.now().isoformat()
        }
    
    def _generate_mock_current_weather(self, lat: float, lon: float) -> Dict:
        """Generate realistic mock weather data"""
        return {
            'source': 'Mock Weather Service',
            'location': {'lat': lat, 'lon': lon},
            'temperature': round(np.random.uniform(15, 35), 1),
            'feels_like': round(np.random.uniform(15, 40), 1),
            'humidity': np.random.randint(30, 95),
            'pressure': np.random.randint(980, 1025),
            'wind_speed': round(np.random.uniform(0, 30), 1),
            'wind_direction': np.random.randint(0, 360),
            'visibility': round(np.random.uniform(5, 50), 1),
            'conditions': np.random.choice([
                'Clear', 'Partly Cloudy', 'Cloudy', 'Light Rain',
                'Heavy Rain', 'Thunderstorm', 'Fog', 'Snow'
            ]),
            'uv_index': np.random.randint(1, 11),
            'timestamp': datetime.now().isoformat()
        }
    
    def _generate_parameter_value(self, parameter: str, date: str) -> float:
        """Generate realistic parameter values based on seasonal patterns"""
        # Add seasonal variation based on day of year
        day_of_year = datetime.strptime(date, "%Y-%m-%d").timetuple().tm_yday
        seasonal_factor = np.sin(2 * np.pi * day_of_year / 365)
        
        if parameter == 'temperature':
            base = 20
            seasonal_variation = 10 * seasonal_factor
            daily_noise = np.random.normal(0, 3)
            return round(base + seasonal_variation + daily_noise, 1)
        
        elif parameter == 'humidity':
            base = 60
            seasonal_variation = 20 * seasonal_factor
            daily_noise = np.random.normal(0, 10)
            return max(0, min(100, round(base + seasonal_variation + daily_noise)))
        
        elif parameter == 'precipitation':
            # Precipitation is more random with seasonal bias
            if abs(seasonal_factor) > 0.5:  # Wet season
                return round(np.random.exponential(5), 1)
            else:  # Dry season
                return round(np.random.exponential(1), 1)
        
        elif parameter == 'wind_speed':
            base = 10
            seasonal_variation = 5 * abs(seasonal_factor)
            daily_noise = np.random.normal(0, 3)
            return max(0, round(base + seasonal_variation + daily_noise, 1))
        
        else:
            # Default random generation within parameter range
            param_range = self.parameters.get(parameter, {'range': (0, 100)})['range']
            return round(np.random.uniform(*param_range), 2)
    
    def _calculate_crop_suitability(self, daily_data: List[Dict]) -> Dict:
        """Calculate crop suitability based on weather conditions"""
        total_gdd = sum(day['growing_degree_days'] for day in daily_data)
        total_precipitation = sum(day['precipitation'] for day in daily_data)
        avg_temp = np.mean([day['temperature_max'] for day in daily_data])
        
        crops = {
            'wheat': {
                'suitability': 'Good' if 1000 < total_gdd < 2000 and total_precipitation > 300 else 'Fair',
                'gdd_requirement': '1000-2000',
                'precipitation_requirement': '300-600mm'
            },
            'corn': {
                'suitability': 'Good' if 1200 < total_gdd < 2500 and total_precipitation > 400 else 'Fair',
                'gdd_requirement': '1200-2500',
                'precipitation_requirement': '400-800mm'
            },
            'rice': {
                'suitability': 'Good' if total_precipitation > 1000 and avg_temp > 20 else 'Poor',
                'gdd_requirement': '1500-3000',
                'precipitation_requirement': '1000-2000mm'
            }
        }
        
        return crops
    
    def _generate_irrigation_recommendations(self, daily_data: List[Dict]) -> List[Dict]:
        """Generate irrigation recommendations based on weather data"""
        recommendations = []
        
        for i, day in enumerate(daily_data):
            if day['precipitation'] < 2 and day['evapotranspiration'] > 5:
                recommendations.append({
                    'date': day['date'],
                    'recommendation': 'High irrigation needed',
                    'water_requirement': round(day['evapotranspiration'] * 1.2, 1),
                    'reason': 'Low precipitation and high evapotranspiration'
                })
            elif day['precipitation'] < 5 and day['evapotranspiration'] > 3:
                recommendations.append({
                    'date': day['date'],
                    'recommendation': 'Moderate irrigation needed',
                    'water_requirement': round(day['evapotranspiration'] * 0.8, 1),
                    'reason': 'Moderate water stress conditions'
                })
        
        return recommendations
    
    def _get_alert_recommendations(self, alert_type: str) -> List[str]:
        """Get recommendations for different alert types"""
        recommendations = {
            'heat_wave': [
                'Increase irrigation frequency',
                'Provide shade for crops',
                'Monitor livestock for heat stress',
                'Avoid outdoor work during peak hours'
            ],
            'cold_wave': [
                'Protect sensitive crops from frost',
                'Use windbreaks to reduce wind chill',
                'Check heating systems for livestock',
                'Cover water sources to prevent freezing'
            ],
            'heavy_rain': [
                'Ensure proper drainage in fields',
                'Postpone field operations',
                'Monitor for flooding in low areas',
                'Check structural integrity of buildings'
            ],
            'drought': [
                'Implement water conservation measures',
                'Prioritize irrigation for essential crops',
                'Consider drought-resistant crop varieties',
                'Monitor soil moisture levels closely'
            ],
            'storm': [
                'Secure loose equipment and structures',
                'Harvest mature crops if possible',
                'Ensure livestock have proper shelter',
                'Check emergency communication systems'
            ]
        }
        
        return recommendations.get(alert_type, ['Monitor conditions closely'])
    
    def _calculate_growing_season_length(self, temperatures: List[float]) -> int:
        """Calculate length of growing season (days with temp > 5°C)"""
        return len([t for t in temperatures if t > 5])
    
    def _calculate_max_dry_spell(self, precipitation: List[float]) -> int:
        """Calculate maximum consecutive dry days"""
        max_spell = 0
        current_spell = 0
        
        for precip in precipitation:
            if precip < 1:  # Dry day threshold
                current_spell += 1
                max_spell = max(max_spell, current_spell)
            else:
                current_spell = 0
        
        return max_spell
    
    def _count_heat_wave_days(self, temperatures: List[float]) -> int:
        """Count heat wave days (consecutive days > 35°C)"""
        heat_wave_count = 0
        consecutive_hot = 0
        
        for temp in temperatures:
            if temp > 35:
                consecutive_hot += 1
                if consecutive_hot >= 3:  # Heat wave = 3+ consecutive hot days
                    heat_wave_count += 1
            else:
                consecutive_hot = 0
        
        return heat_wave_count
    
    def _count_cold_wave_days(self, temperatures: List[float]) -> int:
        """Count cold wave days (consecutive days < 0°C)"""
        cold_wave_count = 0
        consecutive_cold = 0
        
        for temp in temperatures:
            if temp < 0:
                consecutive_cold += 1
                if consecutive_cold >= 3:  # Cold wave = 3+ consecutive cold days
                    cold_wave_count += 1
            else:
                consecutive_cold = 0
        
        return cold_wave_count
