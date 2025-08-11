import geopandas as gpd
from shapely.geometry import Point, LineString, Polygon

def calculate_buffer(input_feature_type, coordinates, distance_km):
    if input_feature_type == "point":
        geom = Point(coordinates)
    elif input_feature_type == "line":
        geom = LineString(coordinates)
    elif input_feature_type == "polygon":
        geom = Polygon(coordinates)
    else:
        raise ValueError("Invalid feature type")
    
    buffer_geom = geom.buffer(distance_km * 1000)  # km → meters
    return buffer_geom

def perform_intersection(layer1_path, layer2_path):
    gdf1 = gpd.read_file(layer1_path)
    gdf2 = gpd.read_file(layer2_path)
    intersection = gpd.overlay(gdf1, gdf2, how="intersection")
    return intersection

def load_river(river_name):
    path = f"Data/Rivers/{river_name}.geojson"
    return gpd.read_file(path)

def load_agricultural_land_data(bounding_box):
    minx, miny, maxx, maxy = bounding_box
    gdf = gpd.read_file("Data/Agriculture/agri.geojson")
    return gdf.cx[minx:maxx, miny:maxy]

def calculate_area(geometry, unit="km²"):
    area_m2 = geometry.area
    if unit == "km²":
        return area_m2 / 1e6
    elif unit == "ha":
        return area_m2 / 1e4
    else:
        return area_m2
