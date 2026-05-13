from collections import deque

graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")

    neighbors = input(
        f"Enter neighbors of {node} separated by space: "
    ).split()

    graph[node] = neighbors

start = input("Enter starting node: ")

visited = set()
queue = deque()

visited.add(start)
queue.append(start)

print("\nBFS Traversal:")

while queue:
    current = queue.popleft()

    print(current, end=" ")

    for neighbor in graph[current]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

"""
PSEUDOCODE - Breadth-First Search (BFS):

FUNCTION BFS(start_node):
    visited = empty set
    queue = empty queue
    
    Mark start_node as visited
    Enqueue start_node
    
    WHILE queue is not empty:
        current = Dequeue from queue
        PRINT current
        
        FOR each neighbor of current:
            IF neighbor not visited:
                Mark neighbor as visited
                Enqueue neighbor
"""