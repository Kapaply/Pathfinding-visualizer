from __future__ import annotations
from typing import Dict, Iterable, Iterator, List, Optional, Tuple
import heapq
from collections import deque

from .grid import Grid, Coord

# ---------- Utilities ----------
def reconstruct_path(parent: Dict[Coord, Optional[Coord]], start: Coord, goal: Coord) -> List[Coord]:
    path = []
    cur: Optional[Coord] = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    if path and path[0] == start:
        return path
    return []

# ---------- BFS (unweighted) ----------
def bfs(grid: Grid, start: Coord, goal: Coord) -> Iterator[Dict]:
    """Yield states as the search progresses for visualization.

    Yields dicts: { 'frontier': set, 'visited': set, 'parent': dict, 'current': coord, 'done': bool }

    Final yield includes the solution path in 'path'.
    """
    q = deque([start])
    visited = set([start])
    parent: Dict[Coord, Optional[Coord]] = {start: None}

    while q:
        current = q.popleft()
        yield {
            "algo": "bfs",
            "current": current,
            "frontier": set(q),
            "visited": visited.copy(),
            "parent": parent.copy(),
            "done": False,
        }
        if current == goal:
            path = reconstruct_path(parent, start, goal)
            yield {"algo": "bfs", "current": current, "frontier": set(), "visited": visited.copy(),
                   "parent": parent.copy(), "path": path, "done": True}
            return
        for nxt in grid.neighbors(current):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = current
                q.append(nxt)

    yield {"algo": "bfs", "current": None, "frontier": set(), "visited": visited.copy(),
           "parent": parent.copy(), "path": [], "done": True}

# ---------- Dijkstra (weighted) ----------
def dijkstra(grid: Grid, start: Coord, goal: Coord) -> Iterator[Dict]:
    dist: Dict[Coord, float] = {start: 0.0}
    parent: Dict[Coord, Optional[Coord]] = {start: None}
    visited = set()
    pq: List[Tuple[float, Coord]] = [(0.0, start)]

    while pq:
        g, current = heapq.heappop(pq)
        if current in visited:
            continue
        visited.add(current)

        yield {
            "algo": "dijkstra",
            "current": current,
            "frontier": set(n for _, n in pq),
            "visited": visited.copy(),
            "parent": parent.copy(),
            "dist": dist.copy(),
            "done": False,
        }

        if current == goal:
            path = reconstruct_path(parent, start, goal)
            yield {"algo": "dijkstra", "current": current, "frontier": set(),
                   "visited": visited.copy(), "parent": parent.copy(), "dist": dist.copy(),
                   "path": path, "done": True}
            return

        for nxt in grid.neighbors(current):
            w = grid.weight(nxt)
            ng = g + w
            if ng < dist.get(nxt, float('inf')):
                dist[nxt] = ng
                parent[nxt] = current
                heapq.heappush(pq, (ng, nxt))

    yield {"algo": "dijkstra", "current": None, "frontier": set(), "visited": visited.copy(),
           "parent": parent.copy(), "dist": dist.copy(), "path": [], "done": True}

# ---------- A* (heuristic) ----------
def astar(grid: Grid, start: Coord, goal: Coord, heuristic) -> Iterator[Dict]:
    g_score: Dict[Coord, float] = {start: 0.0}
    parent: Dict[Coord, Optional[Coord]] = {start: None}
    visited = set()
    pq: List[Tuple[float, float, Coord]] = []  # (f, g, node)

    def f(n: Coord) -> float:
        return g_score.get(n, float('inf')) + heuristic(n, goal)

    heapq.heappush(pq, (heuristic(start, goal), 0.0, start))

    while pq:
        fcur, gcur, current = heapq.heappop(pq)
        if current in visited:
            continue
        visited.add(current)

        yield {
            "algo": "astar",
            "current": current,
            "frontier": set(n for _, _, n in pq),
            "visited": visited.copy(),
            "parent": parent.copy(),
            "g": g_score.copy(),
            "done": False,
        }

        if current == goal:
            path = reconstruct_path(parent, start, goal)
            yield {"algo": "astar", "current": current, "frontier": set(),
                   "visited": visited.copy(), "parent": parent.copy(), "g": g_score.copy(),
                   "path": path, "done": True}
            return

        for nxt in grid.neighbors(current):
            tentative = gcur + grid.weight(nxt)
            if tentative < g_score.get(nxt, float('inf')):
                g_score[nxt] = tentative
                parent[nxt] = current
                heapq.heappush(pq, (tentative + heuristic(nxt, goal), tentative, nxt))

    yield {"algo": "astar", "current": None, "frontier": set(),
           "visited": visited.copy(), "parent": parent.copy(), "g": g_score.copy(),
           "path": [], "done": True}
