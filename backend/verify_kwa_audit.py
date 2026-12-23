
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_audit_observations.csv"
)

with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)
    print("Column names:", reader.fieldnames)
print("First row:", records[0])

print("KWA AUDIT DATASET VERIFICATION")
print("--------------------------------")

print("Total observations:", len(records))
print("CSV column names:", reader.fieldnames if False else records[0].keys())

print("\nObservation IDs:")
for record in records:
    print(record["observation_id"], "-", record["location"])

print("\nData origins:")
print(set(record["data_origin"] for record in records))

ids = [record["observation_id"] for record in records]

print("\nUnique IDs:", len(ids) == len(set(ids)))
print("All records have source documents:",
      all(record["source_document"] for record in records))

print("\nVerification completed!")
