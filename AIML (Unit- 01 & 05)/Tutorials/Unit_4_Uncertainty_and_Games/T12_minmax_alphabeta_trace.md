# Tutorial 12: Min-Max & Alpha-Beta Pruning Trace
For leaves `[3, 5, 6]`, `[9, 1, 2]`, `[0, -1, 4]` (MAX at root, MIN at level 1):
- **MIN node 1:** `min(3,5,6) = 3` → root `alpha = 3`.
- **MIN node 2:** sees `9`, then `1` → `1 <= alpha(3)`, **prune `2`**.
- **MIN node 3:** sees `0` → `0 <= alpha(3)`, **prune `-1, 4`**.
- **Optimal value:** `3`.
