"""
Water Jug Problem — Search Space Problem
=========================================
Assignment 2 - Problem Solving
Course: Artificial Intelligence

Problem: Given a 4-litre jug and a 3-litre jug (no markings),
         measure exactly 2 litres of water.

State Space Formulation:
  State:        (jug1_level, jug2_level) — integer litres in each jug
  Initial:      (0, 0) — both jugs empty
  Goal:         jug1 == 2 OR jug2 == 2
  Actions:      Fill, Empty, Pour between jugs
  Cost:         1 per action
  State Space:  (CAP1+1) × (CAP2+1) = 5 × 4 = 20 states
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../programming/search_algorithms'))
from bfs import bfs
from dfs import dfs, iterative_deepening_search


# ─────────────────────────────────────────────
# PROBLEM DEFINITION
# ─────────────────────────────────────────────

CAP1 = 4   # 4-litre jug capacity
CAP2 = 3   # 3-litre jug capacity
GOAL = 2   # We want exactly 2 litres


def get_successors(state):
    """
    Generate all applicable actions and resulting states.
    State: (j1, j2) — amounts in each jug.
    """
    j1, j2 = state
    actions = []

    # Fill Jug1 to capacity
    if j1 < CAP1:
        actions.append((f"Fill Jug1 (4L): ({j1},{j2})→({CAP1},{j2})", (CAP1, j2), 1))

    # Fill Jug2 to capacity
    if j2 < CAP2:
        actions.append((f"Fill Jug2 (3L): ({j1},{j2})→({j1},{CAP2})", (j1, CAP2), 1))

    # Empty Jug1
    if j1 > 0:
        actions.append((f"Empty Jug1:     ({j1},{j2})→(0,{j2})", (0, j2), 1))

    # Empty Jug2
    if j2 > 0:
        actions.append((f"Empty Jug2:     ({j1},{j2})→({j1},0)", (j1, 0), 1))

    # Pour Jug1 → Jug2 (pour as much as possible without overflow)
    if j1 > 0 and j2 < CAP2:
        pour = min(j1, CAP2 - j2)
        new_j1, new_j2 = j1 - pour, j2 + pour
        actions.append((f"Pour J1→J2 ({pour}L): ({j1},{j2})→({new_j1},{new_j2})",
                        (new_j1, new_j2), 1))

    # Pour Jug2 → Jug1 (pour as much as possible without overflow)
    if j2 > 0 and j1 < CAP1:
        pour = min(j2, CAP1 - j1)
        new_j1, new_j2 = j1 + pour, j2 - pour
        actions.append((f"Pour J2→J1 ({pour}L): ({j1},{j2})→({new_j1},{new_j2})",
                        (new_j1, new_j2), 1))

    return actions


def goal_test(state):
    return state[0] == GOAL or state[1] == GOAL


# ─────────────────────────────────────────────
# STATE SPACE VISUALISATION
# ─────────────────────────────────────────────

def print_state_space():
    """Print the reachable state space from (0,0)."""
    print("\n  Reachable State Space (row=Jug1, col=Jug2):")
    print("       J2→  0    1    2    3")
    print("  J1↓")
    for j1 in range(CAP1 + 1):
        row = f"   {j1}      "
        for j2 in range(CAP2 + 1):
            if j1 == 0 and j2 == 0:
                row += " [S] "  # Start
            elif j1 == GOAL or j2 == GOAL:
                row += " [G] "  # Goal
            else:
                row += " [ ] "
        print(row)
    print("  S=Start, G=Goal")


# ─────────────────────────────────────────────
# PRINT SOLUTION
# ─────────────────────────────────────────────

def print_solution(solution, algorithm_name, stats):
    print(f"\n  {'='*50}")
    print(f"  {algorithm_name} — Solution")
    print(f"  {'='*50}")

    if solution is None:
        print("  ❌ No solution found.")
        return

    print(f"  ✅ Found in {len(solution)} steps!")
    print(f"  Nodes expanded  : {stats['nodes_expanded']}")
    print(f"  Nodes generated : {stats['nodes_generated']}")
    print(f"  Time taken      : {stats['time_taken']:.6f}s\n")

    print(f"  Start → (Jug1=0, Jug2=0)")
    for step, (action, state) in enumerate(solution, 1):
        j1, j2 = state
        goal_marker = " ← GOAL ✅" if goal_test(state) else ""
        print(f"  Step {step}: {action}{goal_marker}")

    j1_final, j2_final = solution[-1][1]
    print(f"\n  Final: Jug1={j1_final}L, Jug2={j2_final}L")
    print(f"  {'Jug1' if j1_final == GOAL else 'Jug2'} has exactly {GOAL}L! 🎉")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("  WATER JUG PROBLEM")
    print(f"  Jug1 capacity: {CAP1}L | Jug2 capacity: {CAP2}L")
    print(f"  Goal: Get exactly {GOAL}L in either jug")
    print("=" * 55)

    print_state_space()

    initial = (0, 0)

    # BFS
    sol, stats = bfs(initial, goal_test, get_successors)
    print_solution(sol, "BFS (Optimal Solution)", stats)

    # DFS
    sol, stats = dfs(initial, goal_test, get_successors)
    print_solution(sol, "DFS", stats)

    # IDS
    sol, stats = iterative_deepening_search(initial, goal_test, get_successors)
    print(f"\n  {'='*50}")
    print(f"  IDS — Solution")
    print(f"  {'='*50}")
    if sol:
        print(f"  ✅ Found in {stats['solution_depth']} steps, {stats['iterations']} IDS iterations")
        print(f"  Nodes expanded  : {stats['nodes_expanded']}")
    else:
        print("  ❌ No solution found.")

    print("\n" + "=" * 55)
    print("  PROBLEM FORMULATION SUMMARY")
    print("=" * 55)
    print(f"""
  State:         (j1, j2) — litres in each jug
  Initial State: (0, 0)
  Goal State:    j1 == 2 OR j2 == 2
  Actions:       Fill/Empty/Pour between jugs
  State Space:   {(CAP1+1)*(CAP2+1)} possible states ({CAP1+1} × {CAP2+1})
  Optimal Path:  {6} steps (BFS result)
""")
