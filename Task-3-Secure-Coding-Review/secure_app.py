from flask import Flask, request
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Store the database locally
DATABASE = "students.db"


# Connect to the SQLite database
def get_db():
    return sqlite3.connect(DATABASE)


# Create the students table
def initialize_database():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)


# Home page
@app.route("/")
def home():
    return "Welcome to Secure Student Portal"


# Register a student
@app.route("/register", methods=["POST"])
def register():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    # Validate user input
    if not username or len(password) < 8:
        return "Invalid input. Password must contain at least 8 characters."

    # Hash the password before storing it
    hashed_password = generate_password_hash(password)

    with get_db() as db:

        # Parameterized SQL query
        db.execute(
            "INSERT INTO students (name, password) VALUES (?, ?)",
            (username, hashed_password)
        )

    return "Registration successful!"


# Login
@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        return "Please enter username and password."

    with get_db() as db:

        # Parameterized SQL query
        user = db.execute(
            "SELECT password FROM students WHERE name = ?",
            (username,)
        ).fetchone()

    if user and check_password_hash(user[0], password):
        return "Login successful!"

    return "Invalid credentials."


if __name__ == "__main__":

    initialize_database()

    # Debug mode is disabled
    app.run(debug=False)