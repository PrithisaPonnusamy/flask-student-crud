from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Prithisri1522",
    database="students_db"
)
cursor = db.cursor()

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/students_page')
def students_page():
    return render_template("student.html")

@app.route('/add', methods=['POST'])
def add_student():
    data = request.json
    name = data.get('name', '').strip()
    age = data.get('age', '').strip()
    dept = data.get('dept', '').strip()

    if not name or not age or not dept:
        return jsonify({"message": "All fields are required"}), 400

    cursor.execute("SELECT * FROM student WHERE name=%s", (name,))
    if cursor.fetchone():
        return jsonify({"message": "Name already exists"}), 400

    try:
        cursor.execute("INSERT INTO student (name, age, dept) VALUES (%s, %s, %s)", (name, age, dept))
        db.commit()
        return jsonify({"message": "Student added successfully"})
    except Exception as e:
        print("Database error:", e)
        return jsonify({"message": "Database error"}), 500

@app.route('/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM student")
    return jsonify(cursor.fetchall())

if __name__ == "__main__":
    app.run(debug=True)