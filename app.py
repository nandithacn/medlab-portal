from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Richer sample data
reports = [
    {
        "id": 1,
        "patient_id": "PT-1001",
        "patient_name": "Aarav Sharma",
        "age": 34,
        "gender": "Male",
        "doctor": "Dr. Kavya Rao",
        "category": "Hematology",
        "test_name": "Complete Blood Count (CBC)",
        "result_value": "14.2 g/dL",
        "normal_range": "13.0 - 17.0 g/dL",
        "status": "Normal",
        "date": "2026-12-18",
        "notes": "All blood indices within healthy limits."
    },
    {
        "id": 2,
        "patient_id": "PT-1002",
        "patient_name": "Priya Nair",
        "age": 29,
        "gender": "Female",
        "doctor": "Dr. Arvind Menon",
        "category": "Endocrinology",
        "test_name": "Thyroid Profile (TSH)",
        "result_value": "6.8 mIU/L",
        "normal_range": "0.4 - 4.0 mIU/L",
        "status": "Critical",
        "date": "2026-12-18",
        "notes": "Elevated TSH; follow-up consultation recommended."
    },
    {
        "id": 3,
        "patient_id": "PT-1003",
        "patient_name": "Rohan Mehta",
        "age": 45,
        "gender": "Male",
        "doctor": "Dr. Sneha Kulkarni",
        "category": "Biochemistry",
        "test_name": "HbA1c",
        "result_value": "6.1 %",
        "normal_range": "< 5.7 %",
        "status": "Pending Review",
        "date": "2026-12-19",
        "notes": "Borderline pre-diabetic reading."
    },
    {
        "id": 4,
        "patient_id": "PT-1004",
        "patient_name": "Ananya Iyer",
        "age": 52,
        "gender": "Female",
        "doctor": "Dr. Kavya Rao",
        "category": "Cardiology",
        "test_name": "Lipid Profile (LDL)",
        "result_value": "92 mg/dL",
        "normal_range": "< 100 mg/dL",
        "status": "Normal",
        "date": "2026-12-19",
        "notes": "Optimal cholesterol levels."
    },
    {
        "id": 5,
        "patient_id": "PT-1005",
        "patient_name": "Vikram Desai",
        "age": 38,
        "gender": "Male",
        "doctor": "Dr. Arvind Menon",
        "category": "Biochemistry",
        "test_name": "Vitamin D (25-OH)",
        "result_value": "14 ng/mL",
        "normal_range": "30 - 100 ng/mL",
        "status": "Follow-up",
        "date": "2026-12-17",
        "notes": "Deficiency noted; supplementation advised."
    }
]

next_id = 6

@app.route("/")
def index():
    return render_template("index.html", reports=reports)

@app.route("/api/reports", methods=["GET"])
def get_reports():
    return jsonify(reports)

@app.route("/api/reports", methods=["POST"])
def add_report():
    global next_id
    data = request.get_json() or {}
    patient_id = (data.get("patient_id") or "").strip().upper()

    if not patient_id:
        # Auto-generate a unique ID if left blank
        existing_ids = {r["patient_id"].upper() for r in reports}
        while f"PT-{1000 + next_id}" in existing_ids:
            next_id += 1
        patient_id = f"PT-{1000 + next_id}"
    else:
        # Reject duplicate Patient IDs
        if any(r["patient_id"].upper() == patient_id for r in reports):
            return jsonify({"error": f"Patient ID '{patient_id}' already exists. Please use a unique ID."}), 409

    new_report = {
        "id": next_id,
        "patient_id": patient_id,
        "patient_name": data.get("patient_name", "Unknown"),
        "age": int(data.get("age") or 0),
        "gender": data.get("gender", "Other"),
        "doctor": data.get("doctor", "Unassigned"),
        "category": data.get("category", "General"),
        "test_name": data.get("test_name", "General Test"),
        "result_value": data.get("result_value", "-"),
        "normal_range": data.get("normal_range", "-"),
        "status": data.get("status", "Pending Review"),
        "date": data.get("date") or datetime.now().strftime("%Y-%m-%d"),
        "notes": data.get("notes", "")
    }
    reports.insert(0, new_report)
    next_id += 1
    return jsonify(new_report), 201

@app.route("/api/reports/<int:report_id>/status", methods=["PATCH"])
def update_status(report_id):
    data = request.get_json() or {}
    new_status = data.get("status")
    for r in reports:
        if r["id"] == report_id:
            if new_status:
                r["status"] = new_status
            return jsonify(r), 200
    return jsonify({"error": "Report not found"}), 404

@app.route("/api/reports/<int:report_id>", methods=["DELETE"])
def delete_report(report_id):
    global reports
    reports = [r for r in reports if r["id"] != report_id]
    return jsonify({"deleted": report_id}), 200

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)