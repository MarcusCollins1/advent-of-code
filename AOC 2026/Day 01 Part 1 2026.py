from time import time
t1 = time()
from collections import defaultdict
from math import prod
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 01 2026.txt"
# FILE_NAME = "Day 01 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [int(x.strip()) for x in file.readlines()]
file.close()

frequencies = defaultdict(int)
for num in data: frequencies[num] += 1
frequencies = sorted(frequencies, key=lambda x: frequencies[x], reverse=True)

print(prod(frequencies[:3]))

print(f"Time Taken: {time()-t1:.3f}s")