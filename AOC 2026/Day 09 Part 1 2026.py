from time import time
t1 = time()
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 09 2026.txt"
# FILE_NAME = "Day 09 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [list(x.strip()) for x in file.readlines()]
file.close()

class Trace:
    def __init__(self, letter: str) -> None:
        self.letter = letter
        self.UP = (0, -1)
        self.DOWN = (0, 1)
        self.RIGHT = (1, 0)
        self.LEFT = (-1, 0)
        self.connections = (self.UP, self.DOWN) if letter == "|" else (self.LEFT, self.RIGHT) if letter == "-" else (self.DOWN, self.RIGHT) if letter == "F" else (self.DOWN, self.LEFT) if letter == "7" else (self.UP, self.RIGHT) if letter == "L" else (self.UP, self.LEFT)

    @classmethod
    def fromConnections(t, con1: tuple[int, int], con2: tuple[int, int]):
        cons = (con1, con2)
        UP, DOWN, RIGHT, LEFT = (0, -1), (0, 1), (1, 0), (-1, 0)
        if UP in cons and DOWN in cons: return t("|")
        elif LEFT in cons and RIGHT in cons: return t("-")
        elif DOWN in cons and RIGHT in cons: return t("F")
        elif DOWN in cons and LEFT in cons: return t("7")
        elif UP in cons and RIGHT in cons: return t("L")
        elif UP in cons and LEFT in cons: return t("J")
        raise ValueError(f"Invalid, {con1}, {con2}")

class Block:
    def __init__(self) -> None:
        pass

class PCB:
    def __init__(self, grid: list[list[str]]) -> None:
        self.traces: dict[tuple[int, int], Trace|Block] = {}
        self.parse(grid)

        self.HEIGHT = len(grid)
        self.WIDTH = len(grid[0])
        self.UP = (0, -1)
        self.DOWN = (0, 1)
        self.RIGHT = (1, 0)
        self.LEFT = (-1, 0)

        self.PRINT_TIMES = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}

    def parse(self, grid: list[list[str]]) -> None:
        for y, line in enumerate(grid):
            for x, cell in enumerate(line):
                if cell == "#": self.traces[(x, y)] = Block()
                elif cell in "|-F7LJ": self.traces[(x, y)] = Trace(cell)

    def positionFactor(self, pos: tuple[int, int]) -> int:
        x, y = pos
        return 1 + y + 1000*x

    def printTime(self) -> int:
        total = 0
        for pos, trace in self.traces.items():
            if type(trace) == Trace:
                total += self.positionFactor(pos) * self.PRINT_TIMES[trace.letter]
        return total

    def check(self, x: int, y: int) -> bool:
        mustDir = []
        # Up
        if (x, y-1) in self.traces:
            trace = self.traces[(x, y-1)]
            if type(trace) == Trace:
                if self.DOWN in trace.connections: mustDir.append(self.UP)
        # Down
        if (x, y+1) in self.traces:
            trace = self.traces[(x, y+1)]
            if type(trace) == Trace:
                if self.UP in trace.connections: mustDir.append(self.DOWN)
        # Left
        if (x-1, y) in self.traces:
            trace = self.traces[(x-1, y)]
            if type(trace) == Trace:
                if self.RIGHT in trace.connections: mustDir.append(self.LEFT)
        # Right
        if (x+1, y) in self.traces:
            trace = self.traces[(x+1, y)]
            if type(trace) == Trace:
                if self.LEFT in trace.connections: mustDir.append(self.RIGHT)

        if len(mustDir) == 2:
            self.traces[(x, y)] = Trace.fromConnections(mustDir[0], mustDir[1])
            return True
        elif len(mustDir) > 2:
            raise ValueError("Cant have more than 2 connections")

        possibleDirs = []
        # Up
        if y-1 >= 0:
            trace = self.traces.get((x, y-1), None)
            if type(trace) != Block:
                if (type(trace) != Trace) or (type(trace) == Trace and self.DOWN in trace.connections):
                    possibleDirs.append(self.UP)
        # Down
        if y+1 < self.HEIGHT:
            trace = self.traces.get((x, y+1), None)
            if type(trace) != Block:
                if (type(trace) != Trace) or (type(trace) == Trace and self.UP in trace.connections):
                    possibleDirs.append(self.DOWN)
        # Left
        if x-1 >= 0:
            trace = self.traces.get((x-1, y), None)
            if type(trace) != Block:
                if (type(trace) != Trace) or (type(trace) == Trace and self.RIGHT in trace.connections):
                    possibleDirs.append(self.LEFT)
        # Right
        if x+1 < self.WIDTH:
            trace = self.traces.get((x+1, y), None)
            if type(trace) != Block:
                if (type(trace) != Trace) or (type(trace) == Trace and self.LEFT in trace.connections):
                    possibleDirs.append(self.RIGHT)

        if len(possibleDirs) == 2:
            self.traces[(x, y)] = Trace.fromConnections(possibleDirs[0], possibleDirs[1])
            return True
        return False

    def solve(self) -> int:

        while True:
            hasChanged = False

            for y in range(self.HEIGHT):
                for x in range(self.WIDTH):
                    if (x, y) in self.traces: continue
                    if self.check(x, y): hasChanged = True

            if not hasChanged: break

        return self.printTime()


pcb = PCB(data)
print(pcb.solve())

print(f"Time Taken: {time()-t1:.3f}s")