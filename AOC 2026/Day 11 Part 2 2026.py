from time import time
t1 = time()

FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 11 2026.txt"
# FILE_NAME = "Day 11 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()


class Computer:
    def __init__(self, code: list[str]) -> None:
        self.code = code

    def clipRange(self, start: int, end: int, test: str, expected: bool) -> tuple[int, int] | None:
        if " > " in test:
            n1, n2 = test.split(" > ")
            if n1 == "acc":
                if expected: start = max(start, int(n2)+1)
                else: end = min(end, int(n2))
            elif n2 == "acc":
                if expected: end = min(end, int(n1)-1)
                else: start = max(start, int(n1))
            else: raise ValueError()

        elif " < " in test:
            n1, n2 = test.split(" < ")
            if n1 == "acc":
                if expected: end = min(end, int(n2)-1)
                else: start = max(start, int(n2))
            elif n2 == "acc":
                if expected: start = max(start, int(n1)+1)
                else: end = min(end, int(n1))
            else: raise ValueError()

        else: raise ValueError(test)

        if start > end: return None
        return start, end

    def getStartValue(self, endNum: int, line: str) -> int:
        if " + " in line:
            n1, n2 = line.split(" + ")
            if n1 == "acc":
                v = int(n2)
            elif n2 == "acc":
                v = int(n1)
            else: raise ValueError()
            return endNum - v

        elif " - " in line:
            n1, n2 = line.split(" - ")
            if n1 == "acc":
                return endNum + int(n2)
            elif n2 == "acc":
                return int(n1) - endNum
            else: raise ValueError()

        else: raise ValueError(f"Invalid line: {line}")

    def getStartRange(self, start: int, end: int, line: str) -> tuple[int, int]:
        sv1 = self.getStartValue(start, line)
        sv2 = self.getStartValue(end, line)
        return min(sv1, sv2), max(sv1, sv2)

    def parseLine(self, line: str, currRanges: set[tuple[int, int]]) -> set[tuple[int, int]]:
        newNums: set[tuple[int, int]] = set()
        line = line.replace("acc = ", "")

        if "if" in line:
            p1, p2 = line.split(" if ")

            for start, end in currRanges:
                # Condition is false
                r1 = self.clipRange(start, end, p2, False)
                if r1 is not None: newNums.add(r1)

                # Condition is true
                sv1, sv2 = self.getStartRange(start, end, p1)
                r2 = self.clipRange(sv1, sv2, p2, True)
                if r2 is not None: newNums.add(r2)

        else:
            for start, end in currRanges:
                newNums.add(self.getStartRange(start, end, line))

        return newNums

    def mergeRanges(self, ranges: set[tuple[int, int]]) -> set[tuple[int, int]]:
        if not ranges: return set()

        sortedRanges = sorted(ranges)
        merged = [sortedRanges[0]]

        for start, end in sortedRanges[1:]:
            prevStart, prevEnd = merged[-1]

            if start <= prevEnd+1:
                merged[-1] = (prevStart, max(prevEnd, end))
            else:
                merged.append((start, end))

        # print(f"Removed {len(ranges)-len(merged)} ranges")
        return set(merged)

    def solve(self, target: int) -> int:
        currRanges: set[tuple[int, int]] = {(target, target)}

        numLines = len(self.code)

        for i, line in enumerate(self.code[::-1]):
            # print(f"Starting line {i+1}/{numLines} with {len(currRanges):,} ranges")
            currRanges = self.mergeRanges(self.parseLine(line, currRanges))

        # print(currRanges)
        return sum(end-start+1 for start, end in currRanges)


computer = Computer(data)
print(computer.solve(2026))

print(f"Time Taken: {time()-t1:.3f}s")