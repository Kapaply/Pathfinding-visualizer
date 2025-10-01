from __future__ import annotations
import random
from typing import Iterable, List, Tuple, Optional

Coord = Tuple[int, int]

class Grid:
    """Grid graph for pathfinding.

    - `0` means open cell; `1` means wall.
    - `cost[r][c]` lets you assign a traversal cost (>=1) for weighted terrains.
    - Neighbors default to 4-directional; can enable 8-directional.
    """

    def __init__(
        self,
        rows: int,
        cols: int,
        walls: Optional[List[List[int]]] = None,
        density: float = 0.25,
        seed: Optional[int] = None,
        allow_diagonal: bool = False,
    ):
        assert rows > 1 and cols > 1
        self.rows, self.cols = rows, cols
        self.allow_diagonal = allow_diagonal
        rng = random.Random(seed)
        if walls is None:
            walls = [[1 if rng.random() < density else 0 for _ in range(cols)] for _ in range(rows)]
            # Keep borders open for better solvability
            for r in range(rows):
                walls[r][0] = walls[r][cols-1] = 0
            for c in range(cols):
                walls[0][c] = walls[rows-1][c] = 0
        self.walls = walls
        self.cost = [[1 for _ in range(cols)] for _ in range(rows)]

    def in_bounds(self, rc: Coord) -> bool:
        r, c = rc
        return 0 <= r < self.rows and 0 <= c < self.cols

    def passable(self, rc: Coord) -> bool:
        r, c = rc
        return self.walls[r][c] == 0

    def neighbors(self, rc: Coord) -> Iterable[Coord]:
        r, c = rc
        steps4 = [(1,0), (-1,0), (0,1), (0,-1)]
        steps8 = steps4 + [(1,1), (1,-1), (-1,1), (-1,-1)]
        steps = steps8 if self.allow_diagonal else steps4
        for dr, dc in steps:
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if self.in_bounds(nxt) and self.passable(nxt):
                yield nxt

    def set_wall(self, rc: Coord, is_wall: bool = True) -> None:
        r, c = rc
        self.walls[r][c] = 1 if is_wall else 0

    def set_cost(self, rc: Coord, w: int) -> None:
        assert w >= 1
        r, c = rc
        self.cost[r][c] = w

    def weight(self, rc: Coord) -> int:
        r, c = rc
        return self.cost[r][c]

    def random_open_cell(self, seed: Optional[int] = None) -> Coord:
        rng = random.Random(seed)
        while True:
            r = rng.randrange(self.rows)
            c = rng.randrange(self.cols)
            if self.passable((r,c)):
                return (r,c)
