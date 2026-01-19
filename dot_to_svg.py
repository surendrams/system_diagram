from graphviz import Source

def dot_to_svg(dot_file, svg_file):
    with open(dot_file, "r") as f:
        dot_data = f.read()

    src = Source(dot_data, format="svg")
    src.render(svg_file, cleanup=True)

# Usage
dot_to_svg("decision_tree.dot", "diagram")
