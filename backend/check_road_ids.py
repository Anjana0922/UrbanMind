
from collections import Counter
from pathlib import Path
import shapefile

PROJECT_DIR = Path(__file__).resolve().parent.parent

ROAD_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "roads"
    / "Kottayam_roads.shp"
)

reader = shapefile.Reader(str(ROAD_FILE))
fields = [field[0] for field in reader.fields[1:]]

records = [
    dict(zip(fields, record))
    for record in reader.iterRecords()
]

ids = [str(record["ER_ID"]) for record in records]
counts = Counter(ids)

duplicates = {
    road_id: count
    for road_id, count in counts.items()
    if count > 1
}

print("ROAD ID DUPLICATE CHECK")
print("-----------------------")
print("Total road records:", len(records))
print("Unique ER_ID values:", len(counts))
print("Duplicate ER_ID values:", len(duplicates))
print(
    "Records with repeated IDs:",
    sum(count for count in duplicates.values())
)

print("\nSample duplicate IDs:")

for road_id, count in list(duplicates.items())[:10]:
    print(road_id, "-", count, "records")

print("\nCheck completed!")
