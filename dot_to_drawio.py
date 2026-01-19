import pydot
import xml.etree.ElementTree as ET


def normalize(name: str) -> str:
    return name.strip().strip('"')


def dot_to_drawio(dot_file, output_file):
    graph = pydot.graph_from_dot_file(dot_file)[0]

    mxfile = ET.Element(
        "mxfile",
        host="app.diagrams.net",
        modified="2026-01-01T00:00:00.000Z",
        agent="uv-dot-converter",
        version="20.8.16",
        type="device",
    )

    diagram = ET.SubElement(mxfile, "diagram", name="Page-1")

    model = ET.SubElement(
        diagram,
        "mxGraphModel",
        dx="1000",
        dy="1000",
        grid="1",
        gridSize="10",
        guides="1",
        tooltips="1",
        connect="1",
        arrows="1",
        fold="1",
        page="1",
        pageScale="1",
        pageWidth="850",
        pageHeight="1100",
        math="0",
        shadow="0",
    )

    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")

    node_map = {}
    x, y = 40, 40

    # ---- Nodes ----
    for node in graph.get_nodes():
        name = normalize(node.get_name())
        if name in ("node", "graph"):
            continue

        node_id = f"n_{name.replace(' ', '_')}"
        node_map[name] = node_id

        cell = ET.SubElement(
            root,
            "mxCell",
            id=node_id,
            value=name,
            vertex="1",
            parent="1",
            style="rounded=1;whiteSpace=wrap;html=1;",
        )

        ET.SubElement(
            cell,
            "mxGeometry",
            attrib={"as": "geometry"},
            x=str(x),
            y=str(y),
            width="140",
            height="60",
        )

        x += 180

    # ---- Edges ----
    for edge in graph.get_edges():
        src = normalize(edge.get_source())
        dst = normalize(edge.get_destination())

        edge_cell = ET.SubElement(
            root,
            "mxCell",
            id=f"e_{src}_{dst}".replace(" ", "_"),
            edge="1",
            source=node_map[src],
            target=node_map[dst],
            parent="1",
            style="endArrow=classic;html=1;",
        )

        ET.SubElement(
            edge_cell,
            "mxGeometry",
            attrib={"as": "geometry", "relative": "1"},
        )

    ET.ElementTree(mxfile).write(
        output_file,
        encoding="utf-8",
        xml_declaration=True,
    )


dot_to_drawio("decision_tree.dot", "decision_tree.drawio")

