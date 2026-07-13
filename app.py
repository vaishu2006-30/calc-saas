from flask import Flask, request, jsonify, render_template
from calculator_core.operations import add, subtract, multiply, divide

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    a, b = data["a"], data["b"]
    result = {
        "add": add(a, b),
        "subtract": subtract(a, b),
        "multiply": multiply(a, b),
        "divide": divide(a, b)
    }
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)