from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    # -----------------------------
    # INTENTIONALLY VULNERABLE CODE
    # -----------------------------
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

    print("\n==============================")
    print("SQL Query Executed:")
    print(query)
    print("==============================\n")

    cursor.execute(query)

    user = cursor.fetchone()

    conn.close()

    if user:
        return render_template("dashboard.html", username=user[1])
    else:
        return "<h2>Invalid Username or Password</h2>"


if __name__ == "__main__":
    app.run(debug=True)