from collections import deque

# Graph as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F','k'],
    'D': [],
    'E': [],
    'F': [],
    'k': [] 
}

# Initialize the queue, visited set, and result list
queue = deque()
visited = set()
traversal_order = []

start_node = 'A'
queue.append(start_node)   # Enqueue node A
visited.add(start_node)    # Mark A as visited

# BFS Traversal
while queue:
    current = queue.popleft()
    traversal_order.append(current)

    for neighbor in graph[current]:
        if neighbor not in visited:
            queue.append(neighbor)
            visited.add(neighbor)

# Print result
print("\nFinal Traversal Order:")
print(" → ".join(traversal_order))
