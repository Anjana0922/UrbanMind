
import shapefile
import json
import shutil

from pathlib import Path
from shapely.geometry import shape, LineString, MultiLineString, GeometryCollection

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

ROAD_PATH = (
    BASE_DIR / "datasets" / "raw" / "roads"
    / "Kerala" / "Road_DRRP2.shp"
)

BOUNDARY_PATH = (
    BASE_DIR / "datasets" / "raw" / "boundaries"
    / "Kerala_districts.geojson"
)

OUTPUT_DIR = (
    BASE_DIR / "datasets" / "processed" / "roads"
)

OUTPUT_PATH = OUTPUT_DIR / "Kottayam_roads.shp"


# Find the Kottayam district boundary
with open(BOUNDARY_PATH, "r", encoding="utf-8") as file:
    geojson = json.load(file)

kottayam_feature = next(
    feature for feature in geojson["features"]
    if feature["properties"].get("@id") == "relation/3743996"
)

district_boundary = shape(kottayam_feature["geometry"])

if not district_boundary.is_valid:
    district_boundary = district_boundary.buffer(0)

print("Kottayam boundary loaded successfully.")


# Open Kerala road dataset
reader = shapefile.Reader(str(ROAD_PATH))

print("Total Kerala road records:", len(reader))


# Prepare output folder and shapefile
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

writer = shapefile.Writer(
    str(OUTPUT_PATH),
    shapeType=shapefile.POLYLINE
)

# Preserve original road attributes
for field in reader.fields[1:]:
    writer.field(*field)


# Extract line geometries from intersections
def get_lines(geometry):

    if geometry.is_empty:
        return []

    if isinstance(geometry, LineString):
        return [geometry]

    if isinstance(geometry, MultiLineString):
        return list(geometry.geoms)

    if isinstance(geometry, GeometryCollection):
        lines = []
        for item in geometry.geoms:
            lines.extend(get_lines(item))
        return lines

    return []


# Clip roads to Kottayam district
extracted_count = 0

for road in reader.iterShapeRecords():

    road_geometry = shape(road.shape.__geo_interface__)

    clipped_geometry = road_geometry.intersection(
        district_boundary
    )

    lines = get_lines(clipped_geometry)

    if not lines:
        continue

    # Save clipped road geometry and original attributes
    parts = [
        [list(point) for point in line.coords]
        for line in lines
    ]

    writer.line(parts)
    writer.record(*road.record)

    extracted_count += 1


writer.close()

# Preserve the original coordinate system information
source_prj = ROAD_PATH.with_suffix(".prj")
output_prj = OUTPUT_PATH.with_suffix(".prj")
shutil.copy2(source_prj, output_prj)

print("\nKottayam road extraction completed!")
print("Extracted road records:", extracted_count)
print("Output shapefile:", OUTPUT_PATH)
