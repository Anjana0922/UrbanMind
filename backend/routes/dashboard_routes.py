
from flask import Blueprint, jsonify
from pathlib import Path
import shapefile
import json
import csv

dashboard_bp = Blueprint("dashboard", __name__)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR.parent / "datasets" / "processed"


def count_road_records():
    road_file = DATA_DIR / "roads" / "Kottayam_roads.shp"

    if not road_file.exists():
        return None

    reader = shapefile.Reader(str(road_file))
    count = len(reader)
    reader.close()

    return count


def count_drainage_features():
    drainage_file = (
        BASE_DIR.parent / "datasets" / "raw" /
        "drainage" / "Kottayam_drains.geojson"
    )

    if not drainage_file.exists():
        return None

    with open(drainage_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    return len(data.get("features", []))


def count_kwa_observations():
    kwa_file = (
        DATA_DIR / "documents" /
        "kwa_observations_structured.csv"
    )

    if not kwa_file.exists():
        return None

    with open(kwa_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return sum(1 for row in reader)


@dashboard_bp.route("/summary", methods=["GET"])
def dashboard_summary():
    try:
        roads = count_road_records()
        drainage = count_drainage_features()
        kwa = count_kwa_observations()

        return jsonify({
            "status": "success",
            "study_area": "Kottayam",
            "infrastructure": {
                "roads": roads,
                "drainage_features": drainage
            },
            "observations": {
                "kwa": kwa
            }
        }), 200

    except (OSError, ValueError, json.JSONDecodeError, csv.Error):
        return jsonify({
            "status": "error",
            "message": "Unable to read dashboard dataset files."
        }), 500

    except Exception:
        return jsonify({
            "status": "error",
            "message": "An unexpected error occurred."
        }), 500
