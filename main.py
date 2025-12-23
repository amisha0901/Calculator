from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculator/addition", methods = ['POST'])
def addition():
    user_data = request.form
    print("user_data:", user_data)
    a = eval(user_data['a'])
    b = eval(user_data['b'])
    add = a + b
    print(f"Addition of {a} and {b} is {add}")  #1020

    return jsonify({"Result": f"Addition of {a} and {b} is {add}"})


@app.route("/calculator/multiplication", methods = ['POST'])
def multiplication():
    data = request.get_json()
    print("User Data:", data)
    x = data['x']
    y = data['y']
    mul = x * y
    return jsonify ({"Result": f"Multiplication of {x} and {y} is {mul}"})


@app.route("/calculator/division", methods = ['POST'])
def division():
    user_data = request.form
    print("user_data:", user_data)
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))
    div = a / b

    return jsonify ({"Result": f"{a} divided by {b} is {round(div, 3)}"})

if __name__ == "__main__":
    app.run(host = '0.0.0.0', port = 5000 , debug = True)
