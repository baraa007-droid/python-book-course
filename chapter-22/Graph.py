# Chapter 22.4/22.6 - Graph class with DFS/BFS returning a Tree
from collections import deque


class Tree:
    def __init__(self, root, parent, search_orders, vertices):
        self.root = root
        self.parent = parent
        self.search_orders = search_orders
        self.vertices = vertices

    def get_path(self, index):
        path = []
        while index != -1:
            path.append(index)
            index = self.parent[index]
        return path[::-1]


class Graph:
    def __init__(self, vertices, edges):
        self.vertices = list(vertices)
        self.neighbors = [[] for _ in self.vertices]
        for u, v in edges:
            self.neighbors[u].append(v)

    def get_size(self):
        return len(self.vertices)

    def get_neighbors(self, index):
        return self.neighbors[index]

    def get_degree(self, vertex):
        return len(self.neighbors[self.vertices.index(vertex)])

    def add_vertex(self, vertex):
        if vertex not in self.vertices:
            self.vertices.append(vertex)
            self.neighbors.append([])

    def add_edge(self, u, v):
        iu, iv = self.vertices.index(u), self.vertices.index(v)
        if iv not in self.neighbors[iu]:
            self.neighbors[iu].append(iv)
        if iu not in self.neighbors[iv]:
            self.neighbors[iv].append(iu)

    def print_edges(self):
        for u in range(len(self.vertices)):
            print(self.vertices[u], self.neighbors[u])

    def dfs(self, start):
        parent = [-1] * len(self.vertices)
        visited = [False] * len(self.vertices)
        order = []

        def helper(v):
            visited[v] = True
            order.append(v)
            for w in self.neighbors[v]:
                if not visited[w]:
                    parent[w] = v
                    helper(w)

        helper(start)
        return Tree(start, parent, order, self.vertices)

    def bfs(self, start):
        parent = [-1] * len(self.vertices)
        visited = [False] * len(self.vertices)
        order = []
        queue = deque([start])
        visited[start] = True
        while queue:
            v = queue.popleft()
            order.append(v)
            for w in self.neighbors[v]:
                if not visited[w]:
                    visited[w] = True
                    parent[w] = v
                    queue.append(w)
        return Tree(start, parent, order, self.vertices)
