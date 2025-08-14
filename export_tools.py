import geopandas as gpd
import folium
from folium import plugins
import json
import os
from datetime import datetime

def export_to_geojson(gdf, filename: str = None):
    """Export GeoDataFrame to GeoJSON format"""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"geospatial_analysis_{timestamp}.geojson"
    
    if not filename.endswith('.geojson'):
        filename += '.geojson'
    
    filepath = os.path.join("exports", filename)
    os.makedirs("exports", exist_ok=True)
    
    # Convert to GeoJSON
    gdf.to_file(filepath, driver='GeoJSON')
    
    print(f"✅ Exported to GeoJSON: {filepath}")
    return filepath

def export_to_shapefile(gdf, filename: str = None):
    """Export GeoDataFrame to Shapefile format"""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"geospatial_analysis_{timestamp}"
    
    filepath = os.path.join("exports", filename)
    os.makedirs("exports", exist_ok=True)
    
    # Convert to Shapefile
    gdf.to_file(filepath, driver='ESRI Shapefile')
    
    print(f"✅ Exported to Shapefile: {filepath}")
    return filepath

def create_interactive_map(river_gdf, agri_gdf, analysis_results: dict = None):
    """Create interactive map with Folium"""
    print("🗺️ Creating interactive map...")
    
    # Calculate center point
    if not river_gdf.empty:
        bounds = river_gdf.total_bounds
        center_lat = (bounds[1] + bounds[3]) / 2
        center_lon = (bounds[0] + bounds[2]) / 2
    else:
        center_lat, center_lon = 23.0, 78.0  # Default to India center
    
    # Create base map
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=8,
        tiles='OpenStreetMap'
    )
    
    # Add river layer
    if not river_gdf.empty:
        folium.GeoJson(
            river_gdf.to_json(),
            style_function=lambda x: {
                'color': 'blue',
                'weight': 3,
                'opacity': 0.8
            },
            popup=folium.Popup("River", parse_html=True),
            tooltip="River System"
        ).add_to(m)
    
    # Add agricultural areas
    if not agri_gdf.empty:
        folium.GeoJson(
            agri_gdf.to_json(),
            style_function=lambda x: {
                'fillColor': 'green',
                'color': 'darkgreen',
                'weight': 2,
                'fillOpacity': 0.5
            },
            popup=folium.Popup("Agricultural Area", parse_html=True),
            tooltip="Agricultural Land"
        ).add_to(m)
    
    # Add analysis results as a text box
    if analysis_results:
        analysis_html = f"""
        <div style="position: fixed; 
                    top: 10px; right: 10px; 
                    width: 300px; height: 200px; 
                    background-color: white; 
                    border: 2px solid grey; 
                    z-index:9999; 
                    font-size:12px;
                    padding: 10px;
                    overflow-y: scroll;">
        <h4>Analysis Results</h4>
        <p><b>Total Agricultural Area:</b> {analysis_results.get('total_area', 'N/A')} km²</p>
        <p><b>Number of Farms:</b> {analysis_results.get('farm_count', 'N/A')}</p>
        <p><b>Analysis Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
        </div>
        """
        m.get_root().html.add_child(folium.Element(analysis_html))
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add fullscreen plugin
    plugins.Fullscreen().add_to(m)
    
    # Save map
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    map_filename = f"exports/interactive_map_{timestamp}.html"
    os.makedirs("exports", exist_ok=True)
    m.save(map_filename)
    
    print(f"✅ Interactive map saved: {map_filename}")
    return map_filename

def batch_process_queries(queries_list: list):
    """Process multiple geospatial queries in batch"""
    print(f"🔄 Processing {len(queries_list)} queries in batch...")
    
    results = []
    
    for i, query in enumerate(queries_list, 1):
        print(f"Processing query {i}/{len(queries_list)}: {query[:50]}...")
        
        try:
            # Import main processing function
            from main import process_single_query  # We'll create this
            result = process_single_query(query)
            results.append({
                "query": query,
                "status": "success",
                "result": result,
                "timestamp": datetime.now().isoformat()
            })
        except Exception as e:
            results.append({
                "query": query,
                "status": "error",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
    
    # Save batch results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_file = f"exports/batch_results_{timestamp}.json"
    os.makedirs("exports", exist_ok=True)
    
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"✅ Batch processing complete: {results_file}")
    return results

def save_analysis_history(query: str, result: dict, export_format: str = "json"):
    """Save analysis results to historical database"""
    timestamp = datetime.now().isoformat()
    
    history_entry = {
        "timestamp": timestamp,
        "query": query,
        "result": result,
        "analysis_type": result.get("analysis_type", "unknown")
    }
    
    # Create history directory
    os.makedirs("history", exist_ok=True)
    
    if export_format == "json":
        filename = f"history/analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(history_entry, f, indent=2)
    
    print(f"📊 Analysis saved to history: {filename}")
    return filename

def generate_analysis_report(analysis_data: dict, format_type: str = "html"):
    """Generate comprehensive analysis report"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if format_type == "html":
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Geospatial Analysis Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        .header {{ background-color: #2E8B57; color: white; padding: 20px; }}
        .section {{ margin: 20px 0; padding: 15px; border-left: 4px solid #2E8B57; }}
        .metric {{ background-color: #f0f8f0; padding: 10px; margin: 10px 0; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🌍 Geospatial Analysis Report</h1>
        <p>Generated on: {timestamp}</p>
    </div>
    
    <div class="section">
        <h2>📊 Analysis Summary</h2>
        <div class="metric">
            <strong>Query:</strong> {analysis_data.get('query', 'N/A')}
        </div>
        <div class="metric">
            <strong>Analysis Type:</strong> {analysis_data.get('analysis_type', 'N/A')}
        </div>
        <div class="metric">
            <strong>Total Area Analyzed:</strong> {analysis_data.get('total_area', 'N/A')} km²
        </div>
    </div>
    
    <div class="section">
        <h2>🌾 Agricultural Analysis</h2>
        <p>Number of agricultural areas found: {analysis_data.get('farm_count', 'N/A')}</p>
        <p>Total agricultural area: {analysis_data.get('agricultural_area', 'N/A')} km²</p>
    </div>
    
    <div class="section">
        <h2>💧 Water Resources</h2>
        <p>Primary water body: {analysis_data.get('river_name', 'N/A')}</p>
        <p>Buffer distance analyzed: {analysis_data.get('buffer_distance', 'N/A')} km</p>
    </div>
    
    <div class="section">
        <h2>📋 Recommendations</h2>
        <p>{analysis_data.get('recommendations', 'No specific recommendations available.')}</p>
    </div>
</body>
</html>
        """
        
        filename = f"exports/analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        os.makedirs("exports", exist_ok=True)
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        print(f"📄 Report generated: {filename}")
        return filename
