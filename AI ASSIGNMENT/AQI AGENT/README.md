# AI Assignment 2 — Agents, Environments & Search

**Course:** Artificial Intelligence  
**Submitted by:** [Your Name] | [Roll No]  
**Instructor:** Vijay Rao (VR)

---

## 📁 Repository Structure

```
AI-Assignment2/
├── theory/
│   ├── 01_agents_and_types.md
│   ├── 02_agent_terminology.md
│   ├── 03_rational_agents.md
│   ├── 04_environments.md
│   ├── 05_agent_structure_aqi.md
│   ├── 06_problem_solving_agents.md
│   ├── 07_search_problem_formulation.md
│   └── 08_search_algorithms.md
│
├── programming/
│   ├── aqi_agent/               ← Team Assignment
│   │   ├── aqi_agent.py
│   │   ├── sample_data.csv
│   │   └── README.md
│   ├── search_algorithms/       ← BFS, DFS + variants
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── bfs_dfs_variants.py
│   │   └── README.md
│   └── turing_captcha/
│       ├── design.md
│       └── captcha_demo.py
│
└── problems/
    ├── tic_tac_toe/
    │   └── tic_tac_toe_search.py
    ├── eight_queens/
    │   └── eight_queens.py
    ├── water_jug/
    │   └── water_jug.py
    └── missionaries_cannibals/
        └── missionaries_cannibals.py
```

---

## Theory Answers
All theory answers are in the `/theory` folder as individual markdown files.

## Programming Assignments
All code is in `/programming` and `/problems`. Each file is self-contained and runnable.

### How to Run
```bash
# BFS and DFS
python programming/search_algorithms/bfs.py
python programming/search_algorithms/dfs.py

# AQI Agent (requires sample_data.csv)
python programming/aqi_agent/aqi_agent.py

# Problem examples
python problems/tic_tac_toe/tic_tac_toe_search.py
python problems/water_jug/water_jug.py
python problems/missionaries_cannibals/missionaries_cannibals.py
python problems/eight_queens/eight_queens.py
```

### Requirements
```
python >= 3.8
collections (built-in)
csv (built-in)
```
