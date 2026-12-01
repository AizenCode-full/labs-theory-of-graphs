import heapq
import networkx as nx
import matplotlib.pyplot as plt


def dijkstra(graph, start, end):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous_nodes = {vertex: None for vertex in graph}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_vertex == end:
            break

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous_nodes[current]
    path.reverse()

    return distances[end], path


def draw_graph(city_map, shortest_path):
    G = nx.Graph()

    
    for u, neighbors in city_map.items():
        for v, weight in neighbors.items():
            G.add_edge(u, v, weight=weight)

    
    pos = nx.spring_layout(G, seed=42)

    
    path_edges = list(zip(shortest_path, shortest_path[1:]))

    plt.figure(figsize=(9, 6))
    plt.title(f"Кратчайший маршрут: {' -> '.join(shortest_path)}", fontsize=13, fontweight='bold')

    
    nx.draw_networkx_nodes(G, pos, node_size=2200, node_color='#8ecae6', edgecolors='#023047')
    nx.draw_networkx_edges(G, pos, width=2, edge_color='#adb5bd')

   
    nx.draw_networkx_nodes(G, pos, nodelist=shortest_path, node_size=2400, node_color='#ffb703', edgecolors='#d62828', linewidths=2)
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=4, edge_color='#d62828')

   
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10, font_color='#1d3557')

    plt.axis('off')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    city_map = {
        'Вокзал': {'Центр': 10, 'Рынок': 15},
        'Центр': {'Вокзал': 10, 'Университет': 12, 'Парк': 15},
        'Рынок': {'Вокзал': 15, 'Парк': 10},
        'Университет': {'Центр': 12, 'Парк': 5, 'Технопарк': 10},
        'Парк': {'Центр': 15, 'Рынок': 10, 'Университет': 5, 'Технопарк': 18},
        'Технопарк': {'Университет': 10, 'Парк': 18}
    }

    start_point = 'Вокзал'
    end_point = 'Технопарк'

    total_time, shortest_path = dijkstra(city_map, start_point, end_point)

    print(f"Маршрут от '{start_point}' до '{end_point}':")
    print(f"Оптимальный путь: {' -> '.join(shortest_path)}")
    print(f"Минимальное время в пути: {total_time} мин.")

  
    draw_graph(city_map, shortest_path)
