# 🌍 GeoSpatial LLM Orchestrator

A comprehensive geospatial analysis system that processes natural language queries using Google Gemini's function calling capabilities. Built for agricultural and environmental analysis with advanced export and visualization features.

## ✨ Features

### Core Analysis Tools

- **Natural Language Queries**: Process complex geospatial questions
- **Agricultural Analysis**: Find agricultural areas around rivers and water bodies
- **Water Quality Assessment**: Analyze pollution levels and water health
- **Flood Risk Analysis**: Assess seasonal flood risks
- **Irrigation Potential**: Evaluate irrigation suitability for regions
- **Crop Suitability**: Analyze optimal crop selection for areas

### Export & Visualization

- **GeoJSON/Shapefile Export**: Standard geospatial data formats
- **Interactive Maps**: Folium-based maps with multiple layers
- **Batch Processing**: Handle multiple queries efficiently
- **Historical Data**: Track and retrieve past analyses
- **Performance Optimization**: Caching and parallel processing

### Data Integration

- **River Database**: 8 major Indian rivers with authentic coordinates
- **API Integration**: Weather, satellite, and soil data
- **Mock Agricultural Data**: Realistic agricultural area simulations
- **Real-time Processing**: Sub-second response times

## 🚀 Quick Start

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Set API Key**

   - Configure your Google Gemini API key in `main.py`

3. **Run the System**

   ```bash
   python main.py
   ```

4. **Example Queries**
   - "Find agricultural area around Ganges river"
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
