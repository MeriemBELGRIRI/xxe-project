from flask import Blueprint, render_template
from services.logs_service import get_logs

logs_blueprint = Blueprint("logs", __name__)

@logs_blueprint.route("/logs")
def logs():
    all_logs = get_logs()
    return render_template("logs.html", logs=all_logs)
