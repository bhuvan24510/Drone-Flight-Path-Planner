from heapq import heappop, heappush
from itertools import count
from math import sqrt


def heuristic(a, b):
    """Calculate octile distance for diagonal movement."""
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])

    return max(dx, dy) + (sqrt(2) - 1) * min(dx, dy)


def astar(grid, start, goal):

    rows = len(grid)
    cols = len(grid[0])

    if grid[start[0]][start[1]] == 0:
        return None

    if grid[goal[0]][goal[1]] == 0:
        return None

    directions = [
        (-1, 0, 1),
        (1, 0, 1),
        (0, -1, 1),
        (0, 1, 1),
        (-1, -1, sqrt(2)),
        (-1, 1, sqrt(2)),
        (1, -1, sqrt(2)),
        (1, 1, sqrt(2))
    ]

    open_list = []
    counter = count()

    heappush(
        open_list,
        (heuristic(start, goal), next(counter), start)
    )

    came_from = {}
    g_score = {start: 0}
    closed_set = set()

    while open_list:

        _, _, current = heappop(open_list)

        if current in closed_set:
            continue

        closed_set.add(current)

        if current == goal:

            path = []
            node = goal

            while node in came_from:
                path.append(node)
                node = came_from[node]

            path.append(start)
            path.reverse()

            return path

        row, col = current

        for dr, dc, movement_cost in directions:

            nr = row + dr
            nc = col + dc

            neighbor = (nr, nc)

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            if grid[nr][nc] == 0:
                continue

            # Prevent diagonal corner cutting
            if dr != 0 and dc != 0:

                if grid[row + dr][col] == 0:
                    continue

                if grid[row][col + dc] == 0:
                    continue

            tentative_g = g_score[current] + movement_cost

            if tentative_g < g_score.get(neighbor, float("inf")):

                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heappush(
                    open_list,
                    (f_score, next(counter), neighbor)
                )

    return None