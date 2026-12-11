
from collections import deque


def shortest_path(graph, start, target):
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        node = queue.popleft()

        for child in graph[node]:
            if child not in visited:
                visited.add(child)
                parent[child] = node
                queue.append(child)

    if target not in parent:
        return []

    path = []
    current = target

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}



print(shortest_path(graph, "A", "D"))  # ['A', 'B', 'D']
print(shortest_path(graph, "A", "E"))  # []
print(shortest_path(graph, "A", "A"))  # ['A']
