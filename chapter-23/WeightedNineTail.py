# Weighted nine tail idea (23.6), simplified: states are nodes,
# a move is an edge whose weight is how many coins flip.
# Dijkstra then finds the cheapest sequence of moves.
import heapq


def cheapest_moves(graph, start, goal):
    costs = {start: 0}
    parents = {start: None}
    heap = [(0, start)]
    done = set()
    while heap:
        cost, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        if u == goal:
            break
        for v, w in graph.get(u, []):
            new_cost = cost + w
            if new_cost < costs.get(v, float("inf")):
                costs[v] = new_cost
                parents[v] = u
                heapq.heappush(heap, (new_cost, v))
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parents.get(node)
    return costs.get(goal), list(reversed(path))


if __name__ == "__main__":
    # Tiny state graph: each weight = number of flipped coins.
    states = {
        "HHH": [("THH", 1), ("HTH", 2)],
        "THH": [("HHH", 1), ("TTT", 3)],
        "HTH": [("HHH", 2), ("TTT", 2)],
        "TTT": [("THH", 3), ("HTH", 2)],
    }
    cost, path = cheapest_moves(states, "HHH", "TTT")
    print("cheapest cost:", cost)
    print("path:", " -> ".join(path))
