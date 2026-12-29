from lxml import etree

def import_products(xml: bytes) -> list[dict]:
    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    return [dict(p.attrib) for p in etree.fromstring(xml, parser).iter("product")]
