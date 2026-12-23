
import shapefile
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent

ROAD_PATH = (
    BASE_DIR / "datasets" / "processed" / "roads"
    / "Kottayam_roads.shp"
)

reader = shapefile.Reader(str(ROAD_PATH))

records = [
    dict(zip(
        [field[0] for field in reader.fields[1:]],
        record
    ))
    for record in reader.iterRecords()
]

print("KOTTAYAM ROAD DATA ANALYSIS")
print("=" * 35)

print("\n1. Total road records:", len(records))

print("\n2. Roads by category:")
for category, count in Counter(
    r["RoadCatego"] for r in records
).most_common():
    print(category, ":", count)

print("\n3. Roads by ownership:")
for owner, count in Counter(
    r["RoadOwner"] for r in records
).most_common():
    print(owner, ":", count)

print("\n4. Roads by block:")
for block, count in Counter(
    r["BLOCK_ID"] for r in records
).most_common():
    print(block, ":", count)

print("\n5. Records without road names:")
missing_names = sum(
    1 for r in records
    if not r["RoadName"] or not str(r["RoadName"]).strip()
)
print(missing_names)

print("\nAnalysis completed.")
