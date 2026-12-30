# Mini project: cheapest road network (MST) and fastest routes
# (Dijkstra) between five cities.
from WeightedGraph import WeightedGraph, get_path

CITIES = ["A", "B", "C", "D", "E"]
ROADS = [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5),
         (1, 4, 9), (2, 3, 8), (2, 4, 10), (3, 4, 2)]

g = WeightedGraph(range(5))
for u, v, w in ROADS:
    g.add_edge(u, v, w)

total, tree = g.minimum_spanning_tree()
print("Cheapest network cost:", total)
for u, v, w in tree:
    print(CITIES[u], "-", CITIES[v], ":", w)

costs, parents = g.shortest_paths(0)
route = [CITIES[i] for i in get_path(parents, 4)]
print("Fastest A -> E:", " -> ".join(route), "cost", costs[4])
