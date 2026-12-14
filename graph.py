from collections import deque

class Vertex:
    def __init__(self, element):
        self.element = element

    def __repr__(self):
        return f"Vertex({self.element})"


class Edge:
    def __init__(self, u, v, element):
        self.u = u
        self.v = v
        self.element = element

    def __repr__(self):
        return f"Edge({self.u}, {self.v}, {self.element})"


class Graph:
    def __init__(self):
        self.vertices = {}  # Use a dictionary for faster lookups
        self.edges = []
        self.adj_list = {}

    def numVertices(self):
        return len(self.vertices)

    def vertices(self):
        return self.vertices.values()

    def numEdges(self):
        return len(self.edges)

    def edges(self):
        return self.edges

    def getEdge(self, u, v):
        for edge in self.edges:
            if (edge.u == u and edge.v == v) or (edge.u == v and edge.v == u):
                return edge
        return None

    def endVertices(self, e):
        return (e.u, e.v)

    def opposite(self, v, e):
        if v == e.u:
            return e.v
        elif v == e.v:
            return e.u
        return None

    # Since the graph is undirected, the degree is the number of connections
    def degree(self, v):
        return len(self.adj_list.get(v, []))

    def top_vertices_by_degree(self, top_n=10):
        degree_count = [(vertex, self.degree(vertex)) for vertex in self.adj_list]
        degree_count.sort(key=lambda x: x[1], reverse=True)
        return degree_count[:top_n]

    def bottom_vertices_by_degree(self, bottom_n=10):
        degree_count = [(vertex, self.degree(vertex)) for vertex in self.adj_list]
        degree_count.sort(key=lambda x: x[1])
        return degree_count[:bottom_n]

    def insertVertex(self, x):
        if x not in self.vertices:
            new_vertex = Vertex(x)
            self.vertices[x] = new_vertex
            self.adj_list[x] = []
            return new_vertex
        else:
            return self.vertices[x]

    def insertEdge(self, u, v, x):
        if not self.getEdge(u, v):
            new_edge = Edge(u, v, x)
            self.edges.append(new_edge)
            # Add to adjacency list for both vertices (undirected graph)
            if u not in self.adj_list:
                self.adj_list[u] = []
            if v not in self.adj_list:
                self.adj_list[v] = []
            if v not in self.adj_list[u]:
                self.adj_list[u].append(v)
            if u not in self.adj_list[v]:
                self.adj_list[v].append(u)
            return new_edge
        else:
            return None  # Edge already exists

    def removeVertex(self, v):
        if v in self.vertices:
            # Remove all edges connected to this vertex
            connected_vertices = self.adj_list[v]
            for neighbor in connected_vertices:
                self.adj_list[neighbor].remove(v)
                # Remove edge from edges list
                edge = self.getEdge(v, neighbor)
                if edge:
                    self.edges.remove(edge)
            # Remove the vertex
            del self.vertices[v]
            del self.adj_list[v]
        else:
            print(f"Vertex {v} does not exist.")

    def removeEdge(self, e):
        if e in self.edges:
            self.edges.remove(e)
            self.adj_list[e.u].remove(e.v)
            self.adj_list[e.v].remove(e.u)
        else:
            print("Edge does not exist.")

    def bfs(self, start):
        distances = {vertex: float('inf') for vertex in self.adj_list}
        distances[start] = 0
        queue = deque([start])

        while queue:
            current = queue.popleft()
            for neighbor in self.adj_list[current]:
                if distances[neighbor] == float('inf'):
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances
