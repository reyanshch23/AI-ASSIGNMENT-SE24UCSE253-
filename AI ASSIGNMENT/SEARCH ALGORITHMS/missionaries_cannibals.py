"""
Missionaries and Cannibals Problem
=====================================
Assignment 2 - Problem Solving
Course: Artificial Intelligence

Problem: 3 missionaries and 3 cannibals must cross a river.
         The boat holds at most 2 people.
         Constraint: Cannibals must NEVER outnumber missionaries
                     on either bank (or missionaries get eaten).

State Space Formulation:
  State:        (M_left, C_left, boat_side)
                M_left = missionaries on left bank (0–3)
                C_left = cannibals on left bank (0–3)
                boat_side = 'L' or 'R'
  Initial:      (3, 3, 'L') — all on left, boat on left
  Goal:         (0, 0, 'R') — all moved to right bank
  Actions:      Move 1 or 2 people across (at least 1 must row)
  Constraint:   Cannibals ≤ Missionaries on each bank (unless 0 missionaries)
  State Space:  4 × 4 × 2 = 32 max (many invalid)
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../programming/search_algorithms'))
from bfs import bfs
from dfs import dfs


# ─────────────────────────────────────────────
# PROBLEM DEFINITION
# ─────────────────────────────────────────────

TOTAL_M = 3  # Total missionaries
TOTAL_C = 3  # Total cannibals

# Possible boat loads: (missionaries, cannibals)
# At least 1 person must be in the boat
BOAT_LOADS = [(1, 0), (2, 0), (0, 1), (1, 1), (0, 2)]


def is_valid(state):
    """
    Check if state satisfies the constraint:
    Cannibals must not outnumber missionaries on either bank
    (unless there are 0 missionaries on that bank).
    """
    m_left, c_left, _ = state
    m_right = TOTAL_M - m_left
    c_right = TOTAL_C - c_left

    # All values must be non-negative
    if m_left < 0 or c_left < 0 or m_right < 0 or c_right < 0:
        return False

    # Left bank constraint
    if m_left > 0 and c_left > m_left:
        return False

    # Right bank constraint
    if m_right > 0 and c_right > m_right:
        return False

    return True


def get_successors(state):
    """
    Generate all valid next states.
    """
    m_left, c_left, boat = state
    successors = []

    for (m_move, c_move) in BOAT_LOADS:
        if boat == 'L':
            # Boat moves from Left to Right
            new_state = (m_left - m_move, c_left - c_move, 'R')
            direction = f"Move ({m_move}M, {c_move}C) L→R"
        else:
            # Boat moves from Right to Left
            new_state = (m_left + m_move, c_left + c_move, 'L')
            direction = f"Move ({m_move}M, {c_move}C) R→L"

        if is_valid(new_state):
            successors.append((direction, new_state, 1))

    return successors


def goal_test(state):
    return state == (0, 0, 'R')


# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

def display_state(state):
    """Pretty-print a state."""
    m_left, c_left, boat = state
    m_right = TOTAL_M - m_left
    c_right = TOTAL_C - c_left

    boat_pos = "⛵←" if boat == 'L' else "→⛵"

    left  = f"[{'M'*m_left}{'C'*c_left:3s}]"
    right = f"[{'M'*m_right}{'C'*c_right:3s}]"
    return f"  LEFT{left} ~~~{boat_pos}~~~ RIGHT{right}"


def print_solution(solution, algorithm_name, stats):
    print(f"\n  {'='*55}")
    print(f"  {algorithm_name} — Solution")
    print(f"  {'='*55}")

    if solution is None:
        print("  ❌ No solution found.")
        return

    print(f"  ✅ Found in {len(solution)} crossings!")
    print(f"  Nodes expanded: {stats['nodes_expanded']}")
    print()

    # Print initial state
    initial = (TOTAL_M, TOTAL_C, 'L')
    print(f"  START:  {display_state(initial)}")

    for step, (action, state) in enumerate(solution, 1):
        goal_marker = " ← GOAL! ✅" if goal_test(state) else ""
        print(f"  Step {step:2d}: {action:30s} {display_state(state)}{goal_marker}")


# ─────────────────────────────────────────────
# PRINT FULL STATE SPACE
# ─────────────────────────────────────────────

def print_state_space_summary():
    """Count all valid states."""
    valid_states = []
    for m in range(TOTAL_M + 1):
        for c in range(TOTAL_C + 1):
            for b in ['L', 'R']:
                s = (m, c, b)
                if is_valid(s):
                    valid_states.append(s)

    print(f"\n  Total valid states: {len(valid_states)} / 32 possible")
    print("  (Many (m,c) combinations are invalid due to constraints)")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("  MISSIONARIES AND CANNIBALS PROBLEM")
    print("=" * 60)
    print(f"  {TOTAL_M} Missionaries + {TOTAL_C} Cannibals must cross the river")
    print(f"  Boat capacity: 2 | Constraint: C ≤ M on each bank")
    print()
    print("  State: (M_left, C_left, boat_side)")
    print("  Initial: (3, 3, L) | Goal: (0, 0, R)")

    print_state_space_summary()

    initial = (TOTAL_M, TOTAL_C, 'L')

    # BFS — finds optimal solution
    sol, stats = bfs(initial, goal_test, get_successors)
    print_solution(sol, "BFS (Optimal)", stats)

    # DFS
    sol_dfs, stats_dfs = dfs(initial, goal_test, get_successors)
    print_solution(sol_dfs, "DFS", stats_dfs)

    print("\n" + "=" * 60)
    print("  PROBLEM FORMULATION SUMMARY")
    print("=" * 60)
    print("""
  State:         (M_left, C_left, boat_side)
  Initial:       (3, 3, 'L')
  Goal:          (0, 0, 'R')
  Boat loads:    (1M,0C), (2M,0C), (0C,1C), (1M,1C), (0M,2C)
  Constraint:    C ≤ M on each bank (if M > 0)
  Optimal:       11 crossings (BFS result)
  State Space:   ~16 valid states (from 32 possible)
""")
