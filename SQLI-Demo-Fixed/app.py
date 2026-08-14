from flask import Flask, render_template, request
from models import db, User
import os
app = Flask(__name__)

# Database Configuration


BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config["SQLALCHEMY_DATABASE_URI"] = \
    "sqlite:///" + os.path.join(BASE_DIR, "database", "users.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize SQLAlchemy
db.init_app(app)


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    # Get user input
    username = request.form["username"]
    password = request.form["password"]

    # Secure ORM Query (Prevents SQL Injection)
    user = User.query.filter_by(
        username=username,
        password=password
    ).first()

    if user:
        return render_template(
            "dashboard.html",
            username=user.username
        )
    else:
        return "<h2>Invalid Username or Password</h2>"


if __name__ == "__main__":
    app.run(debug=True)