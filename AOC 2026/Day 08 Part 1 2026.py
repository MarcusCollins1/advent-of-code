from time import time
t1 = time()
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 08 2026.txt"
# FILE_NAME = "Day 08 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

class Password:
    def __init__(self, data: list[str]) -> None:
        self.seed, self.passwordStart, self.passwordLength = self.parseData(data)
        self.current = self.seed
        self.n = 1

    def parseData(self, data: list[str]) -> tuple[str, int, int]:
        for line in data:
            p1, p2 = line.split(": ")
            if p1 == "Seed": seed = p2
            elif p1 == "Password start": passwordStart = int(p2)
            elif p1 == "Password length": passwordLength = int(p2)
        return seed, passwordStart, passwordLength

    def step(self) -> None:
        subSection = self.current[self.n-1:2*self.n-1]
        self.current = self.current + subSection[::-1]
        self.n += 1

    def solve(self) -> str:
        while len(self.current) < self.passwordStart + self.passwordLength:
            self.step()

        return self.current[self.passwordStart-1:self.passwordStart+self.passwordLength-1]

password = Password(data)
print(password.solve())

print(f"Time Taken: {time()-t1:.3f}s")