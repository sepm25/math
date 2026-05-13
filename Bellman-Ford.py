graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")

    edges = int(input(f"Enter number of neighbors for {node}: "))

    graph[node] = []

    for j in range(edges):
        neighbor = input("Enter neighbor node: ")
        weight = int(input("Enter edge weight: "))

        graph[node].append((neighbor, weight))

start = input("Enter starting node: ")

distance = {}

for node in graph:
    distance[node] = float('inf')

distance[start] = 0

for i in range(n - 1):
    for u in graph:
        for v, w in graph[u]:
            if distance[u] != float('inf') and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w

negative_cycle = False

for u in graph:
    for v, w in graph[u]:
        if distance[u] != float('inf') and distance[u] + w < distance[v]:
            negative_cycle = True
            break

if negative_cycle:
    print("\nGraph contains negative weight cycle")
else:
    print("\nShortest Distances:")

    for node in distance:
        print(start, "to", node, "=", distance[node])

"""
PSEUDOCODE - Bellman-Ford Algorithm:

FUNCTION BellmanFord(graph, start_node):
    Initialize distance[all nodes] = infinity
    distance[start_node] = 0
    
    REPEAT n-1 times:
        FOR each edge (u, v) with weight w:
            IF distance[u] != infinity AND distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
    
    Check for negative cycle:
        FOR each edge (u, v) with weight w:
            IF distance[u] + w < distance[v]:
                PRINT "Negative weight cycle detected"
                RETURN
    
    PRINT shortest distances
"""