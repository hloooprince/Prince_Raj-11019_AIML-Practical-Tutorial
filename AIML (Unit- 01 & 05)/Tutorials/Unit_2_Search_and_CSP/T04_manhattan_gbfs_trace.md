# Tutorial 4: Manhattan Distance & Greedy Best-First Search
- **Manhattan Distance** $h(n) = \sum |x_i - x_{goal}| + |y_i - y_{goal}|$.
- Example: If tile `1` is at (1,1) and goal is (0,0), distance = $|1-0|+|1-0|=2$.
- **GBFS Trace:** Always expand the frontier node with the smallest $h(n)$ until the goal state ($h=0$) is reached.
