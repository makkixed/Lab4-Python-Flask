from flask import Blueprint, render_template, request
from graph_ds import GraphVisualizer

graph_bp = Blueprint("graph", __name__, url_prefix="/works")
g_vis = GraphVisualizer(directed=False)


@graph_bp.route("/graph", methods=["GET", "POST"])
def graph_view():
    message = None
    message_type = "info"
    traversal_order = []

    if request.method == "POST":
        action = request.form.get("action")
        vertex = request.form.get("vertex", "").strip()
        src = request.form.get("src", "").strip()
        dst = request.form.get("dst", "").strip()
        start = request.form.get("start", "").strip()
        weight_raw = request.form.get("weight", "1").strip()

        try:
            weight = int(weight_raw) if weight_raw else 1
        except ValueError:
            weight = 1

        if action == "add_vertex":
            ok, message = g_vis.add_vertex(vertex)
            message_type = "info" if ok else "danger"
        elif action == "add_edge":
            ok, message = g_vis.add_edge(src, dst, weight)
            message_type = "info" if ok else "danger"
        elif action == "bfs":
            traversal_order, message = g_vis.bfs(start)
            message_type = "info" if traversal_order else "danger"
        elif action == "dfs":
            traversal_order, message = g_vis.dfs(start)
            message_type = "info" if traversal_order else "danger"
        elif action == "toggle_directed":
            directed = request.form.get("directed") == "on"
            g_vis.reset(directed=directed)
            message = f"Graph reset in {'Directed' if directed else 'Undirected'} mode."
        elif action == "reset":
            g_vis.reset(directed=g_vis.directed)
            message = "Graph cleared."

    return render_template(
        "graph.html",
        vertices=g_vis.graph.getVertices(),
        edges=g_vis.generate_edges(),
        adj_dict=g_vis.to_dict_view(),
        directed=g_vis.directed,
        traversal_order=traversal_order,
        message=message,
        message_type=message_type,
    )