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
    def fromConnections(cls, con1: tuple[int, int], con2: tuple[int, int]):
        cons = (con1, con2)
        UP, DOWN, RIGHT, LEFT = (0, -1), (0, 1), (1, 0), (-1, 0)
        if UP in cons and DOWN in cons: return cls("|")
        elif LEFT in cons and RIGHT in cons: return cls("-")
        elif DOWN in cons and RIGHT in cons: return cls("F")
        elif DOWN in cons and LEFT in cons: return cls("7")
        elif UP in cons and RIGHT in cons: return cls("L")
        elif UP in cons and LEFT in cons: return cls("J")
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

        self.forbidden = set()
        self.totalTraces = self.WIDTH * self.HEIGHT - sum(isinstance(t, Block) for t in self.traces.values())

        self.UP = (0, -1)
        self.DOWN = (0, 1)
        self.RIGHT = (1, 0)
        self.LEFT = (-1, 0)
        self.DIRS = (self.UP, self.DOWN, self.LEFT, self.RIGHT)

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
        possibleDirs = []

        for dx, dy in self.DIRS:
            nx, ny = x+dx, y+dy

            if not (0 <= nx < self.WIDTH and 0 <= ny < self.HEIGHT): continue

            trace = self.traces.get((nx, ny))
            if isinstance(trace, Block): continue

            edge = frozenset(((x, y), (nx, ny)))
            if edge in self.forbidden: continue

            if isinstance(trace, Trace):
                if (-dx, -dy) in trace.connections:
                    mustDir.append((dx, dy))
                    possibleDirs.append((dx, dy))
            else:
                possibleDirs.append((dx, dy))

        if len(mustDir) > 2 or len(possibleDirs) < 2:
            raise ValueError(f"Invalid connections at {(x, y)}")

        if len(mustDir) == 2:
            self.traces[(x, y)] = Trace.fromConnections(*mustDir)
            return True
        
        if len(possibleDirs) == 2:
            self.traces[(x, y)] = Trace.fromConnections(*possibleDirs)
            return True

        return False

    def preventLoops(self) -> bool:
        graph = {}

        for pos, trace in self.traces.items():
            if not isinstance(trace, Trace): continue

            x, y = pos

            for dx, dy in trace.connections:
                neighbour = (x+dx, y+dy)
                graph.setdefault(pos, set()).add(neighbour)
                graph.setdefault(neighbour, set()).add(pos)

        visited = set()
        hasChanged = False

        for start in graph:
            if start in visited: continue

            component = set()
            stack = [start]

            while stack:
                pos = stack.pop()
                if pos in component: continue
                component.add(pos)
                stack.extend(graph[pos] - component)
            visited.update(component)

            if len(component) == self.totalTraces: continue

            endPoints = [
                pos for pos in component
                if len(graph[pos]) == 1
            ]

            a, b = endPoints

            if abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1:
                edge = frozenset((a, b))
                if edge not in self.forbidden:
                    self.forbidden.add(edge)
                    hasChanged = True
        return hasChanged

    def display(self) -> int:
        count = 0
        for y in range(self.HEIGHT):
            for x in range(self.WIDTH):
                trace = self.traces.get((x, y), None)
                if trace == None: count += 1
                print(trace.letter if type(trace) == Trace else "#" if type(trace) == Block else ".", end="")
            print()
        return count
    
    def solve(self) -> int:

        while True:
            hasChanged = False

            for y in range(self.HEIGHT):
                for x in range(self.WIDTH):
                    if (x, y) in self.traces: continue
                    if self.check(x, y): hasChanged = True

            if self.preventLoops(): hasChanged = True

            if not hasChanged: break

        return self.printTime()


pcb = PCB(data)
print(pcb.solve())
# print(pcb.display())

print(f"Time Taken: {time()-t1:.3f}s")