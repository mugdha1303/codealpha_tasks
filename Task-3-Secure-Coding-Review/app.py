from flask import Flask, request

app = Flask(__name__)

# Vulnerability 1: Hardcoded credentials
USERNAME = "admin"
PASSWORD = "admin123"


@app.route("/")
def home():
    return "Welcome to Student Portal"


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        # Vulnerability 2: Improper input validation
        username = request.form.get("username")
        password = request.form.get("password")

        # Vulnerability 3: Hardcoded credentials
        if username == USERNAME and password == PASSWORD:
            return "Login Successful!"

        return "Invalid Credentials"


@app.route("/search")
def search():

    # Vulnerability 4: Unsafe SQL query construction
    student_name = request.args.get("name", "")

    query = "SELECT * FROM students WHERE name = '" + student_name + "'"

    return "Query: " + query


# Vulnerability 5: Debug mode enabled
if __name__ == "__main__":
    app.run(debug=True)