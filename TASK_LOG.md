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