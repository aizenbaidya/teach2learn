import functools

from flask import Blueprint, render_template, request, redirect, url_for, session, g
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError

from .extensions import db
from .models import User

bp = Blueprint("auth", __name__)


@bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")

    if user_id is None:
        g.user = None
    else:
        g.user = db.session.execute(db.select(User).filter_by(id=user_id)).scalar_one()


@bp.route("/login", methods=("GET", "POST"))
def login():
    if g.user:
        return redirect(url_for("home"))

    if request.method == "GET":
        return render_template("auth/login.html", errors={})

    username = request.form["username"]
    password = request.form["password"]
    errors = {}

    if not username:
        errors["username"] = "Required!"
    if not password:
        errors["password"] = "Required!"
    if errors:
        return render_template("auth/login.html", errors=errors)

    user = db.session.execute(
        db.select(User).filter_by(username=username)
    ).scalar_one_or_none()

    if user is None:
        errors["username"] = "Invalid!"
        return render_template("auth/login.html", errors=errors)

    if not check_password_hash(user.password, password):
        errors["password"] = "Invalid!"
        return render_template("auth/login.html", errors=errors)

    print(username, password)

    session.clear()
    session["user_id"] = user.id
    return redirect(url_for("home"))


@bp.route("/signup", methods=("GET", "POST"))
def signup():
    if g.user:
        return redirect(url_for("home"))

    if request.method == "GET":
        return render_template("auth/signup.html", errors={})

    username = request.form["username"]
    password = request.form["password"]
    errors = {}

    if not username:
        errors["username"] = "Required!"
    if not password:
        errors["password"] = "Required!"

    if username and len(username) < 5:
        errors["username"] = "Too short!"
    if password and len(password) < 10:
        errors["password"] = "Too short!"
    if errors:
        return render_template("auth/signup.html", errors=errors)

    user = User(username, generate_password_hash(password))

    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        errors["username"] = "Invalid!"
        return render_template("auth/signup.html", errors=errors)

    return redirect(url_for("auth.login"))


@bp.route("/logout", methods=("POST",))
def logout():
    if request.method == "POST":
        session.clear()

    return redirect(url_for("auth.login"))


def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for("auth.login"))

        return view(**kwargs)

    return wrapped_view
