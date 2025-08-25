import networkx as nx
import matplotlib.pyplot as plt

def create_chord_diagram(ip_address: str, data):
    """
    Create a chord diagram from a dictionary of AS origin -> AS destination counts.
    Args:
        ip_address (str): The queried IP address (for title).
        data (dict): Dictionary mapping origin AS to destination AS counts.
            Example: {123: "456", 789: "101", ...}
    """

    G = nx.DiGraph()

    for origin, dest in data.items():
        G.add_edge(origin, dest)

    pos = nx.circular_layout(G)
    nx.draw(G, pos, with_labels=True, arrows=True)
    plt.title(f'Anycast routing for {ip_address}')
    # Save the plot as svg
    plt.savefig(f"chord_diagram_{ip_address}.svg", format='svg')
    plt.show()
