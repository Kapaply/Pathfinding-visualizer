from __future__ import annotations
import argparse, random, time
from statistics import mean
from typing import Callable, Dict, Tuple, List, Set

try:
    import matplotlib.pyplot as plt
except Exception:
    plt = None

from .grid import Grid, Coord
from .heuristics import manhattan
from .algorithms import bfs, dijkstra, astar

def run_once(algo: str, grid: Grid, start: Coord, goal: Coord) -> Dict[str, float]:
    explored_counts = []
    t0 = time.perf_counter()
    explored = 0
    path_len = 0
    if algo == "bfs":
        for state in bfs(grid, start, goal):
            visited = state.get("visited", set())
            explored = max(explored, len(visited))
            if state.get("done"):
                path = state.get("path", [])
                path_len = max(0, len(path) - 1)
    elif algo == "dijkstra":
        for state in dijkstra(grid, start, goal):
            visited = state.get("visited", set())
            explored = max(explored, len(visited))
            if state.get("done"):
                path = state.get("path", [])
                path_len = max(0, len(path) - 1)
    else:
        for state in astar(grid, start, goal, manhattan):
            visited = state.get("visited", set())
            explored = max(explored, len(visited))
            if state.get("done"):
                path = state.get("path", [])
                path_len = max(0, len(path) - 1)
    dt = time.perf_counter() - t0
    return {"time": dt, "explored": explored, "path_len": path_len}

def main():
    ap = argparse.ArgumentParser(description="Benchmark BFS/Dijkstra/A* on random grids")
    ap.add_argument("--rows", type=int, default=35)
    ap.add_argument("--cols", type=int, default=60)
    ap.add_argument("--density", type=float, default=0.3)
    ap.add_argument("--trials", type=int, default=5)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--plot", type=str, default=None, help="Save a PNG plot to this path")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    algos = ["bfs", "dijkstra", "astar"]
    results = {a: {"time": [], "explored": [], "path_len": []} for a in algos}

    for t in range(args.trials):
        grid = Grid(args.rows, args.cols, density=args.density, seed=rng.randrange(10**9))
        start, goal = (0, 0), (args.rows-1, args.cols-1)
        grid.set_wall(start, False); grid.set_wall(goal, False)
        for a in algos:
            stats = run_once(a, grid, start, goal)
            for k, v in stats.items():
                results[a][k].append(v)

    # Print aggregate
    print("Algorithm, avg_time(s), avg_explored, avg_path_len")
    for a in algos:
        print(f"{a}, {mean(results[a]['time']):.6f}, {mean(results[a]['explored']):.1f}, {mean(results[a]['path_len']):.1f}")

    if args.plot:
        if plt is None:
            print("matplotlib not installed. Install with: pip install -e .[plots]")
            return
        # Simple bar chart of avg time
        avg_times = [mean(results[a]["time"]) for a in algos]
        fig = plt.figure(figsize=(7,5))
        plt.bar(algos, avg_times)
        plt.title("Average Runtime by Algorithm")
        plt.ylabel("Seconds (lower is better)")
        plt.tight_layout()
        fig.savefig(args.plot)
        print(f"Saved plot to {args.plot}")

if __name__ == "__main__":
    main()
