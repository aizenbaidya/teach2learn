import os

from flask import Flask, render_template
from dotenv import load_dotenv
from datetime import timedelta

from .auth import login_required


def create_app():
    """The application factory function.

    The Flask instance is created inside of this function. All configuration, registration, and
    setup that the application needs will happen in here. The application is then returned.

    Returns:
        The Flask application.
    """
    load_dotenv()

    app = Flask(__name__, template_folder="../templates/", static_folder="../static/")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=7)

    from .extensions import db

    db.init_app(app)

    @app.route("/")
    @login_required
    def home():
        return render_template("home.html")

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("404.html", error=e), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return render_template("405.html", error=e), 405

    from . import auth
    from . import teach

    app.register_blueprint(auth.bp)
    app.register_blueprint(teach.bp)

    with app.app_context():
        db.create_all()

    return app
