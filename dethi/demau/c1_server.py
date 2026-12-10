from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/temperature", methods=["GET"])
def doi_nhiet():
    c = request.args.get("c")
    if c is None:
        return jsonify({"error": "Thieu tham so c"}), 400
    try: 
        c = float(c)
    except ValueError: 
        return jsonify({"error": "c phai la so"}), 400
    f = c * 9/5 + 32
    return jsonify({"c": c, "f": f}), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
