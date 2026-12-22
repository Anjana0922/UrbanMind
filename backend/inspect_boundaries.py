
import json
from pathlib import Path

FILE_PATH = (
    Path(__file__).resolve().parent.parent
    / "datasets" / "raw" / "boundaries"
    / "Kerala_districts.geojson"
)

with open(FILE_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)

print("Searching for Kottayam features...\n")

for index, feature in enumerate(data["features"]):
    properties = feature.get("properties", {})
    
    name = properties.get("name", "")
    english_name = properties.get("name:en", "")

    if name.lower() == "kottayam" or english_name.lower() == "kottayam":
        print("Feature index:", index)
        print("Properties:", properties)
        print("Geometry type:", feature["geometry"]["type"])
        print("-" * 40)
