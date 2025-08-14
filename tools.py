import geopandas as gpd
from shapely.geometry import Point, LineString, Polygon
import pandas as pd


def load_river(river_name: str):
    """Load river data - simple mock data for demonstration"""
    print(f"Loading river: {river_name}")
    
    # Simple predefined river data
    rivers_data = {
        "ganges": {
            "coords": [(77.2, 28.6), (78.0, 27.5), (79.5, 26.8), (82.0, 25.3), (85.1, 25.6)],
            "bbox": [77.0, 25.0, 86.0, 29.0]  # [minx, miny, maxx, maxy]
        },
        "brahmaputra": {
            "coords": [(91.7, 26.2), (92.5, 26.0), (93.2, 25.8), (94.0, 25.5), (95.0, 24.8)],
            "bbox": [91.0, 24.0, 96.0, 27.0]
        },
        "yamuna": {
            "coords": [(77.1, 28.7), (77.3, 28.4), (77.5, 28.0)],
            "bbox": [77.0, 28.0, 78.0, 29.0]
        },
        "krishna": {
            "coords": [(75.7, 17.8), (76.2, 16.5), (77.0, 15.8), (78.5, 15.2), (80.1, 16.0)],
            "bbox": [75.0, 15.0, 81.0, 18.0]
        },
        "narmada": {
            "coords": [(73.0, 22.5), (74.5, 22.8), (76.0, 23.0), (78.2, 22.7), (79.8, 21.9)],
            "bbox": [73.0, 21.5, 80.0, 23.5]
        },
        "godavari": {
            "coords": [(73.3, 19.9), (75.0, 19.5), (77.2, 18.8), (79.5, 17.2), (81.8, 16.3)],
            "bbox": [73.0, 16.0, 82.0, 20.0]
        },
        "kaveri": {
            "coords": [(76.0, 12.4), (77.2, 12.1), (78.5, 11.8), (79.8, 11.6)],
            "bbox": [76.0, 11.0, 80.0, 13.0]
        },
        "mahanadi": {
            "coords": [(82.0, 22.0), (83.5, 21.5), (85.0, 20.8), (86.5, 20.3)],
            "bbox": [82.0, 20.0, 87.0, 22.5]
        }
    }
    
    river_key = river_name.lower()
    if river_key in rivers_data:
        river_info = rivers_data[river_key]
        geometry = [LineString(river_info["coords"])]
        data = {
            "name": [river_name.title()], 
            "type": ["river"],
            "bbox": [river_info["bbox"]]
        }
    else:
        # Default river
        coords = [(77.0, 28.0), (77.5, 28.2), (78.0, 28.5)]
        geometry = [LineString(coords)]
        data = {
            "name": [river_name.title()], 
            "type": ["river"],
            "bbox": [[77.0, 28.0, 78.0, 28.5]]
        }
    
    gdf = gpd.GeoDataFrame(data, geometry=geometry, crs="EPSG:4326")
    print(f"✅ Loaded {river_name} river data")
    return gdf


def load_agricultural_land_data(bounding_box):
    """Load agricultural data within bounding box - simple mock data"""
    minx, miny, maxx, maxy = bounding_box
    print(f"Loading agricultural areas in region: {minx:.1f}, {miny:.1f}, {maxx:.1f}, {maxy:.1f}")
    
    # Create agricultural areas within the bounding box
    farms = []
    farm_names = []
    
    # Generate some farms in the region
    num_farms = 4
    for i in range(num_farms):
        # Create farm polygons within the bounding box
        x_offset = (maxx - minx) * (i * 0.2 + 0.1)
        y_offset = (maxy - miny) * (i * 0.15 + 0.1)
        
        x1 = minx + x_offset
        y1 = miny + y_offset
        x2 = x1 + (maxx - minx) * 0.1
        y2 = y1 + (maxy - miny) * 0.1
        
        farm_coords = [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]
        farms.append(Polygon(farm_coords))
        farm_names.append(f"Agricultural_Area_{i+1}")
    
    data = {
        "name": farm_names, 
        "landuse": ["farmland"] * num_farms,
        "area_hectares": [120, 85, 200, 150]
    }
    gdf = gpd.GeoDataFrame(data, geometry=farms, crs="EPSG:4326")
    print(f"✅ Found {len(gdf)} agricultural areas")
    return gdf


def calculate_buffer(input_feature_type, coordinates, distance_km):
    distance_m = distance_km * 1000
    if input_feature_type == "point":
        geom = Point(coordinates)
    elif input_feature_type == "line":
        geom = LineString(coordinates)
    elif input_feature_type == "polygon":
        geom = Polygon(coordinates)
    else:
        raise ValueError("Invalid input_feature_type")
    gdf = gpd.GeoDataFrame(geometry=[geom], crs="EPSG:4326")
    return gdf.to_crs(epsg=3857).buffer(distance_m).to_crs(epsg=4326)


def perform_intersection(layer1, layer2):
    return gpd.overlay(layer1, layer2, how="intersection")


def calculate_area(geometry_gdf, unit="km²"):
    if geometry_gdf.crs != "EPSG:3857":
        geometry_gdf = geometry_gdf.to_crs(epsg=3857)
    area_m2 = geometry_gdf.geometry.area.sum()
    if unit == "km²":
        return area_m2 / 1e6
    elif unit == "ha":
        return area_m2 / 1e4
    elif unit == "m²":
        return area_m2
    else:
        raise ValueError("Unsupported unit")
