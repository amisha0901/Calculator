from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"Message" : "API is running successfully"})


@app.route("/hello", methods = ["GET"])
def hello():
    name = request.args.get("name" ,"Amisha")
    return jsonify({"message": f"Hello, {name}"})



if __name__ == "__main__":
    app.run(debug = True)