# Chapter 22.3 - edge list, adjacency matrix, adjacency lists
edges = [[0,1],[1,0],[0,2],[2,0],[1,3],[3,1],[2,3],[3,2]]
n = 4
neighbors = [[] for _ in range(n)]
matrix = [[0] * n for _ in range(n)]
for u, v in edges:
    neighbors[u].append(v)
    matrix[u][v] = 1
print("adjacency lists:", neighbors)
print("adjacency matrix:")
for row in matrix:
    print(row)
print("complete graph K5 edges:", 5 * 4 // 2)
