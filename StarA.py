#A*
import heapq
def a_star(graph, heuristic, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))
   # came_from = {}
    #g_score = {node: float('inf') for node in graph}
    g_cost={start: 0}
    parent = {start: None}
    while open_list:
        current_f,current_node = heapq.heappop(open_list)
        if current_node == goal:
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parent[current_node]
            path.reverse()
            return path, g_cost[goal]
        for neighbor, cost in graph.get(current_node, []):
            if neighbor not in g_cost or g_cost[current_node] + cost < g_cost[neighbor]:
                g_cost[neighbor] = g_cost[current_node] + cost
                f = g_cost[neighbor] + heuristic[neighbor]
                heapq.heappush(open_list, (f, neighbor))
                parent[neighbor] = current_node
    return None, float('inf')

graph = {'S':[('A',1), ('B',2)],
         'A':[('C',2), ('D',5)],
         'B':[('D',1)],
             'C':[('G',3)],
             'D':[('G',2)],
             'G':[]
             }
heuristic = {'S': 7, 'A': 6, 'B': 2, 'C': 1, 'D': 1, 'G': 0}
start = 'S'
goal = 'G'
path, cost = a_star(graph, heuristic, start, goal)
print("short path:", " ---> ".join(path))
print("cost:", cost)