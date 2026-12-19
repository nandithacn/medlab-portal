from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# In-memory store for demonstration (swap with PostgreSQL/MongoDB for production)
reports = [
    {"id": 101, "patient": "Aarav Sharma", "test": "Complete Blood Count (CBC)", "status": "Normal", "date": "2026-12-18"},
    {"id": 102, "patient": "Priya Nair", "test": "Lipid Profile", "status": "Pending", "date": "2026-12-19"},
]

@app.route("/")
def home():
    return render_template("index.html", reports=reports)

@app.route("/api/reports", methods=["GET", "POST"])
def handle_reports():
    if request.method == "POST":
        data = request.get_json()
        new_report = {
            "id": max([r["id"] for r in reports], default=100) + 1,
            "patient": data["patient"],
            "test": data["test"],
            "status": data.get("status", "Pending"),
            "date": datetime.now().strftime("%Y-%m-%d"),
        }
        reports.append(new_report)
        return jsonify(new_report), 201
    return jsonify(reports)

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
