
from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample users
users = {
    101: {
        "name": "Alice",
        "email": "alice@test.com"
    },
    102: {
        "name": "Bob",
        "email": "bob@test.com"
    }
}

# Demo authentication tokens
tokens = {
    "alice-token": 101,
    "bob-token": 102
}

@app.route("/api/user/<int:user_id>", methods=["GET"])
def get_user(user_id):

    # Check authentication
    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Bearer "):
        return jsonify({"error": "Authentication required"}), 401

    token = auth_header.split(" ", 1)[1]
    logged_in_user = tokens.get(token)

    if logged_in_user is None:
        return jsonify({"error": "Invalid token"}), 401

    # Check authorization
    if logged_in_user != user_id:
        return jsonify({"error": "Access forbidden"}), 403

    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    return jsonify(users[user_id]), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
