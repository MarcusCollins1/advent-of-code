from time import time
t1 = time()
from collections import defaultdict
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 02 2026.txt"
# FILE_NAME = "Day 02 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()][0]
file.close()

# region: Make frequency
frequency = defaultdict(int)
for letter in data: frequency[letter] += 1
# endregion

# region: Make distances and best moves
def rotate(l: list[str]) -> list[str]: return l[1:] + l[:1]

ORDER = list("roygbv")
currOrder = ORDER.copy()

distances: dict[str, dict[str, int]] = {}
bestMoves: dict[str, list] = {}

for letter in ORDER:
    currOrder = rotate(currOrder)
    distances[letter] = {let: i+1 for i, let in enumerate(currOrder)}
    bestMoves[letter] = currOrder[::-1]

# endregion

currLetter = "r"
total = 0

while sum(frequency.values()) > 0:
    for move in bestMoves[currLetter]:
        if frequency[move] > 0: break

    frequency[move] -= 1
    total += distances[currLetter][move]
    currLetter = move
    

print(total)

print(f"Time Taken: {time()-t1:.3f}s")