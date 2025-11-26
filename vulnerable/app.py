from flask import Flask, render_template
from controllers.upload_controller import upload_blueprint
from controllers.logs_controller import logs_blueprint
from controllers.exploit_controller import exploit_blueprint
from controllers.fix_controller import fix_blueprint
from controllers.browser_controller import browser_blueprint

app = Flask(__name__)

# Register Blueprints with URL prefixes
app.register_blueprint(upload_blueprint, url_prefix="/upload")
app.register_blueprint(logs_blueprint, url_prefix="/logs")
app.register_blueprint(exploit_blueprint, url_prefix="/exploit")
app.register_blueprint(fix_blueprint, url_prefix="/fix")
app.register_blueprint(browser_blueprint, url_prefix="/browser")


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
