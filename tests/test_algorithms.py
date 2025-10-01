import random
import math
import pytest
from pathviz import Grid, bfs, dijkstra, astar, manhattan

def find_any_path(algo_gen):
    path = []
    for state in algo_gen:
        if state.get("done"):
            path = state.get("path", [])
            break
    return path

@pytest.mark.parametrize("rows,cols", [(10,15), (15,20)])
def test_bfs_finds_shortest_on_unweighted(rows, cols):
    rng = random.Random(123)
    grid = Grid(rows, cols, density=0.1, seed=42, allow_diagonal=False)
    start, goal = (0,0), (rows-1, cols-1)
    grid.set_wall(start, False); grid.set_wall(goal, False)

    p_bfs = find_any_path(bfs(grid, start, goal))
    p_astar = find_any_path(astar(grid, start, goal, manhattan))

    # If both exist, BFS should be >= as short as A* in unweighted case with admissible heuristic
    if p_bfs and p_astar:
        assert len(p_bfs) - 1 <= len(p_astar) - 1

def test_dijkstra_equals_bfs_when_all_costs_one():
    grid = Grid(12, 12, density=0.1, seed=7)
    start, goal = (0,0), (11,11)
    grid.set_wall(start, False); grid.set_wall(goal, False)
    p_bfs = find_any_path(bfs(grid, start, goal))
    p_d = find_any_path(dijkstra(grid, start, goal))
    if p_bfs and p_d:
        assert len(p_bfs) == len(p_d)

def test_astar_returns_empty_if_blocked():
    grid = Grid(6, 6, density=0.0)
    start, goal = (0,0), (5,5)
    # Build a hard wall line
    for r in range(6):
        grid.set_wall((r,3), True)
    grid.set_wall(start, False); grid.set_wall(goal, False)
    p = find_any_path(astar(grid, start, goal, manhattan))
    assert p == []
