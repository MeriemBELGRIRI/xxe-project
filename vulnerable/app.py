from flask import Flask, request
from lxml import etree

app = Flask(__name__)

@app.route("/")
def home():
    return "XXE Vulnerable App Running"

@app.route("/upload-xml", methods=["POST"])
def upload_xml():
    xml_data = request.data

    try:
        # VULNÉRABILITÉ XXE : parser XML sans désactiver les entités externes
        parser = etree.XMLParser(resolve_entities=True)  # <- vulnérable !
        tree = etree.fromstring(xml_data, parser=parser)

        result = etree.tostring(tree, pretty_print=True).decode()
        print("\n--- Parsed XML ---")
        print(result)

        return f"XML reçu et parsé :\n{result}"

    except Exception as e:
        return f"Erreur de parsing : {str(e)}", 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
