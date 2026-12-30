# Three ways to represent weighted edges (23.2): edge list,
# weighted adjacency matrix, and priority adjacency lists.
import heapq

EDGES = [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5),
         (1, 4, 9), (2, 3, 8), (2, 4, 10), (3, 4, 2)]


def edge_list():
    return list(EDGES)


def adjacency_matrix(n=5):
    matrix = [[0] * n for _ in range(n)]
    for u, v, w in EDGES:
        matrix[u][v] = w
        matrix[v][u] = w
    return matrix


def priority_adjacency_lists(n=5):
    lists = [[] for _ in range(n)]
    for u, v, w in EDGES:
        heapq.heappush(lists[u], (w, v))
        heapq.heappush(lists[v], (w, u))
    return lists


if __name__ == "__main__":
    print("Edge list:", edge_list())
    print("Adjacency matrix:")
    for row in adjacency_matrix():
        print(row)
    lists = priority_adjacency_lists()
    print("Cheapest edge from 1:", lists[1][0])
    print("Cheapest edge from 2:", lists[2][0])
