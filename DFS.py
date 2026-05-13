def dfs(node):
    if node not in visited:
        print(node, end=" ")

        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor)


graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")

    neighbors = input(
        f"Enter neighbors of {node} separated by space: "
    ).split()

    graph[node] = neighbors

visited = set()

start = input("Enter starting node: ")

print("\nDFS Traversal:")

dfs(start)

"""
PSEUDOCODE - Depth-First Search (DFS):

FUNCTION DFS(node):
    IF node not visited:
        PRINT node
        Mark node as visited
        
        FOR each neighbor of node:
            DFS(neighbor)

MAIN:
    Build graph from input
    Start DFS from given starting node
"""