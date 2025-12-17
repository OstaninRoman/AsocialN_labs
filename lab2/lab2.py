import networkx as nx
import matplotlib.pyplot as plt

edges = [(0, 1), (0, 2), (0, 3)]

def calc_centrality(edges):
    G = nx.Graph()
    G.add_edges_from(edges)
    centrality = nx.eigenvector_centrality_numpy(G, max_iter=1000, tol=1e-6)

    for node in sorted(centrality.keys()):
        print(f"{node}: {centrality[node]:.6f}")
    print('\n')

def vizual(edges):
    G = nx.Graph()
    G.add_edges_from(edges)
    plt.figure(figsize=(6, 5))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=500,
            node_color='lightblue', font_size=12, font_weight='bold')
    plt.show()

calc_centrality(edges)

vizual(edges)