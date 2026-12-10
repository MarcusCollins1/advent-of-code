from time import time
t1 = time()
from collections import deque
from math import prod
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 10 2026.txt"
# FILE_NAME = "Day 10 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [[list(y.strip()) for y in x.splitlines()] for x in file.read().split("\n\n")]
file.close()

class Region:
    def __init__(self, grid: list[list[str]]) -> None:
        self.grid = grid
        self.WIDTH = len(self.grid[0])

        self.robots = self.getRobots()
        self.shelters = self.getShelters()
        self.walls = self.getWalls()
        self.transitions = self.getTransitions()

    def encode(self, x: int, y: int) -> int:
        return y * self.WIDTH + x
    def decode(self, p: int) -> tuple[int, int]:
        return (p%self.WIDTH, p//self.WIDTH)

    def getRobots(self) -> tuple[int, ...]:
        robots: list[int] = []
        for y, line in enumerate(self.grid):
            for x, cell in enumerate(line):
                if cell == "@": robots.append(self.encode(x, y))
        return tuple(robots)

    def getShelters(self) -> set[int]:
        shelters: set[int] = set()
        for y, line in enumerate(self.grid):
            for x, cell in enumerate(line):
                if cell == "S": shelters.add(self.encode(x, y))
        return shelters

    def getWalls(self) -> set[int]:
        walls: set[int] = set()
        for y, line in enumerate(self.grid):
            for x, cell in enumerate(line):
                if cell == "#": walls.add(self.encode(x, y))
        return walls

    def getTransitions(self) -> dict[int, dict[int, int]]:
        transitions: dict[int, dict[int, int]] = dict()
        for y, line in enumerate(self.grid):
            for x, cell in enumerate(line):
                if self.encode(x, y) in self.walls: continue
                transitions[self.encode(x, y)] = {
                    0: self.encode(x, y) if self.encode(x, y+1) in self.walls else self.encode(x, y+1),
                    1: self.encode(x, y) if self.encode(x, y-1) in self.walls else self.encode(x, y-1),
                    2: self.encode(x+1, y) if self.encode(x+1, y) not in self.walls else self.encode(x, y),
                    3: self.encode(x-1, y) if self.encode(x-1, y) not in self.walls else self.encode(x, y)
                }
        return transitions
    
    def search(self) -> int:
        start = frozenset(self.robots)
        queue: deque[frozenset[int]] = deque([start])
        visited: set[frozenset[int]] = {start}
        numSteps = 0
        while queue:
            for _ in range(len(queue)):
                currRobots = queue.popleft()
                
                for direction in range(4):
                    # Copy and move
                    rs = frozenset(self.transitions[r][direction] for r in currRobots)
                    # Check if visited
                    if rs in visited: continue
                    visited.add(rs)
                    # Check if solved
                    if  rs <= self.shelters: return numSteps+1
                    # Add to queue
                    queue.append(rs)
            numSteps += 1

        raise RuntimeError("Could not find solution")

    def search1(self) -> int:
        start = sum(1 << r for r in self.robots)
        shelterMask = sum(1 << s for s in self.shelters)
        moves = [[0] * (len(self.grid) * self.WIDTH) for _ in range(4)]

        for p, directions in self.transitions.items():
            for d, destination in directions.items():
                moves[d][p] = 1 << destination

        queue = deque([start])
        visited = {start}

        numSteps = 0

        while queue:
            for _ in range(len(queue)):
                state = queue.popleft()
                for d in range(4):
                    rs = 0
                    remaining = state
                    while remaining:
                        bit = remaining & -remaining
                        remaining ^= bit

                        pos = bit.bit_length() - 1
                        rs |= moves[d][pos]

                    if rs in visited: continue
                    visited.add(rs)

                    if rs & ~shelterMask == 0: return numSteps + 1

                    queue.append(rs)
            numSteps += 1
        raise RuntimeError("Could not find solution")

class Solver:
    def __init__(self, regions: list[list[list[str]]]) -> None:
        self.regions = [Region(grid) for grid in regions]

    def solve(self) -> int:
        steps = []
        for i, r in enumerate(self.regions):
            t = time()
            step = r.search1()
            print(f"{i} | {step} |Time taken: {time()-t:.2f}s | Total time taken: {time()-t1:.2f}s")
            steps.append(step)
        return prod(steps)

solver = Solver(data)
print(solver.solve())

print(f"Time Taken: {time()-t1:.3f}s")