from flask import Flask, render_template, jsonify
from pathlib import Path
import random
import json
from flask import request

app = Flask(__name__, static_folder="static", template_folder="templates")

TOWNS = {}

DATA_DIR = Path(__file__).parent / "data"
for p in sorted(DATA_DIR.glob("*.json")):
    try:
        with p.open(encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
            continue
    
    TOWNS[p.name] = data

def pick_random():
    lang = request.args.get("lang")
    if f"{lang}.json" not in TOWNS:
        return {}

    t = random.choice(TOWNS[f"{lang}.json"])
    return {"name_lang": t.get("name_lang", ""), "name": t.get("name", ""), "link": t.get("link", ""), "alt_name": t.get("alt_name", "")}


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/random")
def api_random():
    return jsonify(pick_random())

@app.route("/api/stats")
def api_stats():
    lang = request.args.get("lang")
    if f"{lang}.json" not in TOWNS:
        return {}
    
    return jsonify({
        "total": len(TOWNS[f"{lang}.json"]),
        "done": sum(1 for t in TOWNS[f"{lang}.json"] if t.get("done"))
    })

@app.route("/api/done", methods=["POST"])
def mark_translated():
    lang = request.args.get("lang")
    DATA_PATH = DATA_DIR / f"{lang}.json"
    data = request.get_json(silent=True)
    if not data or not data.get("name"):
        return jsonify({"error": "must provide 'name'"}), 400

    for town in TOWNS[f"{lang}.json"]:
        if town.get("name") == data.get("name"):
            town["done"] = True
            try:
                with DATA_PATH.open("w", encoding="utf-8") as f:
                    json.dump(TOWNS[f"{lang}.json"], f, ensure_ascii=False, indent=2)
            except Exception:
                return jsonify({"error": "failed to save data"}), 500
            return jsonify({"ok": True}), 200

    return jsonify({"error": "town not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
