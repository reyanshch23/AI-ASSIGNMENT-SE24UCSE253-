"""
BFS vs DFS — Performance Comparison
=====================================
Assignment 2 - Programming Assignment 3
Course: Artificial Intelligence

Runs both BFS and DFS on the same problems and compares:
- Nodes expanded
- Nodes generated
- Solution depth / cost
- Time taken
- Optimality of solution
"""

from bfs import bfs
from dfs import dfs, iterative_deepening_search


# ─────────────────────────────────────────────
# PROBLEM DEFINITIONS
# ─────────────────────────────────────────────

def water_jug_successors(state):
    j1, j2 = state
    CAP1, CAP2 = 4, 3
    successors = []
    if j1 < CAP1: successors.append(("Fill Jug1", (CAP1, j2), 1))
    if j2 < CAP2: successors.append(("Fill Jug2", (j1, CAP2), 1))
    if j1 > 0:    successors.append(("Empty Jug1", (0, j2), 1))
    if j2 > 0:    successors.append(("Empty Jug2", (j1, 0), 1))
    if j1 > 0 and j2 < CAP2:
        pour = min(j1, CAP2 - j2)
        successors.append((f"Pour J1→J2({pour}L)", (j1-pour, j2+pour), 1))
    if j2 > 0 and j1 < CAP1:
        pour = min(j2, CAP1 - j1)
        successors.append((f"Pour J2→J1({pour}L)", (j1+pour, j2-pour), 1))
    return successors


ROMANIA_MAP = {
    'Arad':      [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind':    [('Arad', 75), ('Oradea', 71)],
    'Oradea':    [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu':     [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj':     [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia':   [('Lugoj', 70), ('Dobreta', 75)],
    'Dobreta':   [('Mehadia', 75), ('Craiova', 120)],
    'Craiova':   [('Dobreta', 120), ('Rimnicu', 146), ('Pitesti', 138)],
    'Rimnicu':   [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Fagaras':   [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti':   [('Rimnicu', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101)],
}

def romania_successors(state):
    return [(f"→{city}", city, cost) for city, cost in ROMANIA_MAP.get(state, [])]


# ─────────────────────────────────────────────
# COMPARISON RUNNER
# ─────────────────────────────────────────────

def compare(problem_name, initial_state, goal_test, get_successors):
    print(f"\n{'='*60}")
    print(f"  PROBLEM: {problem_name}")
    print(f"  Initial: {initial_state}")
    print(f"{'='*60}")

    # Run BFS
    bfs_sol, bfs_stats = bfs(initial_state, goal_test, get_successors)
    # Run DFS
    dfs_sol, dfs_stats = dfs(initial_state, goal_test, get_successors)
    # Run IDS
    ids_sol, ids_stats = iterative_deepening_search(initial_state, goal_test, get_successors)

    bfs_depth = len(bfs_sol) if bfs_sol else None
    dfs_depth = len(dfs_sol) if dfs_sol else None
    ids_depth = ids_stats.get('solution_depth')

    # Print comparison table
    print(f"\n  {'Metric':<28} {'BFS':>10} {'DFS':>10} {'IDS':>10}")
    print(f"  {'-'*58}")
    print(f"  {'Nodes Expanded':<28} {bfs_stats['nodes_expanded']:>10} {dfs_stats['nodes_expanded']:>10} {ids_stats.get('nodes_expanded', '-'):>10}")
    print(f"  {'Nodes Generated':<28} {bfs_stats['nodes_generated']:>10} {dfs_stats['nodes_generated']:>10} {ids_stats.get('nodes_generated', '-'):>10}")
    print(f"  {'Solution Depth / Steps':<28} {str(bfs_depth):>10} {str(dfs_depth):>10} {str(ids_depth):>10}")
    print(f"  {'Solution Cost':<28} {str(bfs_stats['solution_cost']):>10} {str(dfs_stats['solution_cost']):>10} {'N/A':>10}")
    print(f"  {'Time (seconds)':<28} {bfs_stats['time_taken']:>10.6f} {dfs_stats['time_taken']:>10.6f} {'N/A':>10}")
    print(f"  {'Max Frontier Size':<28} {bfs_stats['max_frontier_size']:>10} {dfs_stats['max_frontier_size']:>10} {'N/A':>10}")

    # Optimality comment
    print(f"\n  Observations:")
    if bfs_depth is not None and dfs_depth is not None:
        if bfs_depth <= dfs_depth:
            print(f"  ✅ BFS found shorter/optimal path ({bfs_depth} steps vs DFS {dfs_depth} steps)")
        else:
            print(f"  ℹ️  DFS found path in {dfs_depth} steps, BFS in {bfs_depth} steps")
    if dfs_stats['nodes_expanded'] < bfs_stats['nodes_expanded']:
        print(f"  ✅ DFS expanded fewer nodes ({dfs_stats['nodes_expanded']} vs BFS {bfs_stats['nodes_expanded']})")
    print(f"  ✅ IDS combines completeness of BFS with space efficiency of DFS")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "★" * 60)
    print("  BFS vs DFS vs IDS — Performance Comparison")
    print("★" * 60)

    compare(
        problem_name="Water Jug (4L & 3L → get 2L)",
        initial_state=(0, 0),
        goal_test=lambda s: s[0] == 2 or s[1] == 2,
        get_successors=water_jug_successors
    )

    compare(
        problem_name="Romania Route (Arad → Bucharest)",
        initial_state='Arad',
        goal_test=lambda s: s == 'Bucharest',
        get_successors=romania_successors
    )

    print(f"\n{'='*60}")
    print("  SUMMARY — When to Use Which?")
    print(f"{'='*60}")
    print("""
  BFS:
    ✅ Use when solution is at shallow depth
    ✅ Use when you need the optimal (shortest) solution
    ❌ Avoid for problems with large branching factor (high memory)

  DFS:
    ✅ Use when memory is limited
    ✅ Use when solution is deep in the tree
    ❌ Avoid for problems with infinite paths (without depth limit)
    ❌ Not guaranteed to find optimal solution

  IDS (Iterative Deepening):
    ✅ Best of both worlds: complete + memory-efficient
    ✅ Optimal for unit costs
    ✅ Preferred in practice when branching factor is unknown
    ❌ Slightly slower due to repeated node generation
""")
