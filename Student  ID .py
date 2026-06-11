from flask import Flask, jsonify

app = Flask(__name__)

# Sample student data
students = [
    {
        "id": 1,
        "name": "James",
        "age": 20,
        "college": "ABC College",
        "branch": "Computer Science"
    },
    {
        "id": 2,
        "name": "Emma",
        "age": 21,
        "college": "XYZ College",
        "branch": "Electronics"
    },
    {
        "id": 3,
        "name": "Michael",
        "age": 19,
        "college": "PQR College",
        "branch": "Mechanical"
    },
    {
        "id": 4,
        "name": "Sophia",
        "age": 22,
        "college": "LMN College",
        "branch": "Civil"
    },
    {
        "id": 5,
        "name": "Daniel",
        "age": 20,
        "college": "DEF College",
        "branch": "Information Technology"
    }
]

# Route: /students/<id>
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)

    return jsonify({
        "message": "Student not found"
    }), 404

if __name__ == '__main__':
    app.run(debug=True)
    