from time import time
t1 = time()
import re
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 07 2026.txt"
# FILE_NAME = "Day 07 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

class EmergencyShovel:
    def __init__(self, lines: list[str]) -> None:
        self.lines = {id: l for id, l in enumerate(lines)}
        self.maxId = max(self.lines.keys())
        self.locations: dict[str, tuple[int, int]] = {}

    def addLocations(self, t1: tuple[int, int], t2: tuple[int, int]) -> tuple[int, int]:
        return (t1[0]+t2[0], t1[1] + t2[1])

    def interpolate(self, t1: tuple[int, int], t2: tuple[int, int]) -> tuple[int, int]:
        x1, y1 = t1
        x2, y2 = t2
        return ((x1+x2)//2, (y1+y2)//2)

    def parseLine(self, line: str) -> bool:
        if "is at" in line:
            pattern = r"^(\w+).*?(\d+),(\d+)"
            match = re.search(pattern, line)
            if match:
                word, x, y = match.groups()
                self.locations[word] = (int(x), int(y))
                return True
            else:
                raise ValueError(f"{line} did not match {pattern}")
        elif "from" in line:
            pattern = r"^(\w+).*?([+-]?\d+),([+-]?\d+).*?\b(\w+)$"
            match = re.search(pattern, line)
            if match:
                word1, x, y, word2 = match.groups()
                if word2 in self.locations.keys():
                    self.locations[word1] = self.addLocations(self.locations[word2], (int(x), int(y)))
                    return True
                return False
            else:
                raise ValueError(f"{line} did not match {pattern}")
        elif "between" in line:
            pattern = r"^(\w+) is between (\w+) and (\w+)$"
            match = re.search(pattern, line)
            if match:
                word1, word2, word3 = match.groups()
                if word2 in self.locations.keys() and word3 in self.locations.keys():
                    self.locations[word1] = self.interpolate(self.locations[word2], self.locations[word3])
                    return True
                return False
            else:
                raise ValueError(f"{line} did not match {pattern}")
        else:
            raise ValueError(f"{line} is not a valid line")

    def solve(self) -> tuple[int, int]:
        usedIds = set()
        currId = 0
        while "SHOVEL" not in self.locations.keys():
            if currId not in usedIds:
                if self.parseLine(self.lines[currId]): usedIds.add(currId)

            currId = (currId + 1) % (self.maxId + 1)

        return self.locations["SHOVEL"]

emergencyShovel = EmergencyShovel(data)
print(emergencyShovel.solve())

print(f"Time Taken: {time()-t1:.3f}s")