import os
import json
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join(os.path.dirname(__file__), "submissions.json")


def load_submissions():
    if not os.path.exists(DATA_FILE):
        return [
            {
                "id": 1,
                "name": "Bharat Nage",
                "email": "bharat@example.com",
                "course": "DevOps & Kubernetes",
                "message": "Initial sample entry stored in Flask backend.",
                "submitted_at": "2026-12-07T10:00:00Z"
            }
        ]
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_submissions(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend",
        "pod": os.environ.get("HOSTNAME", "local")
    }), 200


@app.route("/api/submissions", methods=["GET"])
def get_submissions():
    records = load_submissions()
    return jsonify({"count": len(records), "submissions": records}), 200


@app.route("/api/submit", methods=["POST"])
def submit_data():
    data = request.get_json(silent=True) or request.form.to_dict()
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    course = (data.get("course") or "DevOps").strip()
    message = (data.get("message") or "").strip()

    if not name or not email:
        return jsonify({"status": "error", "message": "Name and Email are required."}), 400

    records = load_submissions()
    new_record = {
        "id": len(records) + 1,
        "name": name,
        "email": email,
        "course": course,
        "message": message,
        "submitted_at": datetime.utcnow().isoformat() + "Z",
        "handled_by_pod": os.environ.get("HOSTNAME", "local")
    }
    records.append(new_record)
    save_submissions(records)

    return jsonify({
        "status": "success",
        "message": "Data submitted and processed by Flask backend!",
        "data": new_record
    }), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
