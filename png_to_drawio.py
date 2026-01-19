import base64
import zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image


def deflate_and_base64(xml_text: str) -> str:
    # draw.io expects RAW deflate (no zlib header)
    compressed = zlib.compress(xml_text.encode("utf-8"))[2:-4]
    return base64.b64encode(compressed).decode("utf-8")


def png_to_drawio(png_path, drawio_path):
    png_path = Path(png_path)

    with Image.open(png_path) as img:
        width, height = img.size

    png_b64 = base64.b64encode(png_path.read_bytes()).decode("utf-8")

    # ---- Build mxGraphModel ----
    graph = ET.Element(
        "mxGraphModel",
        dx="1200",
        dy="800",
        grid="1",
        page="1",
        pageWidth=str(width + 80),
        pageHeight=str(height + 80)
    )

    root = ET.SubElement(graph, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")

    image_cell = ET.SubElement(
        root,
        "mxCell",
        id="img1",
        vertex="1",
        parent="1",
        style=(
            "shape=image;"
            "imageAspect=1;"
            f"image=data:image/png;base64,{png_b64};"
        )
    )

    ET.SubElement(
        image_cell,
        "mxGeometry",
        attrib={
            "x": "40",
            "y": "40",
            "width": str(width),
            "height": str(height),
            "as": "geometry"
        }
    )

    graph_xml = ET.tostring(graph, encoding="utf-8").decode("utf-8")
    diagram_data = deflate_and_base64(graph_xml)

    # ---- Build mxfile ----
    mxfile = ET.Element(
        "mxfile",
        host="app.diagrams.net",
        version="20.8.16",
        type="device"
    )

    diagram = ET.SubElement(mxfile, "diagram", name="Page-1")
    diagram.text = diagram_data

    ET.ElementTree(mxfile).write(
        drawio_path,
        encoding="utf-8",
        xml_declaration=True
    )
    
png_to_drawio("grouped_workers.png", "grouped_workers.drawio")
