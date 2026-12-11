

from collections import deque


def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    order = []
    parent = {start: None}

    while queue:
        node = queue.popleft()
        order.append(node)
        for child in graph[node]:
            if child not in visited:
                visited.add(child)
                parent[child] = node
                queue.append(child)

    return order



graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}



print(bfs(graph, "A"))
# ['A', 'B', 'C', 'D']
