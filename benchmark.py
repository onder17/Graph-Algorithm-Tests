import heapq
import time
import csv
from collections import deque
import networkx as nx

#Generate graphs for benchmarking
from graph_generator import (
    generate_random_graph,
    generate_fixed_edge_graph
)


#BFS Algorithm
def bfs(graph, start):

    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        current_node = queue.popleft()

        for neighbor in graph.neighbors(current_node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


#Dijkstra Algorithm
def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor in graph.neighbors(current_node):

            weight = graph[current_node][neighbor]['weight']
            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances


#Measure algorithm execution times
def measure_algorithms(graph, repetitions=5):

    bfs_times = []
    dijkstra_times = []

    start_node = 0

    for _ in range(repetitions):

        start_time = time.perf_counter()
        bfs(graph, start_node)
        bfs_times.append(time.perf_counter() - start_time)

        start_time = time.perf_counter()
        dijkstra(graph, start_node)
        dijkstra_times.append(time.perf_counter() - start_time)

    return (
        sum(bfs_times) / repetitions,
        sum(dijkstra_times) / repetitions
    )


#Measure algorithms on multiple graph instances
def measure_multiple_graphs(graphs, scenario, num_nodes, repetitions=5):

    bfs_times = []
    dijkstra_times = []
    records = []

    for i, graph in enumerate(graphs):

        bfs_time, dijkstra_time = measure_algorithms(
            graph,
            repetitions
        )

        edges = graph.number_of_edges()
        density = nx.density(graph)

        bfs_times.append(bfs_time)
        dijkstra_times.append(dijkstra_time)

        # Store individual graph results
        records.append({
            "Scenario": scenario,
            "Nodes": num_nodes,
            "Graph_ID": i + 1,
            "Edges": edges,
            "Density": density,
            "BFS_Time": bfs_time,
            "Dijkstra_Time": dijkstra_time
        })

    average_bfs = sum(bfs_times) / len(bfs_times)
    average_dijkstra = sum(dijkstra_times) / len(dijkstra_times)

    average_edges = sum(
        record["Edges"] for record in records
    ) / len(records)

    average_density = sum(
        record["Density"] for record in records
    ) / len(records)

    return (
        average_bfs,
        average_dijkstra,
        average_edges,
        average_density,
        records
    )


#Display benchmark results
def display_result(num_nodes, avg_edges, avg_density,
                   bfs_time, dijkstra_time):

    print(
        f"{num_nodes:<12}"
        f"{avg_edges:<12.1f}"
        f"{avg_density:<15.4f}"
        f"{bfs_time:<18.8f}"
        f"{dijkstra_time:<18.8f}"
    )


#Experiment Scenario 1:
#Increasing nodes, fixed edge probability
def scenario_1(all_results):

    print("\nSCENARIO 1: FIXED EDGE PROBABILITY")
    print("Edge probability: 0.10")
    print("Graph instances: 5 | Repetitions per graph: 5\n")

    print(
        f"{'Nodes':<12}"
        f"{'Avg Edges':<12}"
        f"{'Avg Density':<15}"
        f"{'BFS (sec)':<18}"
        f"{'Dijkstra (sec)':<18}"
    )

    print("-" * 75)

    node_sizes = [100, 500, 1000, 2000]

    for num_nodes in node_sizes:

        graphs = []

        for i in range(5):

            graph = generate_random_graph(
                num_nodes,
                0.10,
                seed=100 + i
            )

            graphs.append(graph)

        bfs_time, dijkstra_time, avg_edges, avg_density, records = (
            measure_multiple_graphs(
                graphs,
                scenario=1,
                num_nodes=num_nodes
            )
        )

        all_results.extend(records)

        display_result(
            num_nodes,
            avg_edges,
            avg_density,
            bfs_time,
            dijkstra_time
        )


#Experiment Scenario 2:
#Increasing nodes, fixed edge count
def scenario_2(all_results):

    print("\nSCENARIO 2: FIXED EDGE COUNT")
    print("Number of edges: 2000")
    print("Graph instances: 5 | Repetitions per graph: 5\n")

    print(
        f"{'Nodes':<12}"
        f"{'Avg Edges':<12}"
        f"{'Avg Density':<15}"
        f"{'BFS (sec)':<18}"
        f"{'Dijkstra (sec)':<18}"
    )

    print("-" * 75)

    node_sizes = [100, 500, 1000, 2000]

    for num_nodes in node_sizes:

        graphs = []

        for i in range(5):

            graph = generate_fixed_edge_graph(
                num_nodes,
                2000,
                seed=100 + i
            )

            graphs.append(graph)

        bfs_time, dijkstra_time, avg_edges, avg_density, records = (
            measure_multiple_graphs(
                graphs,
                scenario=2,
                num_nodes=num_nodes
            )
        )

        all_results.extend(records)

        display_result(
            num_nodes,
            avg_edges,
            avg_density,
            bfs_time,
            dijkstra_time
        )


#Save experiment results to CSV
def save_results_to_csv(results):

    filename = "results.csv"

    fieldnames = [
        "Scenario",
        "Nodes",
        "Graph_ID",
        "Edges",
        "Density",
        "BFS_Time",
        "Dijkstra_Time"
    ]

    with open(
        filename,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults successfully saved to {filename}")


#Main execution
if __name__ == "__main__":

    all_results = []

    scenario_1(all_results)
    scenario_2(all_results)

    save_results_to_csv(all_results)
