from flask import Blueprint, render_template

bp = Blueprint("teach", __name__)


@bp.route("/teach")
def teach():
    return render_template("teach/index.html")
