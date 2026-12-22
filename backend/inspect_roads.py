import shapefile
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Road dataset
road_path = BASE_DIR / "datasets/raw/roads/Kerala/Road_DRRP2.shp"
road_reader = shapefile.Reader(str(road_path))

# Kottayam boundary
boundary_path = BASE_DIR / "datasets/raw/boundaries/Kerala_districts.geojson"

with open(boundary_path, "r", encoding="utf-8") as file:
    data = json.load(file)

kottayam = data["features"][13]

print("ROAD DATASET")
print("Bounding box:", road_reader.bbox)

prj_path = road_path.with_suffix(".prj")
print("\nRoad coordinate system:")
print(prj_path.read_text(encoding="utf-8"))

print("\nKOTTAYAM BOUNDARY")
print("Geometry type:", kottayam["geometry"]["type"])

coordinates = kottayam["geometry"]["coordinates"][0]

longitudes = [point[0] for point in coordinates]
latitudes = [point[1] for point in coordinates]

print("Longitude range:", min(longitudes), "to", max(longitudes))
print("Latitude range:", min(latitudes), "to", max(latitudes))