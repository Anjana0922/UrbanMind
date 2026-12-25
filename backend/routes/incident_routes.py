
from flask import Blueprint, request, jsonify
from database import get_db_connection
from datetime import date

incident_bp = Blueprint("incident", __name__)

VALID_INFRASTRUCTURE_TYPES = {
    "road",
    "water_pipeline",
    "drainage"
}

VALID_STATUSES = {
    "pending",
    "verified",
    "in_progress",
    "resolved"
}


# Register a new infrastructure incident
@incident_bp.route("/", methods=["POST"])
def add_incident():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    infrastructure_type = data.get("infrastructure_type")
    incident_type = data.get("incident_type")
    description = data.get("description")
    location_id = data.get("location_id")
    incident_date = data.get("incident_date")

    if not isinstance(infrastructure_type, str) or infrastructure_type not in VALID_INFRASTRUCTURE_TYPES:
        return jsonify({"error": "Invalid infrastructure type"}), 400

    if not isinstance(incident_type, str) or not incident_type.strip():
        return jsonify({"error": "Incident type is required"}), 400

    if not isinstance(description, str) or not description.strip():
        return jsonify({"error": "Description is required"}), 400

    if location_id is not None:
        if type(location_id) is not int or location_id <= 0:
            return jsonify({"error": "Invalid location ID"}), 400

    if incident_date is not None:
        if not isinstance(incident_date, str):
            return jsonify({"error": "Invalid date. Use YYYY-MM-DD"}), 400

        try:
            date.fromisoformat(incident_date)
        except ValueError:
            return jsonify({"error": "Invalid date. Use YYYY-MM-DD"}), 400

    connection = get_db_connection()

    try:
        if location_id is not None:
            location = connection.execute(
                "SELECT id FROM locations WHERE id = ?",
                (location_id,)
            ).fetchone()

            if location is None:
                return jsonify({"error": "Location not found"}), 404

        cursor = connection.execute(
            """
            INSERT INTO incidents (
                location_id,
                infrastructure_type,
                incident_type,
                description,
                incident_date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                location_id,
                infrastructure_type,
                incident_type.strip(),
                description.strip(),
                incident_date
            )
        )

        connection.commit()

        return jsonify({
            "message": "Incident reported successfully",
            "incident_id": cursor.lastrowid
        }), 201

    finally:
        connection.close()


# View all incidents with optional filters
@incident_bp.route("/", methods=["GET"])
def get_incidents():
    infrastructure_type = request.args.get("infrastructure_type")
    status = request.args.get("status")

    if infrastructure_type and infrastructure_type not in VALID_INFRASTRUCTURE_TYPES:
        return jsonify({"error": "Invalid infrastructure type"}), 400

    if status and status not in VALID_STATUSES:
        return jsonify({"error": "Invalid status"}), 400

    query = """
        SELECT
            i.*,
            l.area_name,
            l.address
        FROM incidents i
        LEFT JOIN locations l ON i.location_id = l.id
        WHERE 1 = 1
    """

    params = []

    if infrastructure_type:
        query += " AND i.infrastructure_type = ?"
        params.append(infrastructure_type)

    if status:
        query += " AND i.status = ?"
        params.append(status)

    query += " ORDER BY i.created_at DESC"

    connection = get_db_connection()

    try:
        rows = connection.execute(query, params).fetchall()

        return jsonify({
            "total": len(rows),
            "incidents": [dict(row) for row in rows]
        }), 200

    finally:
        connection.close()


# View one incident by ID
@incident_bp.route("/<int:incident_id>", methods=["GET"])
def get_incident(incident_id):
    connection = get_db_connection()

    try:
        row = connection.execute(
            """
            SELECT
                i.*,
                l.area_name,
                l.address
            FROM incidents i
            LEFT JOIN locations l ON i.location_id = l.id
            WHERE i.id = ?
            """,
            (incident_id,)
        ).fetchone()

        if row is None:
            return jsonify({"error": "Incident not found"}), 404

        return jsonify(dict(row)), 200

    finally:
        connection.close()


# Update the status of an incident
@incident_bp.route("/<int:incident_id>/status", methods=["PUT"])
def update_incident_status(incident_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    new_status = data.get("status")

    if not isinstance(new_status, str) or new_status not in VALID_STATUSES:
        return jsonify({
            "error": "Invalid status. Use pending, verified, in_progress or resolved"
        }), 400

    connection = get_db_connection()

    try:
        incident = connection.execute(
            "SELECT id FROM incidents WHERE id = ?",
            (incident_id,)
        ).fetchone()

        if incident is None:
            return jsonify({"error": "Incident not found"}), 404

        connection.execute(
            """
            UPDATE incidents
            SET status = ?
            WHERE id = ?
            """,
            (new_status, incident_id)
        )

        connection.commit()

        return jsonify({
            "message": "Incident status updated successfully",
            "incident_id": incident_id,
            "status": new_status
        }), 200

    finally:
        connection.close()
