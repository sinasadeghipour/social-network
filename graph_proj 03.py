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
        self.vertices = []
        self.edges = []
        self.adj_list = {}

    def numVertices(self):
        return len(self.vertices)

    def vertices(self):
        return self.vertices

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

    def outDegree(self, v):
        count = 0
        for edge in self.edges:
            if edge.u == v:
                count += 1
        return count

    def inDegree(self, v):
        count = 0
        for edge in self.edges:
            if edge.v == v:
                count += 1
        return count

    def outgoingEdges(self, v):
        return [edge for edge in self.edges if edge.u == v]

    def incomingEdges(self, v):
        return [edge for edge in self.edges if edge.v == v]

    def insertVertex(self, x):
        new_vertex = Vertex(x)
        self.vertices.append(new_vertex)
        self.adj_list[x] = []
        return new_vertex

    def insertEdge(self, u, v, x):
        new_edge = Edge(u, v, x)
        self.edges.append(new_edge)
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)
        return new_edge

    def removeVertex(self, v):
        self.vertices.remove(v)
        self.adj_list.pop(v)
        self.edges = [edge for edge in self.edges if edge.u != v and edge.v != v]

    def removeEdge(self, e):
        self.edges.remove(e)
        self.adj_list[e.u].remove(e.v)
        self.adj_list[e.v].remove(e.u)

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

