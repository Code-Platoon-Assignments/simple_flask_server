from flask import Flask, jsonify

from students import students



app = Flask(__name__)


@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)


@app.route('/old_students', methods=['GET'])
def old_students():
    older_students = []
    for s in students:
        if s["age"] > 20:
            older_students.append(s)
    return jsonify(older_students)

@app.route('/young_students', methods=['GET'])
def young_students():
    young_students = []
    for s in students:
        if s['age'] <21:
            young_students.append(s)
    return jsonify(young_students)

@app.route('/advance_students', methods=['GET'])
def advance_students():
    advance_students = []
    for s in students:
        if s['age'] < 21 and s['grade'] == 'A':
            advance_students.append(s)
    return jsonify(advance_students)

@app.route('/student_names', methods=['GET'])
def student_names():
    student_names_list = []
    for s in students:
        name_entry = {
            "first_name": s["first_name"],
            "last_name": s["last_name"]
        }
        student_names_list.append(name_entry)
    return jsonify(student_names_list)

@app.route('/student_ages', methods=['GET'])
def student_ages():
    name_and_age = []
    for s in students:
        name_age = {
            "first_name": s["first_name"],
            "age": s["age"]
        }
        name_and_age.append(name_age)
    return jsonify(name_and_age)


if __name__ == '__main__':
    app.run(debug=True, port=8000)

# print(students)

