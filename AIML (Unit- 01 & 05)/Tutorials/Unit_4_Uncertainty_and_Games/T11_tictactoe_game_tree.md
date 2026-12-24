# Tutorial 11: 2-Level Tic-Tac-Toe Game Tree
- **Level 0 (MAX - X):** Chooses move maximizing utility (win = `+1`, draw = `0`, loss = `-1`).
- **Level 1 (MIN - O):** Responds with move minimizing utility.
- **Optimal Play:** Center/corner moves force at least a draw (`0`) against optimal play, or a win (`+1`) if the opponent errs.
