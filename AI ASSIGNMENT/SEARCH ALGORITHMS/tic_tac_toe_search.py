"""
Tic Tac Toe — Search Space Problem
====================================
Assignment 2 - Problem Solving
Course: Artificial Intelligence

State Space Formulation:
  State:        Board as tuple of 9 values (None, 'X', 'O')
  Initial:      All None (empty board)
  Actions:      Place mark in any empty cell (0-8)
  Transition:   Update board after placing mark
  Goal:         Three in a row, column, or diagonal — or full board (draw)
  Cost:         1 per move (minimise moves to win)

Uses BFS to find shortest path to terminal state (win/draw).
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../programming/search_algorithms'))
from bfs import bfs, Node, get_solution
from collections import deque
import time


# ─────────────────────────────────────────────
# BOARD UTILITIES
# ─────────────────────────────────────────────

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6),              # Diagonals
]

def print_board(board):
    """Pretty print a board state."""
    symbols = {None: '.', 'X': 'X', 'O': 'O'}
    print()
    for row in range(3):
        cells = [symbols[board[row * 3 + col]] for col in range(3)]
        print("  " + " │ ".join(cells))
        if row < 2:
            print("  " + "──┼──" * 2 + "──")
    print()


def check_winner(board):
    """Return 'X', 'O', 'Draw', or None (game ongoing)."""
    for (a, b, c) in WIN_LINES:
        if board[a] is not None and board[a] == board[b] == board[c]:
            return board[a]
    if all(cell is not None for cell in board):
        return 'Draw'
    return None


def get_current_player(board):
    """X goes first. Count moves to determine whose turn it is."""
    x_count = board.count('X')
    o_count = board.count('O')
    return 'X' if x_count == o_count else 'O'


# ─────────────────────────────────────────────
# SEARCH PROBLEM FORMULATION
# ─────────────────────────────────────────────

def ttt_successors(state):
    """Generate all valid next states from current board state."""
    board = list(state)
    winner = check_winner(tuple(board))
    if winner is not None:
        return []   # Terminal state — no actions

    player = get_current_player(tuple(board))
    successors = []

    for i in range(9):
        if board[i] is None:
            new_board = board[:]
            new_board[i] = player
            action = f"{player} places at cell {i} (row {i//3+1}, col {i%3+1})"
            successors.append((action, tuple(new_board), 1))

    return successors


def ttt_goal_test(state):
    """Goal: any terminal state (win or draw)."""
    return check_winner(state) is not None


# ─────────────────────────────────────────────
# EXPLORE FULL GAME TREE
# ─────────────────────────────────────────────

def explore_game_tree():
    """Explore the full Tic Tac Toe state space using BFS."""
    initial = tuple([None] * 9)
    frontier = deque([initial])
    visited = {initial}

    total_states = 0
    terminal_wins_x = 0
    terminal_wins_o = 0
    terminal_draws  = 0

    start = time.time()

    while frontier:
        state = frontier.popleft()
        total_states += 1

        result = check_winner(state)
        if result == 'X':
            terminal_wins_x += 1
        elif result == 'O':
            terminal_wins_o += 1
        elif result == 'Draw':
            terminal_draws += 1
        else:
            for _, next_state, _ in ttt_successors(state):
                if next_state not in visited:
                    visited.add(next_state)
                    frontier.append(next_state)

    elapsed = time.time() - start

    print("=" * 50)
    print("  TIC TAC TOE — STATE SPACE ANALYSIS")
    print("=" * 50)
    print(f"  Total unique states : {total_states:,}")
    print(f"  X wins              : {terminal_wins_x:,}")
    print(f"  O wins              : {terminal_wins_o:,}")
    print(f"  Draws               : {terminal_draws:,}")
    print(f"  Time to explore     : {elapsed:.4f}s")


# ─────────────────────────────────────────────
# FIND FIRST WINNING PATH (BFS)
# ─────────────────────────────────────────────

def find_first_win():
    """Use BFS to find the shortest path to an X win."""
    print("\n" + "=" * 50)
    print("  BFS: Finding shortest path to X winning")
    print("=" * 50)

    initial = tuple([None] * 9)

    solution, stats = bfs(
        initial_state=initial,
        goal_test=lambda s: check_winner(s) == 'X',
        get_successors=ttt_successors
    )

    if solution:
        print(f"\n  ✅ Found win in {len(solution)} moves!")
        print(f"  Nodes expanded: {stats['nodes_expanded']}")
        board = initial
        print_board(board)
        for action, next_board in solution:
            print(f"  → {action}")
            print_board(next_board)
            board = next_board
        print(f"  🏆 Result: {check_winner(board)}")
    else:
        print("  No winning path found.")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    explore_game_tree()
    find_first_win()

    print("\n" + "=" * 50)
    print("  TIC TAC TOE — PROBLEM FORMULATION SUMMARY")
    print("=" * 50)
    print("""
  State:         Tuple of 9 values (None/'X'/'O')
  Initial State: (None, None, ..., None) — empty board
  Actions:       Place X or O at any empty cell (0-8)
  Transition:    New board with mark placed
  Goal Test:     check_winner(state) is not None
  Path Cost:     1 per move
  State Space:   9! / symmetries ≈ 5,478 unique states
  Search Type:   BFS (finds minimum moves to terminal state)
""")
