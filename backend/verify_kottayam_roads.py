
import shapefile
import json

from pathlib import Path
from shapely.geometry import shape

BASE_DIR = Path(__file__).resolve().parent.parent

ROAD_PATH = (
    BASE_DIR / "datasets" / "processed" / "roads"
    / "Kottayam_roads.shp"
)

BOUNDARY_PATH = (
    BASE_DIR / "datasets" / "raw" / "boundaries"
    / "Kerala_districts.geojson"
)

# Load Kottayam boundary
with open(BOUNDARY_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)

feature = next(
    item for item in data["features"]
    if item["properties"].get("@id") == "relation/3743996"
)

boundary = shape(feature["geometry"])

# Read extracted roads
reader = shapefile.Reader(str(ROAD_PATH))

print("KOTTAYAM ROAD DATASET VERIFICATION")
print("----------------------------------")

print("Total extracted records:", len(reader))
print("Bounding box:", reader.bbox)

fields = [field[0] for field in reader.fields[1:]]
print("\nPreserved attributes:", fields)

# Check geometries
outside_count = 0

for road in reader.iterShapes():
    geometry = shape(road.__geo_interface__)

    if not boundary.buffer(1e-9).covers(geometry):
        outside_count += 1

print("\nRoads outside district boundary:", outside_count)

print("\nSample road record:")
print(dict(zip(fields, reader.record(0))))

print("\nVerification completed.")
