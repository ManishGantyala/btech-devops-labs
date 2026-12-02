from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "devops-lab-secret-key"

def init_db():
    connection = sqlite3.connect("registrations.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            department TEXT NOT NULL,
            year TEXT NOT NULL,
            event TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    department = request.form["department"]
    year = request.form["year"]
    event = request.form["event"]

    connection = sqlite3.connect("registrations.db")

    connection.execute(
        """
        INSERT INTO registrations
        (name, email, phone, department, year, event)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (name, email, phone, department, year, event)
    )

    connection.commit()
    connection.close()

    flash("Registration successful!")
    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", debug=False)
