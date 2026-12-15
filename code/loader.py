# John Miles Ramos
# CMSC 170 - EF-3L
# Grid Pathfinding on MovingAI Dragon Age: Origins (dao) maps
# 
# reads .map and .scen files, samples scenarios, gives neighbors
#
# REFERENCES:
# https://www.movingai.com/benchmarks/formats.html (map and scen formats)
# Lab 01 handouts and ramos_exer01.py (puzzle_action, adapted into neighbors)

import csv
import random
import sys

WALKABLE = {'.', 'G'}

# Up, Down, Left, Right
# (DFS results depend on this order, so all methods share it)
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# read a .map file, return the grid as a list of strings
def load_map(path):
    with open(path, "r") as f:
        lines = [line.rstrip("\r\n") for line in f]

    # header is: type, height, width, then a line that says "map"
    height = int(lines[1].split()[1])
    width = int(lines[2].split()[1])

    start = 0
    for i, line in enumerate(lines):
        if line.strip() == "map":
            start = i + 1
            break

    grid = lines[start:start + height]
    if len(grid) != height or any(len(row) != width for row in grid):
        raise ValueError("Map size does not match its header: " + path)
    return grid


# True if cell (row, col) is inside the grid and not blocked
def is_walkable(grid, cell):
    r, c = cell
    return 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] in WALKABLE


# all walkable cells one step Up, Down, Left or Right of cell
def neighbors(grid, cell):
    r, c = cell
    result = []
    for dr, dc in MOVES:
        nxt = (r + dr, c + dc)
        if is_walkable(grid, nxt):
            result.append(nxt)
    return result


# read a .scen file
# each scenario is (scen_id, bucket, start, goal, octile_len)
# the file stores x (column) first and y (row) second, so start = (y, x)
# octile_len is the 8-direction optimal length. It is NOT used as ground truth
# because this project uses 4-direction moves. BFS gives the true optimal.
def load_scenarios(path):
    scenarios = []
    with open(path, "r") as f:
        lines = f.read().splitlines()

    for i, line in enumerate(lines):
        parts = line.split()
        if len(parts) < 9:
            continue  # skips the "version 1" line and blanks
        bucket = int(parts[0])
        sx, sy = int(parts[4]), int(parts[5])
        gx, gy = int(parts[6]), int(parts[7])
        octile_len = float(parts[8])
        scenarios.append((i, bucket, (sy, sx), (gy, gx), octile_len))
    return scenarios


# keep usable scenarios (start and goal walkable, start != goal),
# then draw n of them with a fixed seed so the run can be repeated
def sample_scenarios(grid, scenarios, n=100, seed=42):
    usable = []
    for s in scenarios:
        start, goal = s[2], s[3]
        if start != goal and is_walkable(grid, start) and is_walkable(grid, goal):
            usable.append(s)

    random.seed(seed)
    if len(usable) <= n:
        return usable
    return sorted(random.sample(usable, n))


# save the sampled scenarios so the exact set is stored in the repo
def save_sample(path, map_name, sample):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["map", "scen_id", "bucket", "start_row", "start_col",
                         "goal_row", "goal_col", "octile_len"])
        for scen_id, bucket, start, goal, octile_len in sample:
            writer.writerow([map_name, scen_id, bucket, start[0], start[1],
                             goal[0], goal[1], octile_len])


# python code/loader.py data/den009d.map data/den009d.map.scen
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python loader.py <map file> <scen file>")
    else:
        grid = load_map(sys.argv[1])
        scens = load_scenarios(sys.argv[2])
        sample = sample_scenarios(grid, scens)
        print("Map size:", len(grid), "rows x", len(grid[0]), "cols")
        print("Scenarios in file:", len(scens), "| sampled:", len(sample))
        if sample:
            print("First sampled scenario:", sample[0])