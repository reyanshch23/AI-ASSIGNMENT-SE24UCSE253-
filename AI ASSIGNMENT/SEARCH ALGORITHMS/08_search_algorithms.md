# Q8. Search Algorithms — Uninformed vs Informed Search

## What are Search Algorithms?

Search algorithms systematically **explore the state space** to find a path from initial state to goal state.

---

## Uninformed (Blind) Search vs Informed Search

| Feature | Uninformed Search | Informed Search |
|---|---|---|
| **Also called** | Blind search | Heuristic search |
| **Uses heuristic?** | ❌ No | ✅ Yes |
| **Knowledge used** | Problem definition only | Problem-specific knowledge (h(n)) |
| **Efficiency** | Generally slower | Generally faster |
| **Optimality** | Depends on algorithm | Depends on heuristic quality |
| **Examples** | BFS, DFS, UCS, IDS, BDFS | A*, Greedy Best-First, IDA*, RBFS |

---

## Uninformed Search Algorithms

### 1. Breadth-First Search (BFS)
- Explores level by level (shallowest nodes first)
- **Queue:** FIFO
- **Complete:** ✅ Yes (if branching factor b is finite)
- **Optimal:** ✅ Yes (for unit costs)
- **Time:** O(b^d) — b=branching factor, d=depth of shallowest goal
- **Space:** O(b^d)

### Pseudocode:
```
function BFS(problem):
    node = Node(problem.initial_state)
    if GOAL-TEST(node.state): return SOLUTION(node)
    
    frontier = Queue()       ← FIFO Queue
    frontier.enqueue(node)
    explored = empty set
    
    while frontier is not empty:
        node = frontier.dequeue()
        explored.add(node.state)
        
        for each action in ACTIONS(node.state):
            child = CHILD-NODE(problem, node, action)
            if child.state not in explored and not in frontier:
                if GOAL-TEST(child.state): return SOLUTION(child)
                frontier.enqueue(child)
    
    return FAILURE
```

---

### 2. Depth-First Search (DFS)
- Explores deepest node first
- **Queue:** LIFO (Stack)
- **Complete:** ❌ No (may get lost in infinite depth)
- **Optimal:** ❌ No
- **Time:** O(b^m) — m = max depth
- **Space:** O(b*m) — linear space!

### Pseudocode:
```
function DFS(problem):
    node = Node(problem.initial_state)
    
    frontier = Stack()       ← LIFO Stack
    frontier.push(node)
    explored = empty set
    
    while frontier is not empty:
        node = frontier.pop()
        if GOAL-TEST(node.state): return SOLUTION(node)
        explored.add(node.state)
        
        for each action in ACTIONS(node.state):
            child = CHILD-NODE(problem, node, action)
            if child.state not in explored and not in frontier:
                frontier.push(child)
    
    return FAILURE
```

---

### 3. Uniform Cost Search (UCS)
- Explores minimum-cost path first
- **Queue:** Priority Queue (by path cost g(n))
- **Complete:** ✅ Yes
- **Optimal:** ✅ Yes

---

### 4. Iterative Deepening DFS (IDS / IDDFS)
- Combines BFS completeness + DFS space efficiency
- Runs DFS with increasing depth limits (0, 1, 2, ...)
- **Complete:** ✅ Yes
- **Optimal:** ✅ Yes (unit costs)
- **Space:** O(b*d) — like DFS

---

### 5. Bidirectional BFS
- Searches simultaneously from start and goal
- Stops when frontiers meet
- **Time/Space:** O(b^(d/2)) — much better than regular BFS

---

## Informed Search Algorithms

### Heuristic Function h(n)
- **h(n)** = estimated cost from node n to goal
- Must be **admissible**: h(n) ≤ actual cost (never overestimates)
- Must be **consistent**: h(n) ≤ c(n,a,n') + h(n')

---

### 1. Greedy Best-First Search
- Expands node with smallest h(n)
- **Not optimal**, but fast
- Queue: Priority Queue (by h(n))

---

### 2. A* Search
- Expands node with smallest f(n) = g(n) + h(n)
  - g(n) = actual cost from start to n
  - h(n) = estimated cost from n to goal
- **Complete:** ✅ Yes
- **Optimal:** ✅ Yes (with admissible heuristic)
- **Most widely used** informed search algorithm

### A* Pseudocode:
```
function A_STAR(problem, h):
    node = Node(problem.initial_state, path_cost=0)
    frontier = PriorityQueue(key = g + h)
    frontier.insert(node)
    explored = {}
    
    while frontier is not empty:
        node = frontier.pop()            ← lowest f(n)
        if GOAL-TEST(node.state): return SOLUTION(node)
        explored.add(node.state)
        
        for action in ACTIONS(node.state):
            child = CHILD-NODE(problem, node, action)
            if child.state not in explored:
                frontier.insert(child)   ← or update if already in frontier
    
    return FAILURE
```

---

## Queues Used in Search Algorithms

| Algorithm | Data Structure | Order |
|---|---|---|
| BFS | FIFO Queue | First In, First Out |
| DFS | LIFO Stack | Last In, First Out |
| UCS | Priority Queue | By path cost g(n) |
| A* | Priority Queue | By f(n) = g(n) + h(n) |
| Greedy Best-First | Priority Queue | By heuristic h(n) |
| IDS | Stack (recursive) | LIFO per depth limit |

---

## Performance Measures

| Measure | Definition |
|---|---|
| **Completeness** | Will it always find a solution if one exists? |
| **Optimality** | Does it find the least-cost (best) solution? |
| **Time Complexity** | How many nodes are generated/expanded? |
| **Space Complexity** | How many nodes are stored in memory? |

### Performance Comparison Table

| Algorithm | Complete | Optimal | Time | Space |
|---|---|---|---|---|
| BFS | ✅ | ✅ (unit cost) | O(b^d) | O(b^d) |
| DFS | ❌ | ❌ | O(b^m) | O(bm) |
| UCS | ✅ | ✅ | O(b^(1+C*/ε)) | O(b^(1+C*/ε)) |
| IDS | ✅ | ✅ (unit) | O(b^d) | O(bd) |
| Greedy | ❌ | ❌ | O(b^m) | O(b^m) |
| A* | ✅ | ✅ | Exponential | Exponential |

*b=branching factor, d=solution depth, m=max depth, C*=optimal cost, ε=min edge cost*
