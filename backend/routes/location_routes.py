
from flask import Blueprint, request, jsonify
from database import get_db_connection
import sqlite3

location_bp = Blueprint("location", __name__)


# Validate geographical coordinates
def validate_coordinate(value, name, minimum, maximum):
    if value is None:
        return None

    # Boolean values must not be accepted as numbers
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a valid number")

    if not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a valid number")

    if not minimum <= value <= maximum:
        raise ValueError(
            f"{name} must be between {minimum} and {maximum}"
        )

    return float(value)


# Add a new location
@location_bp.route("/", methods=["POST"])
def add_location():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A valid JSON object is required"}), 400

    area_name = data.get("area_name")
    address = data.get("address")

    if not isinstance(area_name, str) or not area_name.strip():
        return jsonify({"error": "Area name is required"}), 400

    try:
        latitude = validate_coordinate(
            data.get("latitude"), "Latitude", -90, 90
        )

        longitude = validate_coordinate(
            data.get("longitude"), "Longitude", -180, 180
        )

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    connection = None

    try:
        connection = get_db_connection()

        cursor = connection.execute("""
            INSERT INTO locations
            (area_name, address, latitude, longitude)
            VALUES (?, ?, ?, ?)
        """, (
            area_name.strip(),
            address,
            latitude,
            longitude
        ))

        connection.commit()

        return jsonify({
            "message": "Location added successfully",
            "location_id": cursor.lastrowid
        }), 201

    except sqlite3.Error:
        return jsonify({
            "error": "Unable to save location"
        }), 500

    finally:
        if connection:
            connection.close()


# View all locations
@location_bp.route("/", methods=["GET"])
def get_locations():
    connection = get_db_connection()

    try:
        locations = connection.execute(
            "SELECT * FROM locations ORDER BY id DESC"
        ).fetchall()

        return jsonify([dict(location) for location in locations])

    finally:
        connection.close()


# View one location
@location_bp.route("/<int:location_id>", methods=["GET"])
def get_location(location_id):
    connection = get_db_connection()

    try:
        location = connection.execute(
            "SELECT * FROM locations WHERE id = ?",
            (location_id,)
        ).fetchone()

        if location is None:
            return jsonify({"error": "Location not found"}), 404

        return jsonify(dict(location))

    finally:
        connection.close()


# Delete location - temporarily disabled until authentication is implemented
@location_bp.route("/<int:location_id>", methods=["DELETE"])
def delete_location(location_id):
    return jsonify({
        "error": "Location deletion is temporarily disabled until authentication is implemented."
    }), 403
