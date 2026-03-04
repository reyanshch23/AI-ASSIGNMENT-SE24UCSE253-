# Q7. Search Problem Formulation and Key Terminology

## How is a Search Problem Formulated?

A search problem is formally defined as a tuple:

```
Problem = (S, s₀, A, T, G, c)

Where:
  S  = Set of all states (State Space)
  s₀ = Initial State
  A  = Set of Actions
  T  = Transition Model: T(s, a) → s'
  G  = Goal States (or Goal Test)
  c  = Action Cost Function: c(s, a, s') → real number
```

---

## Key Terminology Defined

### 1. State
A **state** is a representation of a particular configuration of the world at a point in time.

- States capture only **relevant information** (abstraction).
- **Example (Route Finding):** State = Current city (e.g., "Arad")
- **Example (8-Puzzle):** State = Current arrangement of the 8 tiles
- **Example (Water Jug):** State = (amount in jug1, amount in jug2) e.g., (2, 3)

---

### 2. State Space
The **state space** is the **set of all possible states** reachable from the initial state via any sequence of actions.

- Can be finite or infinite.
- Represented as a **graph** where nodes = states, edges = actions.
- **Example (8-Puzzle):** 9!/2 = 181,440 states
- **Example (Chess):** ~10⁴³ states (enormous)

---

### 3. Initial State
The **initial state** `s₀` is the state in which the agent **starts**.

- **Example (Route Finding):** Start in city "Arad"
- **Example (Water Jug, 4L & 3L jugs):** Initial state = (0, 0) — both jugs empty

---

### 4. Goal State
A **goal state** is any state that satisfies the **goal condition**.

- Can be one specific state or a set of states.
- Defined by a **goal test function**: `GOAL-TEST(s) → True/False`
- **Example (Route Finding):** Goal = reach "Bucharest"
- **Example (Water Jug):** Goal = (2, _) or (_, 2) — 2 litres in any jug

---

### 5. Actions
**Actions** are the operations available to the agent in a given state. Given a state `s`, `ACTIONS(s)` returns the set of applicable actions.

- **Example (Route Finding):** From Arad → {Go to Zerind, Go to Sibiu, Go to Timisoara}
- **Example (Water Jug):** {Fill Jug1, Fill Jug2, Empty Jug1, Empty Jug2, Pour Jug1→Jug2, Pour Jug2→Jug1}

---

### 6. Applicable Actions
**Applicable actions** are the subset of actions that can legally be applied in a given state.

- **Example (Water Jug, state (4, 3)):** Cannot Fill Jug1 (already full), Cannot Fill Jug2 (already full)  
  → Applicable: {Empty Jug1, Empty Jug2, Pour Jug1→Jug2, Pour Jug2→Jug1}

---

### 7. Transition Model
The **transition model** (also called **successor function**) defines the result of applying action `a` in state `s`:

```
RESULT(s, a) = s'
```

- Describes how the world changes due to actions.
- **Example (Water Jug, state (0, 0)):**
  - RESULT((0,0), FillJug1) = (4, 0)
  - RESULT((0,0), FillJug2) = (0, 3)

---

### 8. Action Cost Function
The **action cost function** assigns a numeric cost to each action:

```
COST(s, a, s') → ℝ (real number ≥ 0)
```

- Used to find **optimal** solutions.
- **Example (Route Finding):** Cost = road distance in km between cities
- **Example (8-Puzzle):** Cost = 1 per move (minimise total moves)
- **Example (Water Jug):** Cost = 1 per action (minimise steps)

---

### 9. Path
A **path** is a **sequence of states and actions** from initial to current state:

```
Path = [s₀, a₁, s₁, a₂, s₂, ..., aₙ, sₙ]
```

- **Path cost** = sum of action costs along the path.
- A **solution** is a path from `s₀` to a goal state.
- An **optimal solution** is the minimum-cost solution.

---

### 10. Optimal Solution
An **optimal solution** is the path from initial state to goal with the **lowest total path cost** among all solutions.

- BFS gives optimal solution only for **uniform cost** (all edge costs equal).
- **A\*** gives optimal solution with an admissible heuristic.
- **UCS (Uniform Cost Search)** gives optimal solution for variable costs.

---

### 11. Graph Representation of State Space

The state space is represented as a **directed graph** (or tree for search):

```
Nodes     → States
Edges     → Actions (transitions between states)
Edge Weights → Action Costs
```

**Example — Romania Route Finding:**
```
    Arad ──75── Zerind
      |             |
     118           71
      |             |
   Sibiu         Oradea
      |
     140
      |
   Fagaras ──211── Bucharest ← GOAL
```

**Example — Water Jug (4L, 3L) State Space (partial):**
```
(0,0) ──FillJ1──► (4,0) ──PourJ1→J2──► (1,3) ──EmptyJ2──► (1,0)
  |                                                              |
 FillJ2                                                      PourJ1→J2
  |                                                              |
(0,3) ──PourJ2→J1──► (3,0) ──PourJ1→J2──► (0,3)          (1,0) → ...
                                                          GOAL: (2,_)
```

---

## Problem Formulation for Classic Problems

### Tic Tac Toe
| Element | Definition |
|---|---|
| State | 3×3 board configuration |
| Initial State | Empty board |
| Actions | Place X or O in any empty cell |
| Transition Model | Board after placing symbol |
| Goal State | Three in a row / column / diagonal, or full board (draw) |
| Cost | Number of moves |

### Missionaries and Cannibals
| Element | Definition |
|---|---|
| State | (M_left, C_left, boat_side): missionaries and cannibals on left bank |
| Initial State | (3, 3, Left) |
| Goal State | (0, 0, Right) |
| Actions | Move 1 or 2 people across river |
| Constraint | Cannibals must never outnumber missionaries on either side |
