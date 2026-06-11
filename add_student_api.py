from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample student list
students = []

# Route: /add-student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()

    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "age": data["age"],
        "college": data["college"],
        "branch": data["branch"]
    }

    students.append(new_student)

    return jsonify({
        "message": "Student Added Successfully"
    })

if __name__ == '__main__':
    app.run(debug=True)
    