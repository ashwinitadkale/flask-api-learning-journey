from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple GET route
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello from your first API!"})

# POST route that takes a number and returns the square
@app.route('/square', methods=['POST','GET'])
def calculate_square():
    data = request.get_json()  # Parse JSON body
    number = data.get("number")  # Extract 'number' key
    if number is None:
        return jsonify({"error": "Missing 'number' in request"}), 400
    return jsonify({"number": number, "square": number * number})

if __name__ == '__main__':
    app.run(debug=True)
