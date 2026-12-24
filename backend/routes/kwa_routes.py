
from flask import Blueprint, request, jsonify
from pathlib import Path
import csv

kwa_bp = Blueprint("kwa", __name__)

BASE_DIR = Path(__file__).resolve().parent.parent

KWA_FILE = (
    BASE_DIR.parent
    / "datasets"
    / "processed"
    / "documents"
    / "kwa_observations_structured.csv"
)

DEFAULT_LIMIT = 200
MAX_LIMIT = 500


def load_kwa_observations():
    if not KWA_FILE.exists():
        raise FileNotFoundError("KWA observations file not found.")

    with open(KWA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


@kwa_bp.route("/", methods=["GET"])
def get_kwa_observations():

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

        observations = load_kwa_observations()

        location_filter = request.args.get("location")
        category_filter = request.args.get("category")
        infrastructure_filter = request.args.get("infrastructure_type")

        if location_filter:
            observations = [
                row for row in observations
                if location_filter.strip().lower()
                in row.get("location", "").lower()
            ]

        if category_filter:
            observations = [
                row for row in observations
                if row.get("category", "").lower()
                == category_filter.strip().lower()
            ]

        if infrastructure_filter:
            observations = [
                row for row in observations
                if row.get("infrastructure_type", "").lower()
                == infrastructure_filter.strip().lower()
            ]

        total = len(observations)
        selected = observations[offset:offset + limit]

        return jsonify({
            "status": "success",
            "observations": selected,
            "pagination": {
                "total": total,
                "limit": limit,
                "offset": offset,
                "returned": len(selected)
            },
            "source": "Kerala Water Authority Internal Audit Report",
            "data_origin": "real_document"
        }), 200

    except FileNotFoundError:
        return jsonify({
            "error": "KWA observations dataset not found."
        }), 404

    except (OSError, csv.Error):
        return jsonify({
            "error": "Unable to read KWA observations."
        }), 500

    except ValueError:
        return jsonify({
            "error": "Limit and offset must be integers."
        }), 400


@kwa_bp.route("/<string:observation_id>", methods=["GET"])
def get_kwa_observation(observation_id):

    try:
        observations = load_kwa_observations()

        for observation in observations:
            if observation.get("observation_id") == observation_id:
                return jsonify({
                    "status": "success",
                    "observation": observation
                }), 200

        return jsonify({
            "error": "KWA observation not found."
        }), 404

    except FileNotFoundError:
        return jsonify({
            "error": "KWA observations dataset not found."
        }), 404

    except (OSError, csv.Error):
        return jsonify({
            "error": "Unable to read KWA observations."
        }), 500
