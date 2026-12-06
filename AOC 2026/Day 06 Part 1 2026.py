from time import time
t1 = time()
from collections import defaultdict, deque
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 06 2026.txt"
# FILE_NAME = "Day 06 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

connections = defaultdict(list)

for line in data:
    light1, lights = line.split("-")
    lights = lights.split(",")

    connections[light1] += lights
    for l in lights: connections[l].append(light1)

edges = [k for k, v in connections.items() if len(v) == 3]
centres = [k for k, v in connections.items() if len(v) == 4]

def distanceToEdge(id: int, edges: list[int], connections: dict[int, list[int]]) -> int:
    queue: deque[tuple[int, int]] = deque()
    queue.append((id, 0))
    visited = set()
    while queue:
        location, steps = queue.popleft()
        if location in edges: return steps

        for con in connections[location]:
            if con in visited: continue
            visited.add(con)
            queue.append((con, steps+1))
    raise RuntimeError("Could not find answer")

print(max(centres, key=lambda x: distanceToEdge(x, edges, connections)))

print(f"Time Taken: {time()-t1:.3f}s")