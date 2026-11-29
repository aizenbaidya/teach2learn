import os
from flask import Flask, render_template
from dotenv import load_dotenv

from .auth import login_required


def create_app():
    """The application factory function.

    The Flask instance is created inside this function. All configuration, registration, and setup
    that the application needs will happen in here. The application is then returned.

    Returns:
        The Flask application instance.
    """
    load_dotenv()

    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    from .extensions import db

    db.init_app(app)

    @app.route("/")
    @login_required
    def homepage():
        return render_template("homepage.html")

<<<<<<< HEAD
    with app.app_context():
        db.create_all()
        db.engine.dispose()

    import app.auth as auth
    import app.teach as teach
    import app.reflect as reflect
=======
    from . import auth
    from . import teach
    from . import reflect
>>>>>>> rewrite-2

    app.register_blueprint(auth.bp)
    app.register_blueprint(teach.bp)
    app.register_blueprint(reflect.bp)
<<<<<<< HEAD

    CANONICAL_HOST = os.getenv("CANONICAL_HOST")

    @app.before_request
    def redirect_to_canonical_host():
        if CANONICAL_HOST and request.host.endswith(".up.railway.app"):
            url = request.url.replace(request.host, CANONICAL_HOST, 1).replace(
                "http://", "https://", 1
            )
            return redirect(url, code=308)
=======
>>>>>>> rewrite-2

    return app
