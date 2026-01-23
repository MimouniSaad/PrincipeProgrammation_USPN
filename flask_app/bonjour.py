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




@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    student = next((s for s in students if s['id'] == id), None)
    if student:
        return jsonify(student)

    return jsonify({"erreur" : "l etudiant n existe pas"}), 404

#update data using methods =['PUT']
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    student = next((s for s in students if s['id'] == id), None)
    if not student:
        return jsonify({"message" : "Etudiant non trouvé"}), 404

    data = request.get_json()
    student.update(data) #mettre à jour la data
    return jsonify(student), 201


#Supprimer un etudiant using methods=['DELETE']

@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s['id'] != id]
    return jsonify({"message" : "Etudiant supprimé"}), 200