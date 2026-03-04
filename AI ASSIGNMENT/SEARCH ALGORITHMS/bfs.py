"""
Breadth-First Search (BFS) — Uninformed Search
================================================
Assignment 2 - Programming Assignment 3
Course: Artificial Intelligence

BFS explores nodes level-by-level using a FIFO queue.
Properties:
  - Complete: Yes
  - Optimal: Yes (for unit step costs)
  - Time Complexity: O(b^d)
  - Space Complexity: O(b^d)
  b = branching factor, d = depth of shallowest goal
"""

from collections import deque
import time


# ─────────────────────────────────────────────
# NODE CLASS
# ─────────────────────────────────────────────

class Node:
    """Represents a node in the search tree."""

    def __init__(self, state, parent=None, action=None, path_cost=0, depth=0):
        self.state     = state       # State this node represents
        self.parent    = parent      # Parent node
        self.action    = action      # Action taken to reach this node
        self.path_cost = path_cost   # g(n): cost from root to this node
        self.depth     = depth       # Depth in the search tree

    def __repr__(self):
        return f"Node({self.state})"

    def __eq__(self, other):
        return isinstance(other, Node) and self.state == other.state

    def __hash__(self):
        return hash(str(self.state))


def get_solution(node: Node) -> list:
    """Trace back from goal node to root — return list of (action, state)."""
    path = []
    while node.parent is not None:
        path.append((node.action, node.state))
        node = node.parent
    path.reverse()
    return path


# ─────────────────────────────────────────────
# BFS ALGORITHM
# ─────────────────────────────────────────────

def bfs(initial_state, goal_test, get_successors):
    """
    Breadth-First Search.

    Args:
        initial_state: Starting state of the problem.
        goal_test: Function(state) → True if state is a goal.
        get_successors: Function(state) → list of (action, next_state, cost).

    Returns:
        (solution_path, stats_dict) or (None, stats_dict) if no solution.
    """
    stats = {
        'nodes_expanded': 0,
        'nodes_generated': 1,
        'max_frontier_size': 1,
        'time_taken': 0,
        'solution_depth': None,
        'solution_cost': None,
    }

    start_time = time.time()

    # Check if initial state is goal
    if goal_test(initial_state):
        stats['time_taken'] = time.time() - start_time
        stats['solution_depth'] = 0
        stats['solution_cost'] = 0
        return [], stats

    # FIFO Queue (frontier)
    root = Node(state=initial_state)
    frontier = deque([root])         # ← FIFO Queue
    explored = set()                 # Visited states
    explored.add(str(initial_state))

    while frontier:
        stats['max_frontier_size'] = max(stats['max_frontier_size'], len(frontier))

        # Pop from front (FIFO)
        node = frontier.popleft()
        stats['nodes_expanded'] += 1

        # Expand successors
        for action, next_state, cost in get_successors(node.state):
            state_key = str(next_state)

            if state_key not in explored:
                child = Node(
                    state=next_state,
                    parent=node,
                    action=action,
                    path_cost=node.path_cost + cost,
                    depth=node.depth + 1
                )
                stats['nodes_generated'] += 1

                # Goal test on generation (BFS standard)
                if goal_test(next_state):
                    stats['time_taken'] = time.time() - start_time
                    stats['solution_depth'] = child.depth
                    stats['solution_cost']  = child.path_cost
                    return get_solution(child), stats

                explored.add(state_key)
                frontier.append(child)   # Add to back (FIFO)

    stats['time_taken'] = time.time() - start_time
    return None, stats   # No solution found


# ─────────────────────────────────────────────
# EXAMPLE PROBLEM: WATER JUG (4L & 3L)
# ─────────────────────────────────────────────

def water_jug_successors(state):
    """
    Water Jug problem: 4L jug and 3L jug.
    State: (jug1_level, jug2_level)
    Goal: Get exactly 2L in either jug.
    """
    j1, j2 = state
    CAP1, CAP2 = 4, 3
    successors = []

    # Fill Jug1
    if j1 < CAP1:
        successors.append(("Fill Jug1 (4L)", (CAP1, j2), 1))
    # Fill Jug2
    if j2 < CAP2:
        successors.append(("Fill Jug2 (3L)", (j1, CAP2), 1))
    # Empty Jug1
    if j1 > 0:
        successors.append(("Empty Jug1", (0, j2), 1))
    # Empty Jug2
    if j2 > 0:
        successors.append(("Empty Jug2", (j1, 0), 1))
    # Pour Jug1 → Jug2
    if j1 > 0 and j2 < CAP2:
        pour = min(j1, CAP2 - j2)
        successors.append((f"Pour Jug1→Jug2 ({pour}L)", (j1 - pour, j2 + pour), 1))
    # Pour Jug2 → Jug1
    if j2 > 0 and j1 < CAP1:
        pour = min(j2, CAP1 - j1)
        successors.append((f"Pour Jug2→Jug1 ({pour}L)", (j1 + pour, j2 - pour), 1))

    return successors


# ─────────────────────────────────────────────
# EXAMPLE PROBLEM: GRAPH SEARCH
# ─────────────────────────────────────────────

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
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
}

def romania_successors(state):
    return [(f"Go to {city}", city, cost) for city, cost in ROMANIA_MAP.get(state, [])]


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def print_stats(stats: dict, problem_name: str):
    print(f"\n  📊 BFS Performance — {problem_name}")
    print(f"     Nodes Expanded   : {stats['nodes_expanded']}")
    print(f"     Nodes Generated  : {stats['nodes_generated']}")
    print(f"     Max Frontier Size: {stats['max_frontier_size']}")
    print(f"     Solution Depth   : {stats['solution_depth']}")
    print(f"     Solution Cost    : {stats['solution_cost']}")
    print(f"     Time Taken       : {stats['time_taken']:.6f}s")


if __name__ == "__main__":
    print("=" * 55)
    print("  BFS — Water Jug Problem (4L & 3L → get 2L)")
    print("=" * 55)

    solution, stats = bfs(
        initial_state=(0, 0),
        goal_test=lambda s: s[0] == 2 or s[1] == 2,
        get_successors=water_jug_successors
    )

    if solution:
        print("\n  ✅ Solution Found!")
        print(f"  Steps: {len(solution)}")
        print("\n  Path:")
        print(f"    Start → (0, 0)")
        for action, state in solution:
            print(f"    {action} → {state}")
    else:
        print("  ❌ No solution found.")

    print_stats(stats, "Water Jug")

    print("\n" + "=" * 55)
    print("  BFS — Romania Route (Arad → Bucharest)")
    print("=" * 55)

    solution, stats = bfs(
        initial_state='Arad',
        goal_test=lambda s: s == 'Bucharest',
        get_successors=romania_successors
    )

    if solution:
        print("\n  ✅ Solution Found!")
        print(f"  Path: Arad → " + " → ".join(state for _, state in solution))
        print(f"  Total cost: {stats['solution_cost']} km")
    else:
        print("  ❌ No solution found.")

    print_stats(stats, "Romania Map")
