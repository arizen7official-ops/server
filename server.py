from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DB_FILE = "db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def save_db(db):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)

@app.route("/get_balance", methods=["GET"])
def get_balance():
    user_id = request.args.get("user_id")
    if not user_id:
        return jsonify({"error": "user_id missing"}), 400
    db = load_db()
    return jsonify({"balance": db.get(str(user_id), 0)})

@app.route("/save_balance", methods=["POST"])
def save_balance():
    data = request.json
    user_id = str(data.get("user_id"))
    balance = data.get("balance")
    if not user_id or balance is None:
        return jsonify({"error": "invalid data"}), 400
    db = load_db()
    db[user_id] = balance
    save_db(db)
    return jsonify({"status": "ok", "balance": balance})

@app.route("/")
def home():
    return "Balance API is working!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
