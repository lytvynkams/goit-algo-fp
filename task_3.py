import heapq

def dijkstra(graph, start):
    # Ініціалізація відстаней
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    # Бінарна купа (піраміда)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Якщо знайдена відстань більша — пропускаємо
        if current_distance > distances[current_vertex]:
            continue

        # Перегляд сусідів
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            # Якщо знайдено коротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


def main():
    # Створення зваженого графа
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 5, 'D': 10},
        'C': {'A': 2, 'B': 5, 'D': 3},
        'D': {'B': 10, 'C': 3, 'E': 1},
        'E': {'D': 1}
    }

    start_vertex = 'A'
    shortest_paths = dijkstra(graph, start_vertex)

    print(f"Найкоротші шляхи від вершини {start_vertex}:")
    for vertex, distance in shortest_paths.items():
        print(f"{vertex}: {distance}")


if __name__ == "__main__":
    main()