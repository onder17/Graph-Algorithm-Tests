import networkx as nx
import random


#Generating a random graph
def generate_random_graph(num_nodes, edge_probability, seed=42):

    graph = nx.gnp_random_graph(
        num_nodes,
        edge_probability,
        seed=seed
    )

    # Use the same seed for reproducible edge weights
    rng = random.Random(seed)

    # Assign random weights to edges
    for u, v in graph.edges():
        graph[u][v]['weight'] = rng.randint(1, 10)

    return graph



# Scenario 2: Generate a connected graph with a fixed number of edges
def generate_fixed_edge_graph(num_nodes, num_edges, seed=42):

    max_edges = num_nodes * (num_nodes - 1) // 2

    if num_edges < num_nodes - 1:
        raise ValueError("A connected graph needs at least V-1 edges.")

    if num_edges > max_edges:
        raise ValueError("Too many edges for this number of nodes.")

    graph = nx.Graph()
    graph.add_nodes_from(range(num_nodes))

    rng = random.Random(seed)

    # First, create a connected graph using a random spanning tree
    for node in range(1, num_nodes):
        parent = rng.randrange(node)
        graph.add_edge(node, parent)

    # Add random edges until the target edge count is reached
    while graph.number_of_edges() < num_edges:
        u, v = rng.sample(range(num_nodes), 2)

        if not graph.has_edge(u, v):
            graph.add_edge(u, v)

    # Assign random weights
    for u, v in graph.edges():
        graph[u][v]['weight'] = rng.randint(1, 10)

    return graph

if __name__ == "__main__":

    test_graph = generate_fixed_edge_graph(100, 200)

    print("Nodes:", test_graph.number_of_nodes())
    print("Edges:", test_graph.number_of_edges())
    print("Connected:", nx.is_connected(test_graph))
    print("Density:", round(nx.density(test_graph), 4))