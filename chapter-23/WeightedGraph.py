# Weighted graph with Prim's MST and Dijkstra's shortest paths (Chapter 23).
import heapq


class WeightedEdge:
    """An edge (u, v) with a weight; compared by weight."""

    def __init__(self, u, v, weight):
        self.u = u
        self.v = v
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight

    def __eq__(self, other):
        return self.weight == other.weight

    def __repr__(self):
        return f"({self.u}, {self.v}, {self.weight})"


class WeightedGraph:
    """Undirected weighted graph stored as priority adjacency lists."""

    def __init__(self, vertices):
        self.vertices = list(vertices)
        self.neighbors = {v: [] for v in self.vertices}  # v -> [WeightedEdge]

    def add_edge(self, u, v, weight):
        if weight < 0:
            raise ValueError("negative weight")
        self.neighbors[u].append(WeightedEdge(u, v, weight))
        self.neighbors[v].append(WeightedEdge(v, u, weight))

    def get_weight(self, u, v):
        for edge in self.neighbors[u]:
            if edge.v == v:
                return edge.weight
        return None

    def get_neighbors(self, u):
        return [edge.v for edge in self.neighbors[u]]

    def print_edges(self):
        for u in self.vertices:
            for edge in self.neighbors[u]:
                print(f"({u}, {edge.v}, {edge.weight})", end=" ")
            print()

    def minimum_spanning_tree(self, start=0):
        """Prim's algorithm. Returns (total_weight, [(u, v, w), ...])."""
        visited = {start}
        heap = list(self.neighbors[start])
        heapq.heapify(heap)
        tree, total = [], 0
        while heap and len(visited) < len(self.vertices):
            edge = heapq.heappop(heap)          # cheapest crossing edge
            if edge.v in visited:
                continue                        # would form a cycle
            visited.add(edge.v)
            tree.append((edge.u, edge.v, edge.weight))
            total += edge.weight
            for nxt in self.neighbors[edge.v]:
                if nxt.v not in visited:
                    heapq.heappush(heap, nxt)
        return total, tree

    def shortest_paths(self, source=0):
        """Dijkstra's algorithm. Returns (costs dict, parents dict)."""
        costs = {v: float("inf") for v in self.vertices}
        parents = {v: None for v in self.vertices}
        costs[source] = 0
        heap = [(0, source)]
        done = set()
        while heap:
            cost, u = heapq.heappop(heap)
            if u in done:
                continue
            done.add(u)
            for edge in self.neighbors[u]:
                new_cost = cost + edge.weight
                if new_cost < costs[edge.v]:
                    costs[edge.v] = new_cost
                    parents[edge.v] = u
                    heapq.heappush(heap, (new_cost, edge.v))
        return costs, parents


def get_path(parents, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = parents[node]
    return list(reversed(path))


def build_sample_graph():
    graph = WeightedGraph(range(5))
    for u, v, w in [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5),
                    (1, 4, 9), (2, 3, 8), (2, 4, 10), (3, 4, 2)]:
        graph.add_edge(u, v, w)
    return graph


if __name__ == "__main__":
    g = build_sample_graph()
    print("Edges:")
    g.print_edges()
    total, tree = g.minimum_spanning_tree()
    print("MST total:", total)
    print("MST edges:", tree)
    costs, parents = g.shortest_paths(0)
    print("Costs from 0:", costs)
    print("Path 0 -> 4:", get_path(parents, 4))
