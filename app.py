from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow all origins

# In-memory database
expenses = []
next_id = 1

# Utility function
def find_index(exp_id):
    for i, exp in enumerate(expenses):
        if exp["id"] == exp_id:
            return i
    return None


@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "Server running"})


# GET all expenses
@app.route("/expenses", methods=["GET"])
def get_expenses():
    return jsonify(expenses), 200


# GET single expense
@app.route("/expenses/<int:exp_id>", methods=["GET"])
def get_expense(exp_id):
    idx = find_index(exp_id)
    if idx is None:
        return jsonify({"error": "Not found"}), 404
    return jsonify(expenses[idx]), 200


# POST add new expense
@app.route("/expenses", methods=["POST"])
def add_expense():
    global next_id
    data = request.json

    if not data or "title" not in data or "amount" not in data:
        return jsonify({"error": "title and amount required"}), 400

    new_exp = {
        "id": next_id,
        "title": data["title"],
        "amount": float(data["amount"])
    }

    expenses.append(new_exp)
    next_id += 1
    return jsonify(new_exp), 201


# PUT update an expense
@app.route("/expenses/<int:exp_id>", methods=["PUT"])
def update_expense(exp_id):
    idx = find_index(exp_id)
    if idx is None:
        return jsonify({"error": "Not found"}), 404

    data = request.json
    if not data:
        return jsonify({"error": "Bad request"}), 400

    if "title" in data:
        expenses[idx]["title"] = data["title"]
    if "amount" in data:
        expenses[idx]["amount"] = float(data["amount"])

    return jsonify(expenses[idx]), 200


# DELETE an expense
@app.route("/expenses/<int:exp_id>", methods=["DELETE"])
def delete_expense(exp_id):
    idx = find_index(exp_id)
    if idx is None:
        return jsonify({"error": "Not found"}), 404

    deleted = expenses.pop(idx)
    return jsonify({"deleted": deleted}), 200


# Run the server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

