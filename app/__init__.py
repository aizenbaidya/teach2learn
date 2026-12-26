from flask import Flask


def create_app():
    """The application factory function.

    The Flask instance is created inside of this function. All configuration, registration, and
    setup that the application needs will happen in here. The application is then returned.

    Returns:
        The Flask application.
    """
    app = Flask(__name__)

    @app.route("/")
    def hello():
        return "Hello!!"

    return app
