
from flask import Blueprint, request, jsonify
from database import get_db_connection
from datetime import date

repair_bp = Blueprint("repair", __name__)


# Record a repair for an infrastructure incident
@repair_bp.route("/", methods=["POST"])
def add_repair():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    incident_id = data.get("incident_id")
    description = data.get("description")
    repair_date = data.get("repair_date")
    maintenance_cost = data.get("maintenance_cost")

    if type(incident_id) is not int or incident_id <= 0:
        return jsonify({"error": "Valid incident ID is required"}), 400

    if not isinstance(description, str) or not description.strip():
        return jsonify({"error": "Repair description is required"}), 400

    if repair_date is not None:
        if not isinstance(repair_date, str):
            return jsonify({"error": "Invalid repair date. Use YYYY-MM-DD"}), 400

        try:
            date.fromisoformat(repair_date)
        except ValueError:
            return jsonify({"error": "Invalid repair date. Use YYYY-MM-DD"}), 400

    if maintenance_cost is not None:
        if isinstance(maintenance_cost, bool) or not isinstance(maintenance_cost, (int, float)):
            return jsonify({"error": "Maintenance cost must be a number"}), 400

        if maintenance_cost < 0:
            return jsonify({"error": "Maintenance cost cannot be negative"}), 400

    connection = get_db_connection()

    try:
        incident = connection.execute(
            "SELECT id FROM incidents WHERE id = ?",
            (incident_id,)
        ).fetchone()

        if incident is None:
            return jsonify({"error": "Incident not found"}), 404

        cursor = connection.execute(
            """
            INSERT INTO repairs (
                incident_id,
                repair_date,
                description,
                maintenance_cost
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                incident_id,
                repair_date,
                description.strip(),
                maintenance_cost
            )
        )

        connection.commit()

        return jsonify({
            "message": "Repair recorded successfully",
            "repair_id": cursor.lastrowid,
            "incident_id": incident_id
        }), 201

    finally:
        connection.close()


# View all repairs or filter by incident ID
@repair_bp.route("/", methods=["GET"])
def get_repairs():
    incident_id = request.args.get("incident_id")

    if incident_id is not None:
        if not incident_id.isdigit() or int(incident_id) <= 0:
            return jsonify({"error": "Invalid incident ID"}), 400

    query = """
        SELECT
            r.*,
            i.incident_type,
            i.infrastructure_type,
            i.description AS incident_description
        FROM repairs r
        JOIN incidents i ON r.incident_id = i.id
    """

    params = []

    if incident_id is not None:
        query += " WHERE r.incident_id = ?"
        params.append(int(incident_id))

    query += " ORDER BY r.created_at DESC"

    connection = get_db_connection()

    try:
        rows = connection.execute(query, params).fetchall()

        return jsonify({
            "total": len(rows),
            "repairs": [dict(row) for row in rows]
        }), 200

    finally:
        connection.close()


# View one repair by ID
@repair_bp.route("/<int:repair_id>", methods=["GET"])
def get_repair(repair_id):
    connection = get_db_connection()

    try:
        row = connection.execute(
            """
            SELECT
                r.*,
                i.incident_type,
                i.infrastructure_type,
                i.description AS incident_description
            FROM repairs r
            JOIN incidents i ON r.incident_id = i.id
            WHERE r.id = ?
            """,
            (repair_id,)
        ).fetchone()

        if row is None:
            return jsonify({"error": "Repair record not found"}), 404

        return jsonify(dict(row)), 200

    finally:
        connection.close()
