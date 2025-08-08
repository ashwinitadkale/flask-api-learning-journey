from flask import Flask, jsonify

app = Flask(__name__)

# Root route
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello from your first API!"})

# New route 1: Return a hardcoded cat fact
@app.route('/fact', methods=['GET'])
def cat_fact():
    return jsonify({"fact": "Cats have five toes on their front paws but only four on their back paws."})

# New route 2: Return the square of a number from URL
@app.route('/square/<int:num>', methods=['GET'])
def square(num):
    return jsonify({"number": num, "square": num * num})

if __name__ == '__main__':
    app.run(debug=True)
