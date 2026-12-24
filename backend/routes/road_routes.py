
from flask import Blueprint, request, jsonify
from pathlib import Path
import shapefile

road_bp = Blueprint("roads", __name__)

# Locate the Kottayam road shapefile
BASE_DIR = Path(__file__).resolve().parent.parent
ROAD_FILE = (
    BASE_DIR.parent
    / "datasets"
    / "processed"
    / "roads"
    / "Kottayam_roads.shp"
)

DEFAULT_LIMIT = 200
MAX_LIMIT = 500


@road_bp.route("/", methods=["GET"])
def get_roads():

    if not ROAD_FILE.exists():
        return jsonify({
            "error": "Kottayam road dataset not found."
        }), 404

    # Read query parameters
    try:
        limit = int(request.args.get("limit", DEFAULT_LIMIT))
        offset = int(request.args.get("offset", 0))
    except ValueError:
        return jsonify({
            "error": "Limit and offset must be integers."
        }), 400

    if limit < 1 or limit > MAX_LIMIT:
        return jsonify({
            "error": f"Limit must be between 1 and {MAX_LIMIT}."
        }), 400

    if offset < 0:
        return jsonify({
            "error": "Offset cannot be negative."
        }), 400

    category_filter = request.args.get("category")
    block_filter = request.args.get("block_id")

    features = []
    total = 0

    try:
        reader = shapefile.Reader(str(ROAD_FILE))

        field_names = [
            field[0] for field in reader.fields[1:]
        ]

        for shape_record in reader.iterShapeRecords():

            properties = dict(zip(
                field_names,
                shape_record.record
            ))

            # Apply category filter
            if category_filter:
                if str(properties.get("RoadCatego", "")).strip().lower() != category_filter.strip().lower():
                    continue

            # Apply block filter
            if block_filter:
                if str(properties.get("BLOCK_ID", "")).strip().lower() != block_filter.strip().lower():
                    continue

            # Count matching records
            if total >= offset and len(features) < limit:

                features.append({
                    "type": "Feature",
                    "geometry": shape_record.shape.__geo_interface__,
                    "properties": properties
                })

            total += 1

        reader.close()

        return jsonify({
            "type": "FeatureCollection",
            "features": features,
            "pagination": {
                "total": total,
                "limit": limit,
                "offset": offset,
                "returned": len(features)
            },
            "coordinate_system": "EPSG:4326"
        }), 200

    except Exception:
        return jsonify({
            "error": "Unable to read the Kottayam road dataset."
        }), 500
