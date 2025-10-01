from __future__ import annotations
import argparse, sys, time, math
from typing import Tuple, List, Set
try:
    import pygame
except Exception as e:
    pygame = None

from .grid import Grid, Coord
from .heuristics import manhattan, euclidean, diagonal
from .algorithms import bfs, dijkstra, astar

COLOR = {
    "bg": (30, 30, 36),
    "wall": (60, 60, 70),
    "cell": (220, 220, 230),
    "start": (80, 200, 120),
    "goal": (230, 80, 80),
    "visited": (80, 140, 220),
    "frontier": (80, 200, 220),
    "path": (230, 200, 80),
    "grid": (50, 50, 58),
}

def draw(screen, grid: Grid, start: Coord, goal: Coord, visited: Set[Coord], frontier: Set[Coord], path: List[Coord], cell_size: int):
    rows, cols = grid.rows, grid.cols
    screen.fill(COLOR["bg"])
    for r in range(rows):
        for c in range(cols):
            x, y = c * cell_size, r * cell_size
            rect = (x, y, cell_size-1, cell_size-1)
            color = COLOR["cell"]
            if grid.walls[r][c] == 1:
                color = COLOR["wall"]
            pygame.draw.rect(screen, color, rect)
    # overlays
    for (r, c) in visited:
        rect = (c*cell_size, r*cell_size, cell_size-1, cell_size-1)
        pygame.draw.rect(screen, COLOR["visited"], rect)
    for (r, c) in frontier:
        rect = (c*cell_size, r*cell_size, cell_size-1, cell_size-1)
        pygame.draw.rect(screen, COLOR["frontier"], rect)
    for (r, c) in path:
        rect = (c*cell_size, r*cell_size, cell_size-1, cell_size-1)
        pygame.draw.rect(screen, COLOR["path"], rect)
    # start/goal
    pygame.draw.rect(screen, COLOR["start"], (start[1]*cell_size, start[0]*cell_size, cell_size-1, cell_size-1))
    pygame.draw.rect(screen, COLOR["goal"], (goal[1]*cell_size, goal[0]*cell_size, cell_size-1, cell_size-1))

def main():
    ap = argparse.ArgumentParser(description="Pygame Pathfinding Visualizer")
    ap.add_argument("--rows", type=int, default=30)
    ap.add_argument("--cols", type=int, default=50)
    ap.add_argument("--density", type=float, default=0.25)
    ap.add_argument("--algo", type=str, default="astar", choices=["bfs", "dijkstra", "astar"])
    ap.add_argument("--diag", action="store_true")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--heuristic", type=str, default="manhattan", choices=["manhattan", "euclidean", "diagonal"])
    ap.add_argument("--speed", type=float, default=0.01, help="Seconds per frame")
    ap.add_argument("--cell", type=int, default=20, help="Cell size in pixels")
    args = ap.parse_args()

    if pygame is None:
        print("Pygame not installed. Install with: pip install -e .[viz]")
        sys.exit(1)

    grid = Grid(args.rows, args.cols, density=args.density, seed=args.seed, allow_diagonal=args.diag)
    start, goal = (0, 0), (args.rows-1, args.cols-1)
    grid.set_wall(start, False)
    grid.set_wall(goal, False)

    heuristic_map = {"manhattan": manhattan, "euclidean": euclidean, "diagonal": diagonal}
    heuristic = heuristic_map[args.heuristic]

    if args.algo == "bfs":
        gen = bfs(grid, start, goal)
    elif args.algo == "dijkstra":
        gen = dijkstra(grid, start, goal)
    else:
        gen = astar(grid, start, goal, heuristic)

    pygame.init()
    screen = pygame.display.set_mode((args.cols*args.cell, args.rows*args.cell))
    pygame.display.set_caption("Pathfinding Visualizer")
    clock = pygame.time.Clock()

    final_path = []
    running = True
    for state in gen:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
        if not running:
            break
        visited = state.get("visited", set())
        frontier = state.get("frontier", set())
        final_path = state.get("path", [])
        draw(screen, grid, start, goal, visited, frontier, final_path or [], args.cell)
        pygame.display.flip()
        clock.tick(60)
        time.sleep(args.speed)

    # Hold final screen a bit
    end = time.time() + 1.0
    while time.time() < end and running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
