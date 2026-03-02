import networkx as nx
import matplotlib.pyplot as plt

def visualize(graph_data):
    # Create empty graph
    G = nx.Graph()

    # Add edges from adjacency list
    for user in graph_data:
        for friend in graph_data[user]:
            G.add_edge(user, friend)

    # Draw graph
    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(G)  # Automatic layout

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        node_color="skyblue",
        font_size=10,
        font_weight="bold",
        edge_color="gray"
    )

    plt.title("Social Network Graph Visualization")
    plt.show()