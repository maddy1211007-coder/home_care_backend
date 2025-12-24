from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Home Care Backend Running"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    return jsonify({"message": "Login success"})

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    return jsonify({"message": "Register success"})

@app.route("/book", methods=["POST"])
def book():
    data = request.json
    return jsonify({"message": "Service booked"})

if __name__ == "__main__":
    app.run()
