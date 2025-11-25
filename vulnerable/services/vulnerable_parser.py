from lxml import etree

def parse_xml_vulnerable(xml_data):
    try:
        parser = etree.XMLParser(resolve_entities=True, load_dtd=True, no_network=False)
        xml_tree = etree.fromstring(xml_data.encode(), parser)
        result = etree.tostring(xml_tree, pretty_print=True).decode()
        return result
    except Exception as e:
        return f"Error: {e}"
