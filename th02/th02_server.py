import json, os
from flask import Flask, request, jsonify

app = Flask(__name__)
FILE = os.path.join(os.path.dirname(__file__), "devices.json")

def doc():
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)["devices"]

def ghi(devices):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump({"devices": devices}, f, ensure_ascii=False, indent=2)

@app.route("/api/devices", methods=["GET"])
def lay():
    devices = doc()
    loai = request.args.get("type")
    ma = request.args.get("id")

    if loai: 
        res = []
        for d in devices: 
            if d["type"] == loai:
                res.append(d)
        devices = res

    if ma: 
        res = []
        for d in devices: 
            if d["id"] == ma:
                res.append(d)
        devices = res

    return jsonify({"count": len(devices), "devices": devices}), 200

@app.route("/api/devices", methods=["POST"])
def them():
    moi = request.get_json(silent=True)
    truong = ["id", "name", "type", "ip", "status"]
    if moi is None or any(not moi.get(t) for t in truong):
        return jsonify({"error": "..."}), 400

    devices = doc()
    if any(d["id"] == moi["id"] for d in devices):
        return jsonify({"error": "Trung id"}), 409
    devices.append({t: moi[t] for t in truong})
    ghi(devices)
    return jsonify({"message": "Da them", "device": moi}), 201

if __name__ == "__main__":
    app.run(host="127.0.0.1", port = 8001)