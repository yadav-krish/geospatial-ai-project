import geopandas as gpd
from shapely.geometry import Point, LineString, Polygon
import osmnx as ox


def load_river(river_name: str):
    query = f'waterway=river AND name="{river_name}"'
    gdf = ox.geometries_from_place("India", tags={"waterway": "river"})
    gdf = gdf[gdf["name"] == river_name]
    return gdf


def load_agricultural_land_data(bounding_box):
    minx, miny, maxx, maxy = bounding_box
    bbox = (miny, minx, maxy, maxx)  # south, west, north, east
    gdf = ox.geometries_from_bbox(*bbox, tags={"landuse": "farmland"})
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
