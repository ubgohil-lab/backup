from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask is working!"

# GET API
@app.route("/get", methods=["GET"])
def get_data():
    return jsonify({"message": "GET API working"})

# POST API
@app.route("/post", methods=["POST"])
def post_data():
    return jsonify({"message": "POST API working"})

# PUT API
@app.route("/put", methods=["PUT"])
def put_data():
    return jsonify({"message": "PUT API working"})

# DELETE API
@app.route("/delete", methods=["DELETE"])
def delete_data():
    return jsonify({"message": "DELETE API working"})

if __name__ == "__main__":
    app.run(debug=True)
