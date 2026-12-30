# Chapter 22.8 - connected circles via DFS
import math


def circles_connected(circles):
    n = len(circles)
    neighbors = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and math.dist(circles[i][:2], circles[j][:2]) \
                    <= circles[i][2] + circles[j][2]:
                neighbors[i].append(j)
    visited = [False] * n

    def dfs(v):
        visited[v] = True
        for w in neighbors[v]:
            if not visited[w]:
                dfs(w)

    if n:
        dfs(0)
    return all(visited)


print(circles_connected([(0,0,2),(3,0,2),(6,0,1)]))
print(circles_connected([(0,0,2),(3,0,2),(20,0,1)]))
