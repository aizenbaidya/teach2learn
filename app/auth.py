from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash

from .extensions import db
from .models import User

bp = Blueprint("auth", __name__)


@bp.route("/login")
def login():
    return render_template("auth/login.html")


@bp.route("/signup", methods=("GET", "POST"))
def signup():
    if request.method == "GET":
        return render_template("auth/signup.html")

    username = request.form["username"]
    password = request.form["password"]

    print(username, password)

    user = User(username, generate_password_hash(password))

    db.session.add(user)
    db.session.commit()

    return redirect(url_for("auth.login"))
