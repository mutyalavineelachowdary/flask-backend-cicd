from flask import Flask, jsonify
from flask_cors import CORS
import os
import socket
import datetime

app = Flask(__name__)
CORS(app)

PORT = int(os.getenv("PORT", 5000))
CANDIDATE_NAME = "Vineela Mutyala"

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Flask Backend Running via Jenkins CI/CD Pipeline!",
        "candidate": CANDIDATE_NAME,
        "status": "healthy",
        "service": "backend-api",
        "timestamp": datetime.datetime.utcnow().isoformat()
    })

@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "status": "online",
        "candidate": CANDIDATE_NAME,
        "service": "Flask Python Backend",
        "port": PORT,
        "hostname": socket.gethostname(),
        "pipeline": "Jenkins Declarative CI/CD",
        "version": "1.2.0-jenkins"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "healthy": True,
        "environment": "production-ec2",
        "process_manager": "PM2"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
