from flask import Flask, jsonify, request

app = Flask(__name__)

salaries  = [
    {"id" : 1, "name" : "Salarié1", "Salaire" : 3200},
    {"id" : 2, "name" : "Salarié2", "Salaire" : 4000},
    {"id": 3, "name" : "Salarié3", "Salaire" : 5000},]

@app.route("/")
def home():
    return "Bienvenu dans l'entreprise"



if __name__ == "__main__":
    app.run(debug=True)

#method GET pour lister les salariés

@app.route('/salaries', methods=['GET'])
def get_all():
    return jsonify(salaries)
#method POST pour l'ajout de salarié
@app.route('/salaries', methods = ['POST'])
def add_salaries():
    new_salarie = request.get_json()
    new_salarie['id'] = len(salaries) + 1
    salaries.append(new_salarie)
    return jsonify(salaries), 201


#method GET avec ID pour lister le salarié spécifique
@app.route('/salaries/<int:id>', methods=['GET'])
def get_salarie(id):
    salarie = next((s for s in salaries if s['id'] == id), None)
    if salarie:
        return jsonify(salarie)

    return jsonify({"Erreur" : "Le salarié n'existe pas"}), 404

#method PUT pour modifier les infos d'un salarié
@app.route('/salaries/<int:id>', methods=['PUT'])
def update_salarie(id):
    salarie = next((s for s in salaries if s['id'] == id), None)
    if not salarie:
        return jsonify({"Message" : "Salarié non trouvé"}), 404

    data = request.get_json()
    salarie.update(data) #mettre à jour la data
    return jsonify(salarie), 201


#method DELETE pour supprimer un salarié

@app.route('/salaries/<int:id>', methods=['DELETE'])
def delete_salarie(id):
    global salaries
    salaries = [s for s in salaries if s['id'] != id]
    return jsonify({"Message" : "Salarié supprimé"}), 200