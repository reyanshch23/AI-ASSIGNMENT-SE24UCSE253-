"""
Depth-First Search (DFS) — Uninformed Search
==============================================
Assignment 2 - Programming Assignment 3
Course: Artificial Intelligence

DFS explores deepest nodes first using a LIFO stack.
Properties:
  - Complete: No (may loop in infinite state spaces)
  - Optimal: No
  - Time Complexity: O(b^m)
  - Space Complexity: O(b*m)  ← Key advantage over BFS
  b = branching factor, m = maximum depth
"""

import time
from collections import namedtuple


# ─────────────────────────────────────────────
# NODE CLASS
# ─────────────────────────────────────────────

class Node:
    """Represents a node in the search tree."""

    def __init__(self, state, parent=None, action=None, path_cost=0, depth=0):
        self.state     = state
        self.parent    = parent
        self.action    = action
        self.path_cost = path_cost
        self.depth     = depth

    def __repr__(self):
        return f"Node({self.state})"


def get_solution(node: Node) -> list:
    """Trace back from goal to root — return list of (action, state)."""
    path = []
    while node.parent is not None:
        path.append((node.action, node.state))
        node = node.parent
    path.reverse()
    return path


# ─────────────────────────────────────────────
# DFS — ITERATIVE (Stack-Based)
# ─────────────────────────────────────────────

def dfs(initial_state, goal_test, get_successors, max_depth=None):
    """
    Depth-First Search (Iterative, using explicit stack).

    Args:
        initial_state: Starting state.
        goal_test: Function(state) → True if goal.
        get_successors: Function(state) → list of (action, next_state, cost).
        max_depth: Optional depth limit (None = unlimited).

    Returns:
        (solution_path, stats_dict) or (None, stats_dict).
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

    root = Node(state=initial_state)
    frontier = [root]        # ← LIFO Stack (list used as stack)
    explored = set()

    while frontier:
        stats['max_frontier_size'] = max(stats['max_frontier_size'], len(frontier))

        node = frontier.pop()   # Pop from top (LIFO)

        if goal_test(node.state):
            stats['time_taken'] = time.time() - start_time
            stats['solution_depth'] = node.depth
            stats['solution_cost']  = node.path_cost
            return get_solution(node), stats

        state_key = str(node.state)
        if state_key in explored:
            continue
        explored.add(state_key)
        stats['nodes_expanded'] += 1

        # Apply depth limit if set
        if max_depth is not None and node.depth >= max_depth:
            continue

        # Expand children — push in REVERSE order so left child is explored first
        children = []
        for action, next_state, cost in get_successors(node.state):
            if str(next_state) not in explored:
                child = Node(
                    state=next_state,
                    parent=node,
                    action=action,
                    path_cost=node.path_cost + cost,
                    depth=node.depth + 1
                )
                children.append(child)
                stats['nodes_generated'] += 1

        for child in reversed(children):   # Reverse so first successor is on top
            frontier.append(child)

    stats['time_taken'] = time.time() - start_time
    return None, stats


# ─────────────────────────────────────────────
# DFS — RECURSIVE
# ─────────────────────────────────────────────

def dfs_recursive(state, goal_test, get_successors, explored=None, depth=0,
                  parent=None, action=None, path_cost=0):
    """
    Depth-First Search — Recursive version.
    Returns solution path or None.
    """
    if explored is None:
        explored = set()

    if goal_test(state):
        return [(action, state)] if action else []

    explored.add(str(state))

    for act, next_state, cost in get_successors(state):
        if str(next_state) not in explored:
            result = dfs_recursive(
                next_state, goal_test, get_successors,
                explored, depth + 1, state, act, path_cost + cost
            )
            if result is not None:
                if action:
                    return [(action, state)] + result
                return result

    return None   # Dead end


# ─────────────────────────────────────────────
# DFS VARIANT: DEPTH-LIMITED SEARCH (DLS)
# ─────────────────────────────────────────────

def depth_limited_search(initial_state, goal_test, get_successors, limit):
    """
    DFS with a depth limit.
    Returns (solution, 'cutoff') or (solution, 'failure').
    """
    stats = {'nodes_expanded': 0, 'nodes_generated': 1, 'cutoff': False}

    def recursive_dls(node, limit):
        if goal_test(node.state):
            return get_solution(node)

        if limit == 0:
            stats['cutoff'] = True
            return 'cutoff'

        cutoff_occurred = False
        for action, next_state, cost in get_successors(node.state):
            child = Node(next_state, node, action, node.path_cost + cost, node.depth + 1)
            stats['nodes_generated'] += 1

            result = recursive_dls(child, limit - 1)
            if result == 'cutoff':
                cutoff_occurred = True
            elif result is not None:
                stats['nodes_expanded'] += 1
                return result

        return 'cutoff' if cutoff_occurred else None

    root = Node(initial_state)
    result = recursive_dls(root, limit)
    return result, stats


# ─────────────────────────────────────────────
# DFS VARIANT: ITERATIVE DEEPENING DFS (IDS)
# ─────────────────────────────────────────────

def iterative_deepening_search(initial_state, goal_test, get_successors, max_limit=50):
    """
    Iterative Deepening DFS — combines BFS completeness + DFS space.
    Runs DLS with increasing depth limits: 0, 1, 2, 3, ...
    """
    total_stats = {
        'nodes_expanded': 0,
        'nodes_generated': 0,
        'iterations': 0,
        'solution_depth': None,
    }

    for depth in range(max_limit):
        total_stats['iterations'] += 1
        result, stats = depth_limited_search(initial_state, goal_test, get_successors, depth)
        total_stats['nodes_expanded'] += stats['nodes_expanded']
        total_stats['nodes_generated'] += stats['nodes_generated']

        if result != 'cutoff' and result is not None:
            total_stats['solution_depth'] = depth
            return result, total_stats
        elif result is None:
            return None, total_stats   # No solution exists

    return None, total_stats


# ─────────────────────────────────────────────
# SAMPLE PROBLEMS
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


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def print_stats(stats: dict, label: str):
    print(f"\n  📊 {label} Performance:")
    for k, v in stats.items():
        print(f"     {k:25s}: {v}")


if __name__ == "__main__":
    print("=" * 55)
    print("  DFS — Water Jug Problem (get 2L)")
    print("=" * 55)

    solution, stats = dfs(
        initial_state=(0, 0),
        goal_test=lambda s: s[0] == 2 or s[1] == 2,
        get_successors=water_jug_successors
    )

    if solution:
        print("\n  ✅ DFS Solution Found!")
        print("  Path: (0, 0) →", " → ".join(str(s) for _, s in solution))
        stats['solution_depth'] = len(solution)
    else:
        print("  ❌ No solution (DFS).")
    print_stats(stats, "DFS")

    # ─────────────────────────────────
    print("\n" + "=" * 55)
    print("  DEPTH LIMITED SEARCH (limit=6)")
    print("=" * 55)

    result, stats = depth_limited_search(
        initial_state=(0, 0),
        goal_test=lambda s: s[0] == 2 or s[1] == 2,
        get_successors=water_jug_successors,
        limit=6
    )

    if result and result != 'cutoff':
        print(f"\n  ✅ DLS Solution Found! Steps: {len(result)}")
    elif result == 'cutoff':
        print("  ⚠️  Cutoff — no solution within depth limit.")
    else:
        print("  ❌ No solution found.")
    print_stats(stats, "DLS")

    # ─────────────────────────────────
    print("\n" + "=" * 55)
    print("  ITERATIVE DEEPENING SEARCH (IDS)")
    print("=" * 55)

    solution, stats = iterative_deepening_search(
        initial_state=(0, 0),
        goal_test=lambda s: s[0] == 2 or s[1] == 2,
        get_successors=water_jug_successors
    )

    if solution:
        print(f"\n  ✅ IDS Solution Found! Depth: {stats['solution_depth']}")
        print("  Path: (0, 0) →", " → ".join(str(s) for _, s in solution))
    else:
        print("  ❌ No solution found.")
    print_stats(stats, "IDS")
