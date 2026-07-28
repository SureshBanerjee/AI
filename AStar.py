import numpy as np
import heapq
import matplotlib.pyplot as plt
from math import sqrt


# Heuristic Function
def heuristic(a, b):
    return sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)


# Get Valid Neighbors
def get_neighbors(grid, node):

    x, y = node

    directions = [
        (1, 0), (-1, 0),
        (0, 1), (0, -1),
        (1, 1), (-1, -1),
        (1, -1), (-1, 1)
    ]

    neighbors = []

    for dx, dy in directions:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):

            if grid[nx][ny] == 0:
                neighbors.append((nx, ny))

    return neighbors


# Reconstruct Path
def reconstruct_path(came_from, current):

    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    return path[::-1]


# A* Algorithm
def astar(grid, start, goal):

    open_list = []

    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_score = {start: 0}

    while open_list:

        _, current = heapq.heappop(open_list)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(grid, current):

            tentative_g = g_score[current] + heuristic(current, neighbor)

            if neighbor not in g_score or tentative_g < g_score[neighbor]:

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(open_list, (f_score, neighbor))

    return []


# ==========================
# GRID
# ==========================

grid = np.zeros((20, 20))

# Create obstacles
grid[5, 5:15] = 1
grid[6:15, 10] = 1

start = (2, 2)
goal = (18, 18)

# Find Path
path = astar(grid, start, goal)

# ==========================
# VISUALIZATION
# ==========================

plt.figure(figsize=(7, 7))

# Draw Grid
for x in range(len(grid)):
    for y in range(len(grid[0])):

        if grid[x][y] == 1:
            plt.fill_between(
                [y - 0.5, y + 0.5],
                x - 0.5,
                x + 0.5,
                color='black'
            )

# Draw Path
if path:

    px = [p[1] for p in path]
    py = [p[0] for p in path]

    plt.plot(px, py, color='blue', linewidth=2.5, label='Path')

# Draw Start and Goal
plt.scatter(start[1], start[0],
            color='green',
            s=150,
            label='Start')

plt.scatter(goal[1], goal[0],
            color='red',
            s=150,
            label='Goal')

# Styling
plt.title("A* Pathfinding Result")

plt.grid(True)

plt.xlim(-0.5, 19.5)
plt.ylim(19.5, -0.5)

plt.legend()

plt.show()