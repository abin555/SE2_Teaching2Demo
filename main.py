import secrets
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {
    "jenna": "password123",
    "aidan": "password456",
}

TOKENS = {}


@app.post("/login")
def login():
    body = request.get_json()
    username = body.get("username")
    password = body.get("password")

    if USERS.get(username) != password:
        return jsonify({"error": "Invalid credentials"}), 401

    token = secrets.token_hex(32)
    TOKENS[token] = username
    return token + "\n"


@app.get("/protected")
def protected():
    token = request.headers.get("Authorization")

    if token not in TOKENS:
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({"message": f"Hello, {TOKENS[token]}!"})


if __name__ == "__main__":
    app.run(debug=True)