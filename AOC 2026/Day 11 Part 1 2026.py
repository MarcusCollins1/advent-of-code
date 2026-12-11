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
        self.acc = 0

    def getValue(self, num: str) -> int:
        return self.acc if num == "acc" else int(num)

    def parseLine(self, line: str) -> None:
        line = line.replace("acc = ", "")
        if "if" in line:
            p1, p2 = line.split(" if ")
            if "<" in p2:
                n1, n2 = map(self.getValue, p2.split(" < "))
                if n1 >= n2: return
            elif ">" in p2:
                n1, n2 = map(self.getValue, p2.split(" > "))
                if n1 <= n2: return
            else:
                raise ValueError(f"Invalid if: {p2}")
            line = p1

        if " + " in line:
            n1, n2 = map(self.getValue, line.split(" + "))
            self.acc = n1+n2
        elif " - " in line:
            n1, n2 = map(self.getValue, line.split(" - "))
            self.acc = n1-n2
        else: raise ValueError(f"Invalid line: {line}")

    def solve(self, acc: int) -> int:
        self.acc = acc
        for line in self.code: self.parseLine(line)
        return self.acc

computer = Computer(data)
print(computer.solve(2026))

print(f"Time Taken: {time()-t1:.3f}s")