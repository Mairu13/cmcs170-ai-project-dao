# Task Log - CMSC 170 AI Project

**Project:** 2D Game Map Pathfinding (Dragon Age: Origins Benchmarks)  
**Course & Section:** CMSC 170 - EF-3L 
**Group Name:** DAO's Solo Queue 
**Member:** John Miles Ramos

---

## Milestone 1: Proposal and Setup
- **Completed By:** John Miles Ramos
- **What Was Done:**
  - Created the public GitHub repository (`cmsc170-ai-project`).
  - Set up the repository directory structure (`code/`, `data/`, `results/`, `images/`) along with initial `README.md`, `TASK_LOG.md`, and `.gitignore`.
  - Selected the MovingAI Dragon Age: Origins (`dao`) 2D pathfinding collection and downloaded three maps with distinct layouts (`den009d`, `lak303d`, and `ost000a`) and their `.map.scen` files.
  - Defined the three search methods to implement from scratch of Breadth-First Search (BFS), Depth-First Search (DFS), and A* Search—under 4-directional unit-cost movement rules.
- **Problems Encountered:**
  - Completing a 4-member project solo so I scoped the dataset to 3 representative maps and 300 sampled scenarios (100 per map) and planned to adapt my existing Lab 01 8-puzzle search code to keep the workload manageable.
  - Choosing the game maps to compare.
- **Plan for Milestone 2:**
  - Write `code/loader.py` to parse `.map` and `.map.scen` files.
  - Refactor `ramos_exer01.py` into `code/astar.py` and `code/bfs.py` for 2D grid coordinates.
  - Implement evaluation metrics (`code/metrics.py`) and verify initial shortest-path results on `den009d.map`.

  ---

  ## Milestone 2: Data Preparation and Initial Implementation
- **Completed By:** John Miles Ramos
- **What Was Done:**
  - Implemented `.map` parser, 4-directional neighbor generator, `.map.scen` loader, and deterministic scenario sampler (`seed=42`, 100 scenarios per map) in `code/loader.py`.
  - Implemented from-scratch evaluation metrics (Optimality Ratio relative to BFS, Nodes Expanded, Execution Time in ms, and Success Rate) in `code/metrics.py`.
  - Refactored Lab 01 8-puzzle into `code/astar.py` using `heapq` and Manhattan distance, and implemented graph-search BFS in `code/bfs.py`.
  - Verified zero path-length mismatches between BFS and A* on `den009d` and generated initial benchmark outputs (`results/m2_initial_results.csv`, `results/m2_initial_summary.json`).
- **Problems Encountered:**
  - MovingAI `.scen` files list `(x, y)` coordinates (column first, row second) and 8-directional octile optimal lengths; converted coordinates to `(row, col)` tuples in `loader.py` and used BFS path length as ground truth for 4-directional unit-cost steps.
- **Plan for Milestone 3:**
  - Implement Depth-First Search (`code/dfs.py`), run the full three methods comparison across all 300 scenarios, and generate comparison bar charts and 2D exploration heatmaps in `code/plots.py`.