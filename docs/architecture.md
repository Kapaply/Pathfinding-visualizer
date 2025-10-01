# Architecture & DSA Notes

## Grid as Graph
- Vertices are cells `(r, c)`; edges connect to valid neighbors (4- or 8-neighborhood).
- Edge weights default to 1; can be set higher for weighted terrains.

## Algorithms
- **BFS** (queue) for unweighted shortest path.
- **Dijkstra** (binary heap priority queue) for non-negative edge weights.
- **A\*** uses a priority `f = g + h`; admissible heuristics:
  - **Manhattan** for 4-neighbors
  - **Euclidean** or **Diagonal (Chebyshev)** for 8-neighbors

We maintain:
- `dist`/`g`: cost from start
- `parent`: to reconstruct paths
- `visited`: expanded nodes (for visualization)

## Complexity
Let `V = rows*cols`, `E ≈ 4V` (or `8V`).  
- BFS: `O(V + E)` ≈ `O(V)`
- Dijkstra: `O(E log V)` with binary heap → `O(V log V)`
- A\*: `O(E log V)` worst-case; often much faster if heuristic is informative.

## Visualizer
- **CLI**: prints frames per expansion; highlights frontier/visited/path.
- **Pygame**: colors for wall, open, start, goal, frontier, visited, final path.

## Extending
- Add diagonal moves flag and different heuristics.
- Weighted terrains: set `grid.cost[r][c]` > 1 to simulate rough terrain.
- Maze generation: randomized Prim or recursive division.
