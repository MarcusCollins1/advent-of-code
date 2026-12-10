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

class Robot:
    def __init__(self, x: int, y: int) -> None:
        self.x, self.y = x, y

    def search(self, grid: list[list[str]]) -> int:
        queue: deque[tuple[tuple[int, int], int]] = deque()
        queue.append(((self.x, self.y), 0))
        visited: set[tuple[int, int]] = set()
        visited.add((self.x, self.y))
        while queue:
            (x, y), numSteps = queue.popleft()
            for direction in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = x+direction[0], y+direction[1]
                cell = grid[ny][nx]
                if cell == "S": return numSteps+1
                elif (nx, ny) not in visited and cell == ".":
                    visited.add((nx, ny))
                    queue.append(((nx, ny), numSteps+1))
        raise RuntimeError("Could not find shelter")



class Region:
    def __init__(self, grid: list[list[str]]) -> None:
        self.grid = grid
        self.robots = self.getRobots()

    def getRobots(self) -> list[Robot]:
        robots: list[Robot] = []
        for y, line in enumerate(self.grid):
            for x, cell in enumerate(line):
                if cell == "@": robots.append(Robot(x, y))
        return robots

    def search(self) -> int:
        return sum(robot.search(self.grid) for robot in self.robots)

class Solver:
    def __init__(self, regions: list[list[list[str]]]) -> None:
        self.regions = [Region(grid) for grid in regions]

    def solve(self) -> int:
        return prod(r.search() for r in self.regions)

solver = Solver(data)
print(solver.solve())

print(f"Time Taken: {time()-t1:.3f}s")