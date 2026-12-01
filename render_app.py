
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app, origins=[
    "https://netguard-website-gray.vercel.app"
])

@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "status": "online",
        "mode": "online_demo",
        "message": "NetGuard online demo is ready"
    })

@app.route("/api/scan", methods=["POST"])
def scan():
    # Clearly labelled sample results for demonstration.
    devices = [
        {
            "ip": "192.168.1.10",
            "hostname": "Demo-Computer",
            "ports": [80, 443],
            "status": "Demo"
        },
        {
            "ip": "192.168.1.20",
            "hostname": "Demo-Device",
            "ports": [53],
            "status": "Demo"
        }
    ]

    return jsonify({
        "mode": "online_demo",
        "local_ip": "Demo network",
        "network": "192.168.1.0/24 (sample)",
        "devices": devices,
        "total_devices": len(devices),
        "total_open_ports": 3
    })
