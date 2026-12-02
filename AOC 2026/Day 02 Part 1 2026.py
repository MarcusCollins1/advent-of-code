from time import time
t1 = time()
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 02 2026.txt"
# FILE_NAME = "Day 02 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()][0]
file.close()

def rotate(l: list[str]) -> list[str]: return l[1:] + l[:1]

ORDER = list("roygbv")
currOrder = ORDER.copy()
distances: dict[str, dict[str, int]] = {}
for letter in ORDER:
    currOrder = rotate(currOrder)
    distances[letter] = {let: i+1 for i, let in enumerate(currOrder)}

currPos = "r"
total = 0
for letter in data:
    total += distances[currPos][letter]
    currPos = letter

print(total)

print(f"Time Taken: {time()-t1:.3f}s")