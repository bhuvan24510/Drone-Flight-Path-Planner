import random

def generate_obstacles(rows, cols, count, start, goal):
    obstacles = set()

    while len(obstacles) < count:
        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)

        position = (row, col)

        if position != start and position != goal:
            obstacles.add(position)

    return obstacles


def create_grid(rows, cols, obstacles):
    grid = []

    for row in range(rows):
        current_row = []

        for col in range(cols):
            if (row, col) in obstacles:
                current_row.append(0)
            else:
                current_row.append(1)

        grid.append(current_row)

    return grid