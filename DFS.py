# Graph as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F','k'],
    'D': [],
    'E': [],
    'F': []
}

visited = set()
traversal_order = []

def dfs(node):
    visited.add(node)              # Mark node as visited
    traversal_order.append(node)   # Visit the node

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)

# Start DFS from A
dfs('A')

print("DFS Traversal Order:")
print(" → ".join(traversal_order))