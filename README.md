# Drone Flight Path Planner

**A\*-based obstacle-avoiding path planning and simulation in Python**

A drone flight path planner on a 2D grid. Obstacles are generated at random, the shortest collision-free route from start to destination is computed with a from-scratch **A\*** search (8-directional movement, octile-distance heuristic), and the drone is animated along the resulting path in real time using **Pygame**.

> Project by **Bhuvaneshwari N**, Department of Aeronautical Engineering, Dhanalakshmi Srinivasan College of Engineering and Technology.

---

## Features

- Random obstacle environment that always keeps the start and goal free
- A\* implemented from first principles (no external pathfinding library)
- 8-directional movement with true costs (straight = 1, diagonal = √2)
- Corner-cutting prevention: no diagonal squeeze between touching obstacles
- Admissible and consistent **octile-distance** heuristic, so paths are optimal
- Clear failure handling: prints `No valid path found!` when no route exists
- Real-time Pygame visualization of the grid, path and drone
- Modular code: planning, simulation and utilities are independent packages

## Demo

Add a screenshot or GIF of the simulation here:

```
![Simulation](docs/demo.gif)
```

## Visual Legend

| Color | Element |
|---|---|
| Black squares | Obstacles |
| Light grey outlines | Free cells |
| Blue squares | Planned path |
| Red circle | Drone |
| Green circle | Start |
| Orange circle | Destination |

## Project Structure

```
Drone-Flight-Path-Planner/
├── main.py                    # Entry point: setup, planning, render loop
├── requirements.txt
├── path_planning/
│   ├── __init__.py
│   └── astar.py               # Heuristic + A* search
├── simulation/
│   ├── __init__.py
│   └── drone.py               # Drone state and path following
└── utils/
    ├── __init__.py
    └── obstacles.py           # Obstacle generation and grid construction
```

## Installation

Requires **Python 3.8+** and **Pygame 2.0+**.

```bash
git clone https://github.com/bhuvan24510/Drone-Flight-Path-Planner.git
cd Drone-Flight-Path-Planner
pip install -r requirements.txt
```

`requirements.txt`:

```
pygame>=2.0
```

## Usage

```bash
python main.py
```

Each run generates a new random map. The console prints `Flight path found!` and the drone follows the blue path to the destination, or prints `No valid path found!` and stays at the start.

## Default Configuration

| Parameter | Value |
|---|---|
| Grid size | 20 × 20 |
| Cell size | 30 px (600 × 600 window) |
| Start | (0, 0), top-left |
| Goal | (19, 19), bottom-right |
| Obstacles | 65 (about 16% of cells) |
| Frame rate | 5 FPS |

Change these values in `main.py`.

## How It Works

1. `main.py` defines the grid size, start and goal.
2. `generate_obstacles()` produces a set of blocked cells.
3. `create_grid()` converts the set into a 2D list (`1` = free, `0` = obstacle).
4. `astar()` searches the grid and returns a list of `(row, col)` cells, or `None`.
5. The `Drone` receives the path and advances one waypoint per frame.
6. The render loop draws the grid, path, drone, start and goal each frame.

### A\* Search

Each cell is scored by `f(n) = g(n) + h(n)`, where `g` is the exact cost from the start and `h` is the estimated remaining cost. The open list is a binary min-heap (`heapq`) with a tie-breaking counter. `g_score` and `came_from` dictionaries track best costs and predecessors, and a closed set skips stale heap entries.

### Octile Distance Heuristic

```
h = max(dx, dy) + (√2 − 1) · min(dx, dy)
```

This equals the true cost on an empty grid, so it never overestimates. It is admissible and consistent, which guarantees the shortest path.

### Corner-Cutting Prevention

A diagonal move is allowed only if both orthogonal neighbors it brushes past are free, so the drone never flies through a zero-width gap.

## Complexity

| Aspect | Complexity |
|---|---|
| Time (worst case) | O(E log V) = O(V log V) |
| Space | O(V) |
| Obstacle membership test | O(1) (set lookup) |

## Testing

Verified by running and inspecting these scenarios:

- Empty or sparse map: near-straight diagonal path
- Moderate obstacles (default): path bends around obstacles through free cells only
- Diagonal gap between touching obstacles: path does not squeeze through
- Start or goal blocked: `astar()` returns `None`
- Goal enclosed by obstacles: open list exhausts, returns `None`
- Repeated runs: different random maps, start and goal always free

## Limitations

- Random maps may be unsolvable (no connectivity check)
- `generate_obstacles()` never terminates if `count` exceeds `rows × cols − 2`
- Static environment: no moving obstacles or replanning
- 2D only: no altitude, wind, battery or turning-radius model
- Drone jumps between cell centers instead of moving smoothly
- Grid A\* paths can contain optimal but unnecessary zig-zags

## Future Work

- [ ] Regenerate the map until a valid path exists
- [ ] Interactive controls: click to place/remove obstacles and set start/goal
- [ ] Smooth motion interpolation and path smoothing
- [ ] Moving obstacles with real-time replanning (e.g., D\* Lite)
- [ ] Compare Dijkstra, Greedy Best-First, Theta\*, RRT (nodes expanded, path length, runtime)
- [ ] 3D environment with altitude and no-fly zones
- [ ] Automated test suite
- [ ] On-screen statistics (path length, search effort)

## References

1. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107.
2. Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach*. Pearson.
3. Patel, A. *Amit's A\* Pages* (heuristics for grid maps). Stanford University.
4. Python Software Foundation. [`heapq`: Heap queue algorithm](https://docs.python.org/3/library/heapq.html).
5. [Pygame documentation](https://www.pygame.org/docs/)

## Author

**Bhuvaneshwari N**
Department of Aeronautical Engineering
Dhanalakshmi Srinivasan College of Engineering and Technology
GitHub: [@bhuvan24510](https://github.com/bhuvan24510)

## License

Released under the MIT License. Add a `LICENSE` file to the repository root.
