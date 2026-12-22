
from flask import Flask, jsonify
from flask_cors import CORS
from database import init_db
from routes.location_routes import location_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(
    location_bp,
    url_prefix="/api/locations"
)

# Initialise database
init_db()


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "UrbanMind Backend is running successfully!"
    })


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "success",
        "message": "Backend and database are working correctly."
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
