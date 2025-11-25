from flask import Blueprint, render_template, request
from services.vulnerable_parser import parse_xml_vulnerable
from services.secure_parser import parse_xml_secure
from services.logs_service import save_log

upload_blueprint = Blueprint("upload", __name__)

@upload_blueprint.route("/vulnerable", methods=["GET", "POST"])
def upload_vulnerable():
    result = None
    if request.method == "POST":
        xml_data = request.form.get("xml_data")
        result = parse_xml_vulnerable(xml_data)
        save_log("VULNERABLE_PARSE", xml_data, result)
    return render_template("upload_vulnerable.html", result=result)

@upload_blueprint.route("/secure", methods=["GET", "POST"])
def upload_secure():
    result = None
    if request.method == "POST":
        xml_data = request.form.get("xml_data")
        result = parse_xml_secure(xml_data)
        save_log("SECURE_PARSE", xml_data, result)
    return render_template("upload_secure.html", result=result)
