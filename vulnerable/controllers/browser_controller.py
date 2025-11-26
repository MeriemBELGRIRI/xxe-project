from flask import Blueprint, render_template

browser_blueprint = Blueprint("browser", __name__, url_prefix="/browser")

@browser_blueprint.route("/file-browser")
def file_browser():
    return render_template("file_browser.html")
