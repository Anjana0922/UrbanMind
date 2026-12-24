
from flask import Blueprint, request, jsonify
from pathlib import Path
import json

drainage_bp = Blueprint("drainage", __name__)

BASE_DIR = Path(__file__).resolve().parent.parent

DRAINAGE_FILE = (
    BASE_DIR.parent
    / "datasets"
    / "raw"
    / "drainage"
    / "Kottayam_drains.geojson"
)

DEFAULT_LIMIT = 200
MAX_LIMIT = 500


@drainage_bp.route("/", methods=["GET"])
def get_drainage_features():

    if not DRAINAGE_FILE.exists():
        return jsonify({
            "error": "Kottayam drainage dataset not found."
        }), 404

    try:
        limit = int(request.args.get("limit", DEFAULT_LIMIT))
        offset = int(request.args.get("offset", 0))

        if limit < 1 or limit > MAX_LIMIT:
            return jsonify({
                "error": f"Limit must be between 1 and {MAX_LIMIT}."
            }), 400

        if offset < 0:
            return jsonify({
                "error": "Offset cannot be negative."
            }), 400

        with open(DRAINAGE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        all_features = data.get("features", [])
        total = len(all_features)

        selected_features = all_features[offset:offset + limit]

        return jsonify({
            "type": "FeatureCollection",
            "features": selected_features,
            "pagination": {
                "total": total,
                "limit": limit,
                "offset": offset,
                "returned": len(selected_features)
            },
            "coordinate_system": "EPSG:4326",
            "source": "OpenStreetMap",
            "attribution": "© OpenStreetMap contributors"
        }), 200

    except (OSError, json.JSONDecodeError):
        return jsonify({
            "error": "Unable to read the drainage dataset."
        }), 500
