import networkx as nx
import matplotlib.pyplot as plt

def vizual(G):
    plt.figure(figsize=(6, 5))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=500,
            node_color='lightblue', font_size=12, font_weight='bold')
    plt.show()

n = 15
p = 0.85

G = nx.erdos_renyi_graph(n, p)

degrees = []
for n in G.nodes():
    degrees.append(G.degree(n))

theor_avg_degree = (n - 1) * p
emper_avg_degree = sum(degrees) / n

print(f"Теоретическое среднее: {theor_avg_degree:.4f}, \nЭмпирическое среднее: {emper_avg_degree}")

vizual(G)