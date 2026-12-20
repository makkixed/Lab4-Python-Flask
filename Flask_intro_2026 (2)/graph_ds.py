from collections import defaultdict, deque


class Vertex:
    def __init__(self, key):
        self.id = key
        self.connectedTo = {}

    def addNeighbor(self, nbr, weight=0):
        self.connectedTo[nbr] = weight

    def getConnections(self):
        return self.connectedTo.keys()

    def getId(self):
        return self.id

    def getWeight(self, nbr):
        return self.connectedTo[nbr]


class Graph:
    def __init__(self):
        self.vertList = {}
        self.numVertices = 0

    def addVertex(self, key):
        if key in self.vertList:
            return self.vertList[key]
        self.numVertices += 1
        new_vertex = Vertex(key)
        self.vertList[key] = new_vertex
        return new_vertex

    def getVertex(self, n):
        return self.vertList.get(n)

    def __contains__(self, n):
        return n in self.vertList

    def addEdge(self, f, t, weight=0):
        if f not in self.vertList:
            self.addVertex(f)
        if t not in self.vertList:
            self.addVertex(t)
        self.vertList[f].addNeighbor(self.vertList[t], weight)

    def getVertices(self):
        return list(self.vertList.keys())

    def __iter__(self):
        return iter(self.vertList.values())


class GraphVisualizer:
    def __init__(self, directed=False):
        self.directed = directed
        self.graph = Graph()
        self.adj_dict = defaultdict(list)

    def reset(self, directed=None):
        if directed is not None:
            self.directed = directed
        self.graph = Graph()
        self.adj_dict = defaultdict(list)

    def add_vertex(self, key):
        key = str(key).strip()
        if not key:
            return False, "Vertex ID cannot be empty."
        if key in self.graph:
            return False, f"Vertex '{key}' already exists."
        self.graph.addVertex(key)
        self.adj_dict.setdefault(key, [])
        return True, f"Added vertex '{key}'."

    def add_edge(self, src, dst, weight=1):
        src, dst = str(src).strip(), str(dst).strip()
        if not src or not dst:
            return False, "Source and destination vertices are required."
        self.graph.addEdge(src, dst, weight)
        if dst not in self.adj_dict[src]:
            self.adj_dict[src].append(dst)
        self.adj_dict.setdefault(dst, [])
        if not self.directed:
            self.graph.addEdge(dst, src, weight)
            if src not in self.adj_dict[dst]:
                self.adj_dict[dst].append(src)
        return True, f"Added edge {src} -> {dst} (weight={weight})."

    def generate_edges(self):
        edges = []
        for v in self.graph:
            for nbr in v.getConnections():
                edges.append((v.getId(), nbr.getId(), v.getWeight(nbr)))
        return edges

    def bfs(self, start):
        start = str(start).strip()
        if start not in self.graph:
            return [], f"Start vertex '{start}' not found."
        visited = {start}
        order = []
        q = deque([start])
        while q:
            curr = q.popleft()
            order.append(curr)
            for nbr in self.graph.getVertex(curr).getConnections():
                nid = nbr.getId()
                if nid not in visited:
                    visited.add(nid)
                    q.append(nid)
        return order, f"BFS order: {' -> '.join(order)}"

    def dfs(self, start):
        start = str(start).strip()
        if start not in self.graph:
            return [], f"Start vertex '{start}' not found."
        visited = set()
        order = []

        def _dfs(u):
            visited.add(u)
            order.append(u)
            for nbr in self.graph.getVertex(u).getConnections():
                nid = nbr.getId()
                if nid not in visited:
                    _dfs(nid)

        _dfs(start)
        return order, f"DFS order: {' -> '.join(order)}"

    def to_dict_view(self):
        return {k: list(v) for k, v in self.adj_dict.items()}