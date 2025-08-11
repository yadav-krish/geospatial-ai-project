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

def execute_tool(tool_name: str, tool_args: dict):
    """Execute geospatial tools based on tool name and arguments"""
    if tool_name == "load_river":
        return load_river(tool_args.get("river_name"))

    elif tool_name == "load_agricultural_land_data":
        return load_agricultural_land_data(tool_args.get("bounding_box"))

    elif tool_name == "calculate_buffer":
        return calculate_buffer(
            tool_args.get("input_feature_type"),
            tool_args.get("coordinates"),
            tool_args.get("distance_km")
        )

    elif tool_name == "perform_intersection":
        return perform_intersection(
            tool_args.get("layer1_path"),
            tool_args.get("layer2_path")
        )

    elif tool_name == "calculate_area":
        return calculate_area(
            tool_args.get("geometry"),
            tool_args.get("unit", "km²")
        )

    else:
        raise ValueError(f"Unknown tool name: {tool_name}")
