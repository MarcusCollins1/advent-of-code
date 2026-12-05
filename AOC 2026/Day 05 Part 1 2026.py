from time import time
t1 = time()
from collections import deque
import re
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 05 2026.txt"
# FILE_NAME = "Day 05 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()][0]
file.close()

class FancyMicrowave:
    def __init__(self, buttons: list[str]) -> None:
        self.buttons = buttons

    def press(self, num: int, button: str) -> int:
        patterns = {
            "digit":     r"\[(\d)\]",
            "multiply":  r"\[\*(\d+)\]",
            "divide":    r"\[/(\d+)\]",
            "replace":   r"\[(\d)->(\d)\]",
            "octal":     r"\[oct\]",
            "backspace": r"\[bksp\]",
        }

        for name, pattern in patterns.items():
            if match := re.fullmatch(pattern, button):
                args = tuple(map(int, match.groups()))
                break

        if name == "digit":
            return int(str(num) + str(args[0]))
        elif name == "multiply":
            return num * args[0]
        elif name == "divide":
            return num // args[0]
        elif name == "replace":
            return int(str(num).replace(str(args[0]), str(args[1])))
        elif name == "octal":
            return int(oct(num)[2:])
        elif name == "backspace":
            s = str(num)
            if len(s) == 1: return 0
            return int(str(num)[:-1])
        raise ValueError(f"{name} is not valid")

    def solve(self) -> int:
        possibleNums: set[int] = set()

        queue = deque()
        queue.append((0, 0))

        while queue:
            currNum, numPresses = queue.popleft()
            possibleNums.add(currNum)
            
            if numPresses >= 3: continue

            for button in self.buttons:
                newNum = self.press(currNum, button)
                queue.append((newNum, numPresses+1))

        return sum(possibleNums)

buttons = data.split()
microwave = FancyMicrowave(buttons)
print(microwave.solve())

print(f"Time Taken: {time()-t1:.3f}s")