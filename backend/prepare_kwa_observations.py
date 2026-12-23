
import csv
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input and output files
INPUT_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_audit_observations.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_observations_structured.csv"
)

# Standardise observation categories
CATEGORY_MAPPING = {
    "Incomplete construction": "incomplete_construction",
    "Incomplete pipeline work": "incomplete_pipeline_work",
    "Construction delay": "construction_delay",
    "Project delay": "project_delay",
    "Testing and commissioning failure": "testing_commissioning_issue",
    "Incomplete work and pre-closure": "incomplete_work_preclosure"
}


def prepare_observations():

    # Read original observations
    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        print("No observations found.")
        return

    structured_records = []

    for record in records:

        # Convert affected consumers to a number.
        # Unknown values are stored as empty fields.
        affected = record["affected_consumers_or_households"].strip()

        if affected.isdigit():
            affected_count = int(affected)
        else:
            affected_count = ""

        # Standardise observation category
        observation_type = record["observation_type"].strip()

        category = CATEGORY_MAPPING.get(
            observation_type,
            "other"
        )

        structured_record = {
            "observation_id": record["observation_id"],
            "record_type": "audit_observation",
            "location": record["location"],
            "infrastructure_type": record["infrastructure_type"],
            "project_name": record["project_name"],
            "observation_type": observation_type,
            "category": category,
            "description": record["description"],
            "affected_consumers": affected_count,
            "status": record["status_as_reported"],
            "audit_date": record["audit_date"],
            "source_document": record["source_document"],
            "source_page": record["source_page"],
            "data_origin": record["data_origin"]
        }

        structured_records.append(structured_record)

    # Write the new structured CSV
    fieldnames = structured_records[0].keys()

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(structured_records)

    # Display results
    print("KWA OBSERVATIONS STRUCTURING")
    print("--------------------------------")

    print("Original observations:", len(records))
    print("Structured observations:", len(structured_records))

    print("\nObservation categories:")

    for record in structured_records:
        print(
            record["observation_id"],
            "-",
            record["category"]
        )

    print("\nOutput file:")
    print(OUTPUT_FILE)

    print("\nStructuring completed successfully!")


if __name__ == "__main__":
    prepare_observations()
