import xml.etree.ElementTree as ET


def analyze_gpx(gpx_file):
    tree = ET.parse(gpx_file)
    root = tree.getroot()
    
    return {"tag": root.tag}