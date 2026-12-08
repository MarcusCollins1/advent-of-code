from time import time
t1 = time()
from math import isqrt
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 08 2026.txt"
# FILE_NAME = "Day 08 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

class Password:
    def __init__(self, data: list[str]) -> None:
        self.seed, self.passwordStart, self.passwordLength = self.parseData(data)
        self.seedLength = len(self.seed)

    def parseData(self, data: list[str]) -> tuple[str, int, int]:
        for line in data:
            p1, p2 = line.split(": ")
            if p1 == "Seed": seed = p2
            elif p1 == "Password start": passwordStart = int(p2)
            elif p1 == "Password length": passwordLength = int(p2)
        return seed, passwordStart+100_000_000_000_000, passwordLength

    def getOriginalIndex(self, index: int) -> int:
        if index < self.seedLength:
            return index

        offset = index - self.seedLength
        n = (1 + isqrt(8 * offset + 1)) // 2
        blockStart = self.seedLength + n * (n - 1) // 2
        position = index - blockStart
        originalIndex = 2 * n - 2 - position

        return self.getOriginalIndex(originalIndex)

    def solve(self) -> str:
        return "".join(self.seed[self.getOriginalIndex(i)] for i in range(self.passwordStart-1, self.passwordStart+self.passwordLength-1))

password = Password(data)
print(password.solve())

print(f"Time Taken: {time()-t1:.3f}s")