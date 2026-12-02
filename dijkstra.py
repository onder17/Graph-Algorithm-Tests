import heapq

#Weighted Graph
graph = {
    'A': {'B': 2, 'C': 5},
    'B': {'A': 2, 'D': 2},
    'C': {'A': 5, 'D': 1},
    'D': {'B': 2, 'C': 1}
}


#Dijkstra Algorithm
def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances, previous


#Reconstruct Shortest Path
def get_path(previous, start, target):
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] != start:
        return []

    return path


#Run Dijkstra from A
distances, previous = dijkstra(graph, 'A')

print("Shortest distances from A:")

for node, distance in distances.items():
    print(f"A -> {node}: {distance}")


#Display shortest path from A to D
path = get_path(previous, 'A', 'D')

print("\nShortest path from A to D:")
print(" -> ".join(path))
print("Total cost:", distances['D'])
