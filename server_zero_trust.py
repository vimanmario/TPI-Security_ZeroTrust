from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

SENZORI_VALIDE = {
    "senzor1": "token123",
    "senzor2": "token456",
    "senzor3": "token789"
}

@app.route("/send_data", methods=["POST"])
def send_data():
    data = request.json
    token = data.get("token")
    senzor_id = data.get("id")
    temperatura = data.get("temperature")

    if token not in SENZORI_VALIDE.values():
        return jsonify({"status": "error", "message": "Unauthorized sensor"}), 401

    if SENZORI_VALIDE.get(senzor_id) != token:
        return jsonify({"status": "error", "message": "Invalid token for this sensor"}), 403

    timestamp = datetime.now().isoformat()
    print(f"[INFO] Date primite de la senzor {senzor_id}: {temperatura}°C la {timestamp}")

    return jsonify({"status": "ok", "timestamp": timestamp})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
