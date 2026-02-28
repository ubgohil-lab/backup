from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Connect MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["college_db"]
collection = db["students"]

# ---------------- REGISTER ----------------
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    
    if collection.find_one({"s_id": data["s_id"]}):
        return jsonify({"message": "Student already exists"}), 400
    
    collection.insert_one(data)
    return jsonify({"message": "Registration successful"})

# ---------------- LOGIN ----------------
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    
    user = collection.find_one({
        "s_id": data["s_id"],
        "password": data["password"]
    })
    
    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == "__main__":
    app.run(debug=True)