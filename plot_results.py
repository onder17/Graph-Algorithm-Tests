import statistics
import matplotlib.pyplot as plt
import csv


# Read benchmark results from CSV
def read_results(filename):

    results = []

    with open(filename, mode="r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            results.append({
                "Scenario": int(row["Scenario"]),
                "Nodes": int(row["Nodes"]),
                "Graph_ID": int(row["Graph_ID"]),
                "Edges": int(row["Edges"]),
                "Density": float(row["Density"]),
                "BFS_Time": float(row["BFS_Time"]),
                "Dijkstra_Time": float(row["Dijkstra_Time"])
            })

    return results


# Group results by scenario and node count
def calculate_averages(results):

    grouped_results = {}
    averages = {}

    for row in results:

        key = (row["Scenario"], row["Nodes"])

        if key not in grouped_results:

            grouped_results[key] = {
                "BFS_Times": [],
                "Dijkstra_Times": [],
                "Edges": [],
                "Densities": []
            }

        grouped_results[key]["BFS_Times"].append(row["BFS_Time"])
        grouped_results[key]["Dijkstra_Times"].append(row["Dijkstra_Time"])
        grouped_results[key]["Edges"].append(row["Edges"])
        grouped_results[key]["Densities"].append(row["Density"])

    for key, values in grouped_results.items():

        averages[key] = {
            "BFS_Time": sum(values["BFS_Times"]) / len(values["BFS_Times"]),
            "Dijkstra_Time": sum(values["Dijkstra_Times"]) / len(values["Dijkstra_Times"]),
            "BFS_Std": statistics.stdev(values["BFS_Times"]),
            "Dijkstra_Std": statistics.stdev(values["Dijkstra_Times"]),
            "Edges": sum(values["Edges"]) / len(values["Edges"]),
            "Density": sum(values["Densities"]) / len(values["Densities"])
        }

    return averages


# Plot algorithm execution times with error bars
def plot_execution_times(averages):

    scenarios = [1, 2]

    for scenario in scenarios:

        nodes = []
        bfs_times = []
        dijkstra_times = []
        bfs_std = []
        dijkstra_std = []

        for key, values in sorted(averages.items()):

            if key[0] == scenario:

                nodes.append(key[1])
                bfs_times.append(values["BFS_Time"])
                dijkstra_times.append(values["Dijkstra_Time"])

                bfs_std.append(values["BFS_Std"])
                dijkstra_std.append(values["Dijkstra_Std"])

        plt.figure(figsize=(9, 5))

        plt.errorbar(
            nodes,
            bfs_times,
            yerr=bfs_std,
            marker="o",
            capsize=5,
            label="BFS"
        )

        plt.errorbar(
            nodes,
            dijkstra_times,
            yerr=dijkstra_std,
            marker="s",
            capsize=5,
            label="Dijkstra"
        )

        plt.xlabel("Number of Nodes")
        plt.ylabel("Execution Time (seconds)")
        plt.title(f"Scenario {scenario}: Algorithm Performance")

        plt.legend()
        plt.grid(True)

        plt.savefig(
            f"scenario_{scenario}_performance.png",
            dpi=300
        )

        plt.show()
        plt.close()


# Plot edge count versus number of nodes
def plot_edge_counts(averages):

    plt.figure(figsize=(9, 5))

    for scenario in [1, 2]:

        nodes = []
        edges = []

        for key, values in sorted(averages.items()):

            if key[0] == scenario:

                nodes.append(key[1])
                edges.append(values["Edges"])

        plt.plot(
            nodes,
            edges,
            marker="o",
            label=f"Scenario {scenario}"
        )

    plt.xlabel("Number of Nodes")
    plt.ylabel("Average Number of Edges")
    plt.title("Graph Structure: Edge Count vs Number of Nodes")

    plt.legend()
    plt.grid(True)

    plt.savefig("edge_count_comparison.png", dpi=300)

    plt.show()
    plt.close()


# Plot graph density versus number of nodes
def plot_graph_density(averages):

    plt.figure(figsize=(9, 5))

    for scenario in [1, 2]:

        nodes = []
        densities = []

        for key, values in sorted(averages.items()):

            if key[0] == scenario:

                nodes.append(key[1])
                densities.append(values["Density"])

        plt.plot(
            nodes,
            densities,
            marker="s",
            label=f"Scenario {scenario}"
        )

    plt.xlabel("Number of Nodes")
    plt.ylabel("Graph Density")
    plt.title("Graph Structure: Density vs Number of Nodes")

    plt.legend()
    plt.grid(True)

    plt.savefig("graph_density_comparison.png", dpi=300)

    plt.show()
    plt.close()


# Main execution
if __name__ == "__main__":

    results = read_results("results.csv")

    averages = calculate_averages(results)

    # Generate all experiment graphs
    plot_execution_times(averages)
    plot_edge_counts(averages)
    plot_graph_density(averages)

    # Display average benchmark results
    print("\nAVERAGE BENCHMARK RESULTS\n")

    for key, values in sorted(averages.items()):

        scenario, nodes = key

        print(
            f"Scenario: {scenario} | "
            f"Nodes: {nodes} | "
            f"Avg Edges: {values['Edges']:.1f} | "
            f"Avg Density: {values['Density']:.4f} | "
            f"BFS: {values['BFS_Time']:.8f} "
            f"(Std: {values['BFS_Std']:.8f}) | "
            f"Dijkstra: {values['Dijkstra_Time']:.8f} "
            f"(Std: {values['Dijkstra_Std']:.8f})"
        )

    print("\nAll graphs generated successfully.")
