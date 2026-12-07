from time import time
t1 = time()
import re
import sympy # type: ignore
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 07 2026.txt"
# FILE_NAME = "Day 07 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

class EmergencyShovel:
    def __init__(self, lines: list[str]) -> None:
        self.lines = lines
        self.locations = {}
        self.equations = []
        self.constants = []

    def addLocation(self, word: str) -> None:
        if word not in self.locations:
            self.locations[word] = len(self.locations)

    def parseLine(self, line: str) -> None:
        if "is at" in line:
            pattern = r"^(\w+) is at ([+-]?\d+),([+-]?\d+)$"
            word, x, y = re.search(pattern, line).groups() # type: ignore

            self.addLocation(word)

            self.equations.append({word: 1})
            self.constants.append((int(x), int(y)))

        elif "from" in line:
            pattern = r"^(\w+).*?([+-]?\d+),([+-]?\d+).*?\b(\w+)$"
            word1, x, y, word2 = re.search(pattern, line).groups() # type: ignore

            self.addLocation(word1)
            self.addLocation(word2)

            self.equations.append({
                word1: 1,
                word2: -1
            })
            self.constants.append((int(x), int(y)))

        elif "between" in line:
            pattern = r"^(\w+) is between (\w+) and (\w+)$"
            word1, word2, word3 = re.search(pattern, line).groups() # type: ignore

            self.addLocation(word1)
            self.addLocation(word2)
            self.addLocation(word3)

            self.equations.append({
                word1: 2,
                word2: -1,
                word3: -1
            })
            self.constants.append((0, 0))

        else:
            raise ValueError(f"Invalid line: {line}")

    def solve(self):
        for line in self.lines: self.parseLine(line)

        A = sympy.zeros(len(self.equations), len(self.locations))

        for row, equation in enumerate(self.equations):
            for word, coefficient in equation.items():
                col = self.locations[word]
                A[row, col] = coefficient

        B = sympy.Matrix(self.constants)

        solution, parameters = A.gauss_jordan_solve(B)

        idx = self.locations["X"]

        return solution[idx, 0], solution[idx, 1]

emergencyShovel = EmergencyShovel(data)
print(emergencyShovel.solve())

print(f"Time Taken: {time()-t1:.3f}s")