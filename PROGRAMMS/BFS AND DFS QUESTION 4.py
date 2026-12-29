
from collections import deque

# Graph representation
graph = {
    '0':['1'],
    '1': ['2', '3'],
    '2': ['1','3'],
    '3': ['1','2','4'],
    '4': ['3','5','6'],
    '5': ['4','7'],
    '6':['4','7'],
    '7':['6','5'],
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

