
from collections import deque

# Graph representation
graph = {
    '1': ['2', '3'],
    '2': ['1','5', '6'],
    '3': ['1','4','5','7'],
    '4': ['3','8'],
    '5': ['2'],
    '6':['2'],
    '7':['3','8'],
    '8':['4'],
}

# BFS
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
print("BFS Traversal:")
bfs(graph, '1')


# DFS
def dfs(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)

print("\nDFS Traversal:")
visited = set()
dfs(graph, '1', visited)

