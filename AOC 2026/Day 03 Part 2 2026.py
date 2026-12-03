from time import time
t1 = time()
from itertools import permutations
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 03 2026.txt"
# FILE_NAME = "Day 03 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()


treePositions: set[tuple[int, int]] = set((row, col) for row, line in enumerate(data) for col, cell in enumerate(line) if cell == "#")

total = 0
for p1, p2 in permutations(treePositions, 2):
    if p1[0] > p2[0] or p1[1] >= p2[1]: continue
    drow = p2[0] - p1[0]
    dcol = p2[1] - p1[1]

    p3 = (p1[0]+dcol, p1[1]-drow)
    p4 = (p3[0]+drow, p3[1]+dcol)

    # print(p1, p2, p3, p4)
    if p1!=p2!=p3!=p4 and p3 in treePositions and p4 in treePositions:
        # print(p1, p2, p3, p4)
        total += 1

print(total)
print(f"Time Taken: {time()-t1:.3f}s")