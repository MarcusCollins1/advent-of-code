from time import time
t1 = time()
from collections import defaultdict, deque
from itertools import product
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 06 2026.txt"
# FILE_NAME = "Day 06 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

class Lights:
    def __init__(self, connectionsData: list[str]) -> None:
        self.connections: dict[int, list[int]] = self.parseData(connectionsData)

        self.corners = [k for k, v in self.connections.items() if len(v) == 2]
        self.edges = [k for k, v in self.connections.items() if len(v) == 2]
        self.centres = [k for k, v in self.connections.items() if len(v) == 2]

        self.topLeft = self.corners[0]
        self.topRight = min((c for c in self.corners if c != self.topLeft), key=lambda c: self.shortestDistanceToAll(self.topLeft, self.corners)[c])
        self.n = self.shortestDistance(self.topLeft, self.topRight) + 1

    def parseData(self, connectionsData: list[str]) -> dict[int, list[int]]:
        connections = defaultdict(list)
        for line in connectionsData:
            l1, ls = line.split("-")
            l1 = int(l1)
            ls = [int(l) for l in ls.split(",")]

            connections[l1] += ls
            for l in ls: connections[l].append(l1)
        return connections

    def shortestDistance(self, start: int, end: int) -> int:
        queue: deque[tuple[int, int]] = deque()
        queue.append((start, 0))
        visited = set()
        visited.add(start)
        while queue:
            location, steps = queue.popleft()
            if location == end: return steps
            for con in self.connections[location]:
                if con in visited: continue
                visited.add(con)
                queue.append((con, steps+1))
        raise RuntimeError("Cannot find answer")

    def shortestDistanceToAll(self, start: int, ends: list[int]) -> dict[int, int]:
        return {end: self.shortestDistance(start, end) for end in ends}

    def locationRelativeToTopLeft(self, id: int) -> tuple[int, int]:
        dA = self.shortestDistance(self.topLeft, id)
        dB = self.shortestDistance(self.topRight, id)

        x = (dA - dB + self.n - 1) // 2
        y = (dA + dB - self.n + 1) // 2

        return (x, y)

    def transform(self, location: tuple[int, int], swap: bool, sx: int, sy: int) -> tuple[int, int]:
        x, y = location

        if swap:
            x, y = y, x

        return (x*sx, y*sy)


locations: dict[int, tuple[int, int]] = {}
locations[1] = (47, 30)
locations[2] = (29, 59)
locations[3] = (56, 35)
TARGET = 2026

# Test
# locations[1] = (11, 20)
# locations[2] = (10, 22)
# locations[3] = (12, 20)
# TARGET = 7

lights = Lights(data)

relativeLocations = {i: lights.locationRelativeToTopLeft(i) for i in locations}

for swap, sx, sy in product([False, True], [1, -1], [1, -1]):
    l1 = lights.transform(relativeLocations[1], swap, sx, sy)
    dx = locations[1][0] - l1[0]
    dy = locations[1][1] - l1[1]

    l2 = lights.transform(relativeLocations[2], swap, sx, sy)
    l2 = (l2[0] + dx, l2[1] + dy)
    l3 = lights.transform(relativeLocations[3], swap, sx, sy)
    l3 = (l3[0] + dx, l3[1] + dy)

    if l2 == locations[2] and l3 == locations[3]:
        lTarget = lights.transform(lights.locationRelativeToTopLeft(TARGET), swap, sx, sy)
        lTarget = (lTarget[0] + dx, lTarget[1] + dy)
        print(lTarget)
        


print(f"Time Taken: {time()-t1:.3f}s")