
from flask import Blueprint, request, jsonify
from database import get_db_connection

location_bp = Blueprint("location", __name__)


# Add a new location
@location_bp.route("/", methods=["POST"])
def add_location():
    data = request.get_json(silent=True) or {}

    area_name = data.get("area_name")
    address = data.get("address")
    latitude = data.get("latitude")
    longitude = data.get("longitude")

    if not area_name:
        return jsonify({"error": "Area name is required"}), 400

    try:
        connection = get_db_connection()

        cursor = connection.execute("""
            INSERT INTO locations
            (area_name, address, latitude, longitude)
            VALUES (?, ?, ?, ?)
        """, (area_name, address, latitude, longitude))

        connection.commit()
        location_id = cursor.lastrowid
        connection.close()

        return jsonify({
            "message": "Location added successfully",
            "location_id": location_id
        }), 201

    except Exception as error:
        return jsonify({"error": str(error)}), 500


# View all locations
@location_bp.route("/", methods=["GET"])
def get_locations():
    connection = get_db_connection()

    locations = connection.execute(
        "SELECT * FROM locations ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(location) for location in locations])


# View one location
@location_bp.route("/<int:location_id>", methods=["GET"])
def get_location(location_id):
    connection = get_db_connection()

    location = connection.execute(
        "SELECT * FROM locations WHERE id = ?",
        (location_id,)
    ).fetchone()

    connection.close()

    if location is None:
        return jsonify({"error": "Location not found"}), 404

    return jsonify(dict(location))


# Delete a location
@location_bp.route("/<int:location_id>", methods=["DELETE"])
def delete_location(location_id):
    connection = get_db_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM locations WHERE id = ?",
            (location_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Location not found"}), 404

        return jsonify({"message": "Location deleted successfully"})

    except Exception:
        return jsonify({
            "error": "Cannot delete location because it is being used by another record."
        }), 409

    finally:
        connection.close()
