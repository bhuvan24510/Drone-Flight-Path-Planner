import pygame
import sys

from path_planning.astar import astar
from simulation.drone import Drone
from utils.obstacles import generate_obstacles, create_grid


# Initialize Pygame
pygame.init()

# Window settings
CELL_SIZE = 30
ROWS = 20
COLS = 20

WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Drone Flight Path Planner")

clock = pygame.time.Clock()

# Start and destination
start = (0, 0)
goal = (19, 19)

# Generate obstacles
obstacles = generate_obstacles(
    ROWS, COLS, 65, start, goal
)

# Create grid
grid = create_grid(ROWS, COLS, obstacles)

# Calculate path
path = astar(grid, start, goal)

# Create drone
drone = Drone(start)

if path:
    drone.set_path(path)
    print("Flight path found!")
else:
    print("No valid path found!")


# Main simulation loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    # Draw grid
    for row in range(ROWS):
        for col in range(COLS):

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            if (row, col) in obstacles:
                pygame.draw.rect(screen, (0, 0, 0), rect)
            else:
                pygame.draw.rect(screen, (220, 220, 220), rect, 1)

    # Draw path
    if path:
        for row, col in path:
            pygame.draw.rect(
                screen,
                (0, 150, 255),
                (
                    col * CELL_SIZE + 5,
                    row * CELL_SIZE + 5,
                    CELL_SIZE - 10,
                    CELL_SIZE - 10
                )
            )

    # Move drone
    if path and not drone.has_reached_destination():
        drone.move()

    # Draw drone
    row, col = drone.position

    pygame.draw.circle(
        screen,
        (255, 0, 0),
        (
            col * CELL_SIZE + CELL_SIZE // 2,
            row * CELL_SIZE + CELL_SIZE // 2
        ),
        10
    )

    # Draw start
    pygame.draw.circle(
        screen,
        (0, 200, 0),
        (
            start[1] * CELL_SIZE + CELL_SIZE // 2,
            start[0] * CELL_SIZE + CELL_SIZE // 2
        ),
        7
    )

    # Draw destination
    pygame.draw.circle(
        screen,
        (255, 165, 0),
        (
            goal[1] * CELL_SIZE + CELL_SIZE // 2,
            goal[0] * CELL_SIZE + CELL_SIZE // 2
        ),
        7
    )

    pygame.display.flip()

    clock.tick(5)

pygame.quit()
sys.exit()