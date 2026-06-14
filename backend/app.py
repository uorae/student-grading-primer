from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    students = db.get_all_students()

    return students, 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body
    student_data = request.json

    # validating the request body
    if not student_data:
        return jsonify({"error": "Invalid request body"}), 404
    if "mark" not in student_data:
        student_data["mark"] = 0

    student = db.insert_student(student_data["name"], student_data["course"], student_data["mark"])
    
    if student:
        return jsonify(student), 200
    else:
        return jsonify({"error": "Failed to create student"}), 404


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    
    # Getting the request body
    student_data = request.json

    # validating the request body
    if not student_data:
        return jsonify({"error": "Invalid request body"}), 404
    if student_data.get("mark") is None:
        student_data["mark"] = (db.get_student_by_id(student_id) or {}).get("mark", 0)

    student = db.update_student(student_id, student_data["name"], student_data["course"], student_data["mark"])

    if student is not None:
        return jsonify(student), 200
    else:
        return jsonify({"error": "Failed to update student"}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    student = db.delete_student(student_id)
    if student is not None:
        return jsonify(student), 200
    else:
        return jsonify({"error": "Failed to delete student"}), 404


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()

    if not students:
        return jsonify({"error": "No students found"}), 404

    marks = [student["mark"] for student in students]
    stats = {
        "count": len(marks),
        "average": sum(marks) / len(marks),
        "min": min(marks),
        "max": max(marks)
    }
    return jsonify(stats), 200

@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
