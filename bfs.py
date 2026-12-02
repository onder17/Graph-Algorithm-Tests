from collections import deque

#Sample graph represented as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E', 'C'],
    'C': ['A', 'B', 'F', 'G'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}


#Breadth-First Search (BFS)
def bfs(graph, start):

    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        node = queue.popleft()

        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


#Execution BFS Algorithm
print("BFS Traversal:")
bfs(graph, 'A')
