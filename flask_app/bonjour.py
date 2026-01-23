from flask import Flask, jsonify, request

app = Flask(__name__)

students  = [
    {"id" : 1, "name" : "Saad", "age" : 25},
    { "id" : 2, "name" : "Yassine", "age" : 44}]

@app.route("/")
def home():
    return "Bienvenu dans l'API"

if __name__ == "__main__":
    app.run(debug=True)