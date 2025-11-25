from lxml import etree

def parse_xml_secure(xml_data):
    try:
        parser = etree.XMLParser(resolve_entities=False, no_network=True)
        xml_tree = etree.fromstring(xml_data.encode(), parser)
        return etree.tostring(xml_tree, pretty_print=True).decode()
    except Exception as e:
        return f"Error: {e}"
