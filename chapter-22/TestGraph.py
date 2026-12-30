# Chapter 22.4/22.7/22.9 - test the Graph class, DFS vs BFS
from Graph import Graph

vertices = ["A", "B", "C", "D", "E", "F"]
edges = [[0,1],[1,0],[0,2],[2,0],[1,3],[3,1],[2,3],[3,2],
         [2,4],[4,2],[3,5],[5,3],[4,5],[5,4]]
graph = Graph(vertices, edges)
print("size:", graph.get_size())
print("degree of C:", graph.get_degree("C"))
graph.print_edges()
dfs_tree = graph.dfs(0)
bfs_tree = graph.bfs(0)
print("DFS order:", dfs_tree.search_orders)
print("BFS order:", bfs_tree.search_orders)
print("DFS path to F:", dfs_tree.get_path(5))
print("BFS path to F:", bfs_tree.get_path(5))
