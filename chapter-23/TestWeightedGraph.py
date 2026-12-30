# Test the WeightedGraph class: weights, MST, shortest paths (23.3-23.5).
from WeightedGraph import build_sample_graph, get_path

g = build_sample_graph()
print("weight 0-2:", g.get_weight(0, 2))
print("weight 0-4:", g.get_weight(0, 4))
print("neighbors of 1:", g.get_neighbors(1))

total, tree = g.minimum_spanning_tree()
print("MST total:", total)
for u, v, w in tree:
    print(u, "-", v, ":", w)

costs, parents = g.shortest_paths(0)
for v in range(5):
    print("0 ->", v, "cost", costs[v], "path", get_path(parents, v))
