from flask import Blueprint, render_template

fix_blueprint = Blueprint("fix", __name__)

@fix_blueprint.route("/break-fix")
def break_fix():
    return render_template("break_fix.html")
