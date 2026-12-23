
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_observations_structured.csv"
)

with open(CSV_PATH, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)

print("STRUCTURED KWA DATASET VERIFICATION")
print("-----------------------------------")

print("Total records:", len(records))
print("Total columns:", len(reader.fieldnames))

ids = [record["observation_id"] for record in records]

print("Unique observation IDs:", len(ids) == len(set(ids)))

print("\nInfrastructure types:")
for item in sorted(set(r["infrastructure_type"] for r in records)):
    print("-", item)

print("\nObservation categories:")
for item in sorted(set(r["category"] for r in records)):
    print("-", item)

numeric_values_valid = all(
    record["affected_consumers"] == ""
    or record["affected_consumers"].isdigit()
    for record in records
)

print("\nAffected consumer values valid:", numeric_values_valid)

print("\nVerification completed!")
