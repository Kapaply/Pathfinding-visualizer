from __future__ import annotations
import argparse, time, shutil, os
from typing import Tuple, List, Set
from .grid import Grid, Coord
from .heuristics import manhattan, euclidean, diagonal
from .algorithms import bfs, dijkstra, astar

RESET = "\033[0m"
BOLD = "\033[1m"
COLORS = {
    "wall": "\033[100m",
    "start": "\033[42m",
    "goal": "\033[41m",
    "visited": "\033[44m",
    "frontier": "\033[46m",
    "path": "\033[43m",
}

def draw(grid: Grid, start: Coord, goal: Coord, visited: Set[Coord], frontier: Set[Coord], path: List[Coord]):
    rows, cols = grid.rows, grid.cols
    s = []
    for r in range(rows):
        row_chars = []
        for c in range(cols):
            cell = (r, c)
            ch = "  "
            color = ""
            if cell == start:
                color = COLORS["start"]
            elif cell == goal:
                color = COLORS["goal"]
            elif grid.walls[r][c] == 1:
                color = COLORS["wall"]
            elif path and cell in path:
                color = COLORS["path"]
            elif cell in frontier:
                color = COLORS["frontier"]
            elif cell in visited:
                color = COLORS["visited"]
            row_chars.append(f"{color}{ch}{RESET}")
        s.append("".join(row_chars))
    print("\n".join(s))

def main():
    ap = argparse.ArgumentParser(description="CLI Pathfinding Visualizer")
    ap.add_argument("--rows", type=int, default=25)
    ap.add_argument("--cols", type=int, default=45)
    ap.add_argument("--density", type=float, default=0.25, help="Wall probability in (0,1)")
    ap.add_argument("--algo", type=str, default="astar", choices=["bfs", "dijkstra", "astar"])
    ap.add_argument("--speed", type=float, default=0.02, help="Seconds per frame")
    ap.add_argument("--diag", action="store_true", help="Allow diagonal moves")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--heuristic", type=str, default="manhattan", choices=["manhattan", "euclidean", "diagonal"])
    args = ap.parse_args()

    grid = Grid(args.rows, args.cols, density=args.density, seed=args.seed, allow_diagonal=args.diag)
    start = (0, 0)
    goal = (args.rows-1, args.cols-1)
    grid.set_wall(start, False)
    grid.set_wall(goal, False)

    heuristic_map = {
        "manhattan": manhattan,
        "euclidean": euclidean,
        "diagonal": diagonal,
    }
    heuristic = heuristic_map[args.heuristic]

    if args.algo == "bfs":
        gen = bfs(grid, start, goal)
    elif args.algo == "dijkstra":
        gen = dijkstra(grid, start, goal)
    else:
        gen = astar(grid, start, goal, heuristic)

    # Clear screen
    os.system("cls" if os.name == "nt" else "clear")
    final_path = []
    for state in gen:
        os.system("cls" if os.name == "nt" else "clear")
        visited = state.get("visited", set())
        frontier = state.get("frontier", set())
        final_path = state.get("path", [])
        draw(grid, start, goal, visited, frontier, final_path or [])
        time.sleep(args.speed)

    if final_path:
        print(f"\n{BOLD}Path length: {len(final_path)-1}{RESET}")
    else:
        print(f"\n{BOLD}No path found.{RESET}")

if __name__ == "__main__":
    main()
