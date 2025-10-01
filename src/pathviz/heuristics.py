from __future__ import annotations
from typing import Tuple
import math

Coord = Tuple[int, int]

def manhattan(a: Coord, b: Coord) -> float:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a: Coord, b: Coord) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])

def diagonal(a: Coord, b: Coord) -> float:
    # Chebyshev / 8-direction appropriate
    return max(abs(a[0]-b[0]), abs(a[1]-b[1]))
