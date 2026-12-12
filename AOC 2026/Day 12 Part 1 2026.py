from time import time
t1 = time()
import re
from collections import deque, defaultdict
from heapq import heappop, heappush
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 12 2026.txt"
# FILE_NAME = "Day 12 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [[y.strip() for y in x.strip().splitlines()] for x in file.read().split("\n\n")]
file.close()

class Room:
    def __init__(self, recursive: list[list[str]], mundane: list[list[str]]) -> None:
        self.recursive = recursive
        self.mundane = mundane

class Solver:
    def __init__(self, data: list[list[str]]) -> None:
        self.rooms: dict[str, Room] = self.parseRooms(data)
        # {numRecursive: {roomName: (shortestDistances)}}
        # (LU, LD, DR, RU, UD, LR)
        self.shortestAcross: defaultdict[int, dict[str, tuple[int, int, int, int, int, int]]] = defaultdict(dict)

        self.UP = (0, -1)
        self.DOWN = (0, 1)
        self.LEFT = (-1, 0)
        self.RIGHT = (1, 0)
        self.DIRS: list[tuple[int, int]] = [self.UP, self.DOWN, self.LEFT, self.RIGHT]

        self.INDEX_FROM_MOVE = {
            (self.LEFT, self.UP): 0,
            (self.UP, self.LEFT): 0,
            (self.LEFT, self.DOWN): 1,
            (self.DOWN, self.LEFT): 1,
            (self.DOWN, self.RIGHT): 2,
            (self.RIGHT, self.DOWN): 2,
            (self.RIGHT, self.UP): 3,
            (self.UP, self.RIGHT): 3,
            (self.UP, self.DOWN): 4,
            (self.DOWN, self.UP): 4,
            (self.LEFT, self.RIGHT): 5,
            (self.RIGHT, self.LEFT): 5
        }

    def parseRooms(self, data: list[list[str]]) -> dict[str, Room]:
        rooms: dict[str, Room] = dict()

        for start in range(0, len(data), 3):
            match = re.match(r"Room \"(.)\":", data[start][0])
            if match:
                roomName = match.groups()[0]
                recursive = [list(x) for x in data[start+1]]
                mundane = [list(x) for x in data[start+2]]
                rooms[roomName] = Room(recursive, mundane)
            else:
                raise ValueError(f"No match: {data[start][0]}")

        return rooms

    def addPos(self, p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
        return (p1[0]+p2[0], p1[1]+p2[1])

    def mulPos(self, p: tuple[int, int], n: int) -> tuple[int, int]:
        return (p[0]*n, p[1]*n)

    def outOfRange(self, p: tuple[int, int], width: int, height: int) -> bool:
        return not ((0 <= p[0] < width) and (0 <= p[1] < height))

    def search(self, start: tuple[int, int], end: tuple[int, int], grid: list[list[str]]) -> int | None:
        height = len(grid)
        width = len(grid[0])
        queue: deque[tuple[tuple[int, int], int]] = deque([(start, 0)])
        visited: set[tuple[int, int]] = {start}
        while queue:
            currPos, steps = queue.popleft()
            for d in self.DIRS:
                newPos = self.addPos(currPos, d)
                if newPos in visited or self.outOfRange(newPos, width, height) or grid[newPos[1]][newPos[0]] == "#": continue
                if newPos == end: return steps+2
                visited.add(newPos)
                queue.append((newPos, steps+1))
        
    def search1(self, start, end, grid, numRecursive, entrance, exitDir):
        height = len(grid)
        width = len(grid[0])

        queue = [(0, start, entrance)]
        best = {(start, entrance): 0}

        answer = float("inf")

        while queue:
            steps, currPos, entryDir = heappop(queue)
            if steps != best[(currPos, entryDir)]: continue
            if steps >= answer: break

            room = grid[currPos[1]][currPos[0]]

            if room == "#": continue

            distances = self.shortestDistances(numRecursive - 1, room)

            if currPos == end and entryDir != exitDir:
                index = self.INDEX_FROM_MOVE[(entryDir, exitDir)]
                distance = distances[index]
                if distance is not None: answer = min(answer, steps + distance)

            for d in self.DIRS:
                if d == entryDir: continue

                newPos = self.addPos(currPos, d)

                if self.outOfRange(newPos, width, height): continue

                if grid[newPos[1]][newPos[0]] == "#": continue

                index = self.INDEX_FROM_MOVE[(entryDir, d)]
                distance = distances[index]

                if distance is None: continue

                newSteps = steps + distance
                newEntry = self.mulPos(d, -1)
                state = (newPos, newEntry)

                if newSteps < best.get(state, float("inf")):
                    best[state] = newSteps

                    heappush(queue, (newSteps, newPos, newEntry) )

        return answer if answer != float("inf") else None

    def buildInitialShortestPath(self) -> None:
        for roomName, room in self.rooms.items():
            distances = []
            grid = room.mundane
            height = len(grid)
            width = len(grid[0])
            up = (width//2, 0)
            down = (width//2, height-1)
            left = (0, height//2)
            right = (width-1, height//2)
            # Left -> Up
            distances.append(self.search(left, up, grid))
            # Left -> Down
            distances.append(self.search(left, down, grid))
            # Down -> Right
            distances.append(self.search(down, right, grid))
            # Right -> Up
            distances.append(self.search(right, up, grid))
            # Up -> Down
            distances.append(self.search(up, down, grid))
            # Left -> Right
            distances.append(self.search(left, right, grid))

            self.shortestAcross[0][roomName] = tuple(distances)

    def shortestDistances(self, recursionDepth: int, room: str) -> tuple[int, int, int, int, int, int]:
        if recursionDepth < 0: raise ValueError(f"Recursion depth must be >= 0. {recursionDepth}")
        if not room in self.rooms.keys(): raise ValueError(f"Room does not exist: {room}")
        if recursionDepth in self.shortestAcross and room in self.shortestAcross[recursionDepth]:
            return self.shortestAcross[recursionDepth][room]

        distances = []
        grid = self.rooms[room].recursive
        height = len(grid)
        width = len(grid[0])
        up = (width//2, 0)
        down = (width//2, height-1)
        left = (0, height//2)
        right = (width-1, height//2)

        # Left -> Up
        distances.append(self.search1(left, up, grid, recursionDepth, self.LEFT, self.UP))
        # Left -> Down
        distances.append(self.search1(left, down, grid, recursionDepth, self.LEFT, self.DOWN))
        # Down -> Right
        distances.append(self.search1(down, right, grid, recursionDepth, self.DOWN, self.RIGHT))
        # Right -> Up
        distances.append(self.search1(right, up, grid, recursionDepth, self.RIGHT, self.UP))
        # Up -> Down
        distances.append(self.search1(up, down, grid, recursionDepth, self.UP, self.DOWN))
        # Left -> Right
        distances.append(self.search1(left, right, grid, recursionDepth, self.LEFT, self.RIGHT))

        self.shortestAcross[recursionDepth][room] = tuple(distances)
        return tuple(distances)

    def solve(self, recursiveDepth: int, room: str) -> int:
        self.buildInitialShortestPath()
        return self.shortestDistances(recursiveDepth, room)[5]-1

solver = Solver(data)
print(solver.solve(9, "T"))

print(f"Time Taken: {time()-t1:.3f}s")