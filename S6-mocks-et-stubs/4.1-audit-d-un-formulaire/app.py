from flask import Flask, request, jsonify, session

app = Flask(__name__)
app.secret_key = "secret"

USERS = {
    "user1": {"password": "pass1", "role": "user"},
    "admin": {"password": "adminpass", "role": "admin"}
}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    user = USERS.get(data.get("username"))
    if user and user["password"] == data.get("password"):
        session["username"] = data.get("username")
        session["role"] = user["role"]
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401

@app.route("/submit", methods=["POST"])
def submit():
    if "username" not in session:
        return jsonify({"message": "Unauthorized"}), 401
    content = request.json.get("content", "")
    # Simple XSS filter: reject if script tag found
    if "<script>" in content.lower():
        return jsonify({"message": "Malicious content detected"}), 400
    return jsonify({"message": "Content accepted"}), 200

@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return jsonify({"message": "Forbidden"}), 403
    return jsonify({"message": "Welcome, admin"}), 200

if __name__ == "__main__":
    app.run(debug=True)
