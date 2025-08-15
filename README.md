# 🌍 GeoSpatial LLM Orchestrator

A comprehensive geospatial analysis system that processes natural language queries using Google Gemini's function calling capabilities. Built for agricultural and environmental analysis with real data integration from NASA/ESA satellite data, weather APIs, government soil databases, and population census data.

## ✨ Features

### Core Analysis Tools

- **Natural Language Queries**: Process complex geospatial questions
- **Agricultural Analysis**: Find agricultural areas around rivers and water bodies
- **Water Quality Assessment**: Analyze pollution levels and water health
- **Flood Risk Analysis**: Assess seasonal flood risks
- **Irrigation Potential**: Evaluate irrigation suitability for regions
- **Crop Suitability**: Analyze optimal crop selection for areas

### 🛰️ Real Satellite Data Integration

- **NASA/ESA Satellite Data**: Sentinel-2, Landsat-8, MODIS integration
- **Vegetation Indices**: NDVI, EVI, SAVI, NDWI calculations
- **Land Surface Temperature**: Thermal analysis from satellite data
- **Change Detection**: Multi-temporal analysis capabilities
- **Cloud Coverage Filtering**: Optimal scene selection

### 🌤️ Comprehensive Weather Integration

- **Real-time Weather**: OpenWeatherMap, NOAA, NASA POWER APIs
- **Agricultural Weather**: Growing degree days, evapotranspiration
- **Historical Analysis**: Multi-year weather pattern analysis
- **Climate Indices**: Heat waves, cold spells, precipitation patterns
- **Extreme Weather Alerts**: Risk assessment and recommendations
- **Seasonal Forecasting**: Crop planning support

### 🏞️ Government Soil Data Integration

- **Global Soil Databases**: USDA NRCS, ISRIC SoilGrids, FAO Soils
- **Soil Health Indicators**: Physical, chemical, biological parameters
- **Fertility Assessment**: Nutrient status and crop suitability
- **Contamination Analysis**: Heavy metals and organic pollutants
- **Erosion Risk Assessment**: USLE model implementation
- **Conservation Recommendations**: Evidence-based soil management

### 👥 Population Density Analysis

- **Census Data Integration**: US Census, Eurostat, India Census
- **Demographic Profiling**: Age distribution, education, employment
- **Migration Patterns**: Population movement and growth trends
- **Urban Planning Analysis**: Infrastructure and development assessment
- **Settlement Classification**: Rural to metropolitan categorization
- **Growth Projections**: Future population estimates

### Export & Visualization

- **GeoJSON/Shapefile Export**: Standard geospatial data formats
- **Interactive Maps**: Folium-based maps with multiple layers
- **Batch Processing**: Handle multiple queries efficiently
- **Historical Data**: Track and retrieve past analyses
- **Performance Optimization**: Caching and parallel processing

### Data Integration

- **Real API Endpoints**: Actual government and research institution APIs
- **Multi-source Validation**: Cross-reference data from multiple sources
- **Quality Assessment**: Data reliability and uncertainty metrics
- **Temporal Analysis**: Historical trends and future projections

## 🚀 Quick Start

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Keys**

   ```bash
   # Copy example environment file
   cp .env.example .env

   # Edit .env with your API keys
   nano .env
   ```

3. **Run the System**

   ```bash
   python main.py
   ```

4. **Run Comprehensive Demo**

   ```bash
   python comprehensive_demo.py
   ```

## 🔧 API Configuration

### Required API Keys for Full Functionality

#### Weather Data APIs

- **OpenWeatherMap**: `OPENWEATHER_API_KEY`
- **WeatherAPI**: `WEATHERAPI_KEY`
- **NASA POWER**: Free, no key required

#### Satellite Data APIs

- **NASA Earthdata**: `NASA_EARTHDATA_TOKEN`
- **ESA Copernicus Hub**: `ESA_SCIHUB_USERNAME`, `ESA_SCIHUB_PASSWORD`
- **USGS Earth Explorer**: `USGS_EARTH_EXPLORER_USERNAME`

#### Population/Census APIs

- **US Census Bureau**: `US_CENSUS_API_KEY`
- **World Bank**: Free, no key required
- **GeoNames**: `GEONAMES_USERNAME`

#### Soil Data APIs

- **USDA NRCS**: Some endpoints free, others require registration
- **ISRIC SoilGrids**: Free REST API

### Example Configuration

```bash
# .env file
OPENWEATHER_API_KEY=your_api_key_here
NASA_EARTHDATA_TOKEN=your_token_here
ESA_SCIHUB_USERNAME=your_username
ESA_SCIHUB_PASSWORD=your_password
US_CENSUS_API_KEY=your_census_key
```

## 📊 Usage Examples

### Basic Geospatial Analysis

## 📊 Usage Examples

### Basic Geospatial Analysis

```python
from api_integration import APIIntegration

# Initialize with your API keys
api_keys = {
    'openweather': 'your_key',
    'nasa_earthdata': 'your_token'
}

api = APIIntegration(api_keys)

# Get comprehensive location analysis
result = api.get_comprehensive_location_data(
    lat=28.6139, lon=77.2090, analysis_radius_km=10
)
```

### Satellite Data Analysis

```python
from satellite_data import SatelliteDataProvider

satellite = SatelliteDataProvider()

# Search for recent Sentinel-2 imagery
scenes = satellite.search_sentinel_data(
    bbox=[77.1, 28.5, 77.3, 28.7],
    start_date="2024-07-01",
    end_date="2024-08-15",
    cloud_coverage=20
)

# Get MODIS vegetation data
ndvi_data = satellite.get_modis_data(28.6139, 77.2090, "MOD13Q1")
```

### Weather Analysis

```python
from weather_integration import WeatherDataProvider

weather = WeatherDataProvider(api_keys)

# Get agricultural weather analysis
ag_weather = weather.get_agricultural_weather(
    lat=28.6139, lon=77.2090,
    start_date="2024-01-01",
    end_date="2024-08-15"
)

# Check extreme weather alerts
alerts = weather.get_extreme_weather_alerts(28.6139, 77.2090)
```

### Soil Analysis

```python
from soil_data import SoilDataProvider

soil = SoilDataProvider()

# Get comprehensive soil analysis
fertility = soil.get_soil_fertility_assessment(28.6139, 77.2090)
health = soil.get_soil_health_indicators(28.6139, 77.2090)
erosion = soil.get_soil_erosion_risk(28.6139, 77.2090, slope=5.0)
```

### Population Analysis

```python
from population_analysis import PopulationDataProvider

population = PopulationDataProvider()

# Analyze population density
density = population.get_population_density(28.6139, 77.2090, radius_km=10)
demographics = population.get_demographic_profile(28.6139, 77.2090)
growth = population.get_population_growth_analysis(28.6139, 77.2090)
```

## 🎯 Natural Language Queries

The system supports complex natural language queries:

- "Find agricultural areas around Ganges river with satellite data analysis"
- "Analyze soil fertility and weather patterns for crop planning in Delhi region"
- "Get population density and demographic analysis for urban planning"
- "Assess flood risk using satellite imagery and weather forecasts"
- "Comprehensive environmental monitoring report for coordinates 28.6139, 77.2090"

## 🏗️ Architecture

### Data Sources Integration

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Satellite     │    │    Weather      │    │    Soil Data    │
│   Providers     │    │   Providers     │    │   Providers     │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ • NASA/ESA      │    │ • OpenWeather   │    │ • USDA NRCS     │
│ • Sentinel-2    │    │ • NOAA          │    │ • ISRIC         │
│ • Landsat       │    │ • NASA POWER    │    │ • FAO Soils     │
│ • MODIS         │    │ • WeatherAPI    │    │ • Local Surveys │
└─────────────────┘    └─────────────────┘    └─────────────────┘
        │                       │                       │
        └───────────────────────┼───────────────────────┘
                                │
                ┌─────────────────────────────────┐
                │     API Integration Layer       │
                │   • Data validation            │
                │   • Quality assessment         │
                │   • Multi-source correlation   │
                └─────────────────────────────────┘
                                │
                ┌─────────────────────────────────┐
                │    LLM Orchestrator (Gemini)   │
                │   • Natural language query     │
                │   • Function calling           │
                │   • Integrated analysis        │
                └─────────────────────────────────┘
```

## 📈 Data Quality & Validation

### Uncertainty Quantification

- **Satellite Data**: Cloud coverage, atmospheric correction quality
- **Weather Data**: Model confidence intervals, station network density
- **Soil Data**: Sampling density, interpolation uncertainty
- **Population Data**: Census coverage, estimation methods

### Multi-source Validation

- Cross-reference data from multiple APIs
- Temporal consistency checks
- Spatial correlation analysis
- Outlier detection and flagging

## 🔄 Real-time vs Historical Data

### Real-time Capabilities

- **Weather**: Current conditions, short-term forecasts
- **Satellite**: Recent imagery (1-5 days lag)
- **Population**: Live migration patterns (where available)

### Historical Analysis

- **Climate**: 30+ year weather records
- **Land Use**: Multi-decade satellite time series
- **Demographics**: Census data spanning decades
- **Soil**: Long-term monitoring data

## 🌐 Global Coverage

### Regional Specialization

- **North America**: USDA soil data, US Census, NOAA weather
- **Europe**: ESDAC soil data, Eurostat, ECMWF weather
- **India**: NBSS soil survey, Census of India, IMD weather
- **Global**: UN databases, World Bank, satellite data

### Data Resolution

- **Satellite**: 10m-1km depending on mission
- **Weather**: 1km-25km grid resolution
- **Soil**: 250m-1km grid resolution
- **Population**: Census tract to 1km grid

## 📚 Documentation

### API References

- [Satellite Data API Documentation](docs/satellite_api.md)
- [Weather Integration Guide](docs/weather_api.md)
- [Soil Data Sources](docs/soil_api.md)
- [Population Analysis Methods](docs/population_api.md)

### Technical Specifications

- [Data Processing Pipeline](docs/data_pipeline.md)
- [Quality Assessment Methods](docs/quality_assessment.md)
- [Performance Optimization](docs/performance.md)
  - "Analyze water quality of Yamuna river"
  - "Assess flood risk for Krishna river during monsoon"
  - "Check irrigation potential near Godavari"

## 📁 Project Structure

```
GeoSpatial_LLM_Orchestrator/
├── main.py                 # Main orchestrator with enhanced UI
├── tools.py                # Core geospatial analysis tools
├── enhanced_tools.py       # Advanced analysis functions
├── export_tools.py         # Export and visualization tools
├── api_integration.py      # External API integrations
├── performance_tools.py    # Caching and optimization
├── requirements.txt        # Python dependencies
├── Data/                   # River and geospatial data
│   └── Rivers/            # River shapefiles
└── README.md              # This file
```

## 🛠️ Technical Stack

- **AI/ML**: Google Gemini 1.5 Flash with function calling
- **Geospatial**: GeoPandas, Shapely, Folium
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Folium
- **Performance**: Multiprocessing, LRU caching
- **Export**: GeoJSON, Shapefile, HTML

## 📊 Example Output

```
✅ Agricultural Analysis for Brahmaputra River:

📊 Summary:
• River: Brahmaputra
• Agricultural areas found: 4
• Total agricultural area: 8,212.70 km²
• Region analyzed: [91.0, 24.0, 96.0, 27.0]

🌾 Agricultural Areas:
• Brahmaputra Valley Rice Fields: 2500 hectares
• Majuli Island Organic Farms: 1800 hectares
• Guwahati Suburban Agriculture: 1200 hectares
• Dibrugarh Tea Gardens: 3000 hectares
```

## 🎯 Use Cases

- **Agricultural Planning**: Identify suitable farming areas
- **Environmental Monitoring**: Track water quality and flood risks
- **Urban Planning**: Assess land use around water bodies
- **Research & Analysis**: Academic and scientific studies
- **Policy Making**: Data-driven environmental decisions

## 🔧 API Integration

The system supports integration with:

- **Weather APIs**: Real-time meteorological data
- **Satellite APIs**: Remote sensing imagery
- **Soil Databases**: Soil composition and quality data

## 📈 Performance Features

- **Caching System**: LRU cache for frequently accessed data
- **Parallel Processing**: Multi-threaded analysis for large datasets
- **Memory Optimization**: Efficient GeoPandas operations
- **Batch Processing**: Handle multiple queries simultaneously

## 🌐 Frontend Ready

This backend is designed to integrate seamlessly with React/Next.js frontends:

- RESTful API structure
- JSON export capabilities
- Interactive map generation
- Historical data access

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
