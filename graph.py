import networkx as nx
import matplotlib.pyplot as plt


class Graph:
    def __init__(self, vertices):
        self.vertices = verticess

        self.adj_list = {v: [] for v in vertices}

    def add_edge(self, u, v):
    
        if u in self.adj_list and v in self.adj_list:
            self.adj_list[u].append(v)
            self.adj_list[v].append(u)

    def print_adj_list(self):
        print("=== Список смежности ===")
        for vertex, neighbors in self.adj_list.items():
            print(f"{vertex}: {neighbors}")

    def get_adj_matrix(self):
        size = len(self.vertices)
        matrix = []
        for _ in range(size):
            matrix.append([0 for _ in range(size)])

        for i, u in enumerate(self.vertices):
            for neighbor in self.adj_list[u]:
                j = self.vertices.index(neighbor)
                matrix[i][j] = 1
        return matrix

    def print_adj_matrix(self):
        print("\nМатрица смежности")
        matrix = self.get_adj_matrix()
        print("   ", "  ".join(self.vertices))
        for i, row in enumerate(matrix):
            print(f"{self.vertices[i]}  ", "  ".join(map(str, row)))

    def print_degrees(self):
        print("\nСтепени вершин")
        for vertex, neighbors in self.adj_list.items():
            print(f"deg({vertex}) = {len(neighbors)}")

    def visualize(self):
        G = nx.Graph()
        for u, neighbors in self.adj_list.items():
            for v in neighbors:
                G.add_edge(u, v)

       
        pos = nx.circular_layout(G)

        
        node_sizes = [len(self.adj_list[v]) * 700 + 800 for v in G.nodes()]
        node_colors = ['#ffb703' if len(self.adj_list[v]) == 3 else '#8ecae6' for v in G.nodes()]

        
        labels = {v: f"{v}\n(deg={len(self.adj_list[v])})" for v in G.nodes()}

        plt.figure(figsize=(7, 5))
        plt.title("Визуализация неориентированного графа и степеней вершин", fontsize=12, fontweight='bold')

        nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, edgecolors='#023047', linewidths=2)
        nx.draw_networkx_edges(G, pos, width=2.5, edge_color='#495057')
        nx.draw_networkx_labels(G, pos, labels=labels, font_size=10, font_weight='bold')

        plt.axis('off')
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    nodes = ['A', 'B', 'C', 'D', 'E']
    g = Graph(nodes)

    edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('C', 'E'), ('D', 'E')]
    for u, v in edges:
        g.add_edge(u, v)

    g.print_adj_list()
    g.print_adj_matrix()
    g.print_degrees()
    g.visualize()
