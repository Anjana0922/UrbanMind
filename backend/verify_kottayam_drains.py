
import json
from pathlib import Path

file_path = (
    Path(__file__).resolve().parent.parent
    / "datasets" / "raw" / "drainage"
    / "Kottayam_drains.geojson"
)

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

features = data.get("features", [])

print("\nKOTTAYAM DRAINAGE DATASET VERIFICATION")
print("--------------------------------------")
print("Total drainage features:", len(features))

geometry_types = {}
coordinates_count = 0

for feature in features:
    geometry = feature.get("geometry")

    if not geometry:
        continue

    geometry_type = geometry.get("type")
    geometry_types[geometry_type] = geometry_types.get(geometry_type, 0) + 1

    def count_coordinates(obj):
        global coordinates_count

        if isinstance(obj, list):
            if len(obj) >= 2 and all(
                isinstance(value, (int, float)) for value in obj[:2]
            ):
                coordinates_count += 1
            else:
                for item in obj:
                    count_coordinates(item)

    count_coordinates(geometry.get("coordinates", []))

print("Geometry types:", geometry_types)
print("Total coordinate points:", coordinates_count)

if features:
    print("\nSample feature properties:")
    print(features[0].get("properties", {}))

print("\nVerification completed.")
