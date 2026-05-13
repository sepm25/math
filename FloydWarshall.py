INF = 99999

graph = {}

n = int(input("Enter number of nodes: "))

nodes = []

for i in range(n):
    node = input("Enter node: ")
    nodes.append(node)

    edges = int(input(f"Enter number of neighbors for {node}: "))

    graph[node] = []

    for j in range(edges):
        neighbor = input("Enter neighbor node: ")
        weight = int(input("Enter edge weight: "))

        graph[node].append((neighbor, weight))

distance = {}

for i in nodes:
    distance[i] = {}

    for j in nodes:
        if i == j:
            distance[i][j] = 0
        else:
            distance[i][j] = INF

for u in graph:
    for v, w in graph[u]:
        distance[u][v] = w

for k in nodes:
    for i in nodes:
        for j in nodes:
            if distance[i][k] + distance[k][j] < distance[i][j]:
                distance[i][j] = distance[i][k] + distance[k][j]

print("\nShortest Distance Matrix:\n")

for i in nodes:
    for j in nodes:
        if distance[i][j] == INF:
            print("INF", end=" ")
        else:
            print(distance[i][j], end=" ")

    print()

"""
PSEUDOCODE - Floyd-Warshall Algorithm (All-Pairs Shortest Path):

FUNCTION FloydWarshall(graph, nodes):
    Initialize distance[i][j]:
        IF i == j: distance = 0
        ELSE: distance = infinity
    
    FOR each edge (u, v) with weight w:
        distance[u][v] = w
    
    FOR each intermediate node k:
        FOR each source node i:
            FOR each destination node j:
                IF distance[i][k] + distance[k][j] < distance[i][j]:
                    distance[i][j] = distance[i][k] + distance[k][j]
    
    PRINT distance matrix (all-pairs shortest paths)
"""