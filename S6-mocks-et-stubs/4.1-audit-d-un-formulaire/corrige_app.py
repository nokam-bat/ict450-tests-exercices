from flask import Flask, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "secret123"

users = {
    "admin": {"password": "adminpass", "role": "admin"},
    "alice": {"password": "alice123", "role": "user"}
}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    user = users.get(username)
    if user and user["password"] == password:
        session["user"] = username
        return jsonify({"message": "Login successful"})
    return jsonify({"message": "Login failed"}), 401

@app.route("/submit", methods=["POST"])
def submit():
    data = request.form
    comment = data.get("comment", "")
    return f"Votre message : {comment}"

@app.route("/admin", methods=["GET"])
def admin_panel():
    if session.get("user") == "admin":
        return "Bienvenue sur la page admin"
    return "Accès refusé", 403
