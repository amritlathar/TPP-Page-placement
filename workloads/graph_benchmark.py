from collections import deque

graph = {}

for i in range(1000):

    graph[i] = [
        (i + 1) % 1000,
        (i + 2) % 1000
    ]

visited = set()

queue = deque([0])

while queue:

    node = queue.popleft()

    if node not in visited:

        visited.add(node)

        for neighbor in graph[node]:

            queue.append(neighbor)

print("Graph benchmark completed")