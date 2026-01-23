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

    #endpoint pour lister les students

@app.route('/students', methods=['GET'])
#methode http pour retourner les students
def get_students():
    return jsonify(students)
    #Ajouter un etudiant avec le POST
@app.route('/students', methods = ['POST'])
def add_student():
    new_student = request.get_json()
    new_student['id'] = len(students) + 1
    students.append(new_student)
    return jsonify(students), 201

#LE CODE 201 pour dire que la création est réussite
