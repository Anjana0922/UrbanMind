
from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3

from database import init_db, get_db_connection
from routes.location_routes import location_bp
from routes.dashboard_routes import dashboard_bp
from routes.road_routes import road_bp
from routes.drainage_routes import drainage_bp
from routes.kwa_routes import kwa_bp
from routes.incident_routes import incident_bp
from routes.repair_routes import repair_bp

app = Flask(__name__)
CORS(app)

# Initialise database
init_db()

# Register blueprints
app.register_blueprint(
    location_bp,
    url_prefix="/api/locations"
)

app.register_blueprint(
    dashboard_bp,
    url_prefix="/api/dashboard"
)

app.register_blueprint(
    road_bp,
    url_prefix="/api/infrastructure/roads"
)

app.register_blueprint(
    drainage_bp,
    url_prefix="/api/infrastructure/drainage"
)

app.register_blueprint(
    kwa_bp,
    url_prefix="/api/observations/kwa"
)

app.register_blueprint(
    incident_bp,
    url_prefix="/api/incidents"
)

app.register_blueprint(
    repair_bp,
    url_prefix="/api/repairs"
)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "UrbanMind Backend is running successfully!"
    })


@app.route("/api/health", methods=["GET"])
def health_check():
    try:
        connection = get_db_connection()
        connection.execute("SELECT 1")
        connection.close()

        return jsonify({
            "status": "success",
            "backend": "working",
            "database": "connected"
        }), 200

    except sqlite3.Error:
        return jsonify({
            "status": "error",
            "backend": "working",
            "database": "unavailable"
        }), 503


if __name__ == "__main__":
    app.run(debug=True, port=5000)
