"""
Eight Queens Problem — Search Space Problem
============================================
Assignment 2 - Problem Solving
Course: Artificial Intelligence

Problem: Place 8 queens on an 8×8 chessboard such that
         no two queens attack each other (same row, column, or diagonal).

State Space Formulation:
  State:        Tuple of 8 integers — queens[col] = row of queen in that column
                OR partial placement (fewer than 8 queens placed)
  Initial:      Empty board — () or (queens[0],)
  Goal:         All 8 queens placed with no attacks
  Actions:      Place next queen in any valid row of the next column
  Cost:         Number of queens placed
  State Space:  8^8 = 16,777,216 raw states (with pruning: much smaller)

Uses DFS with constraint pruning (backtracking) — most efficient.
Also shows BFS for comparison (much slower due to space explosion).
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../programming/search_algorithms'))
from dfs import dfs
import time


N = 8  # Board size


# ─────────────────────────────────────────────
# CONSTRAINT CHECK
# ─────────────────────────────────────────────

def is_safe(placement, row):
    """
    Check if placing a queen in 'row' for the next column is safe.
    placement[i] = row of queen in column i.
    """
    col = len(placement)
    for prev_col, prev_row in enumerate(placement):
        # Same row
        if prev_row == row:
            return False
        # Diagonal attack
        if abs(prev_col - col) == abs(prev_row - row):
            return False
    return True


def is_goal(state):
    """Goal: N queens placed with no conflicts."""
    return len(state) == N


# ─────────────────────────────────────────────
# SUCCESSOR FUNCTION (with pruning)
# ─────────────────────────────────────────────

def get_successors(state):
    """
    Given current partial placement (tuple), generate valid next states.
    state = tuple of row positions for queens in columns 0..len(state)-1.
    Places next queen in column len(state).
    """
    if len(state) == N:
        return []   # Terminal state

    col = len(state)
    successors = []

    for row in range(N):
        if is_safe(state, row):
            new_state = state + (row,)
            action = f"Place queen at (col={col}, row={row})"
            successors.append((action, new_state, 1))

    return successors


# ─────────────────────────────────────────────
# DISPLAY BOARD
# ─────────────────────────────────────────────

def print_board(placement):
    """Print the chessboard with queens."""
    print()
    print("    " + " ".join(str(c) for c in range(N)))
    print("  ┌" + "─┬" * (N - 1) + "─┐")
    for row in range(N):
        cells = []
        for col in range(N):
            if len(placement) > col and placement[col] == row:
                cells.append("♛")
            elif (row + col) % 2 == 0:
                cells.append("░")
            else:
                cells.append(" ")
        is_queen_row = any(len(placement) > col and placement[col] == row
                           for col in range(N))
        marker = "←" if is_queen_row else " "
        print(f"{row} │" + "│".join(cells) + f"│{marker}")
        if row < N - 1:
            print("  ├" + "─┼" * (N - 1) + "─┤")
    print("  └" + "─┴" * (N - 1) + "─┘")
    print()


# ─────────────────────────────────────────────
# COUNT ALL SOLUTIONS (Backtracking)
# ─────────────────────────────────────────────

_solution_count = [0]
_all_solutions  = []

def count_solutions(placement=(), limit=None):
    """Recursive backtracking to count/collect all solutions."""
    if len(placement) == N:
        _solution_count[0] += 1
        _all_solutions.append(placement)
        return

    col = len(placement)
    for row in range(N):
        if is_safe(placement, row):
            count_solutions(placement + (row,), limit)
            if limit and _solution_count[0] >= limit:
                return


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print(f"  {N}-QUEENS PROBLEM")
    print("=" * 55)
    print(f"  Place {N} queens on {N}×{N} board with no attacks.")
    print(f"  No two queens share row, column, or diagonal.")

    # ─── DFS to find first solution ───
    print(f"\n  [DFS] Finding first solution...")
    start = time.time()

    sol, stats = dfs(
        initial_state=(),
        goal_test=is_goal,
        get_successors=get_successors
    )

    elapsed = time.time() - start

    if sol:
        final_state = sol[-1][1]
        print(f"\n  ✅ First solution found!")
        print(f"  Nodes expanded  : {stats['nodes_expanded']}")
        print(f"  Nodes generated : {stats['nodes_generated']}")
        print(f"  Time taken      : {elapsed:.6f}s")
        print(f"  Placement       : {final_state}")
        print(f"  (col→row mapping: col 0→row {final_state[0]}, etc.)")
        print_board(final_state)
    else:
        print("  ❌ No solution found.")

    # ─── Count ALL solutions ───
    print(f"  [Backtracking] Counting all {N}-Queens solutions...")
    _solution_count[0] = 0
    _all_solutions.clear()

    start = time.time()
    count_solutions()
    elapsed = time.time() - start

    print(f"\n  Total solutions for {N}-Queens: {_solution_count[0]}")
    print(f"  Time to count all: {elapsed:.4f}s")

    if _all_solutions:
        print(f"\n  First 3 solutions:")
        for i, sol in enumerate(_all_solutions[:3], 1):
            print(f"\n  Solution {i}: {sol}")
            print_board(sol)

    print("=" * 55)
    print("  PROBLEM FORMULATION SUMMARY")
    print("=" * 55)
    print(f"""
  State:       Tuple of placed queen rows (col-indexed)
  Initial:     () — empty board
  Goal:        len(state) == {N} with no conflicts
  Actions:     Place next queen in any safe row
  Pruning:     Only generate safe placements (backtracking)
  Total sols:  {_solution_count[0]} solutions for {N}-Queens
  Best Search: DFS with constraint pruning (backtracking)
  Note:        BFS is impractical here — exponential memory usage
""")
