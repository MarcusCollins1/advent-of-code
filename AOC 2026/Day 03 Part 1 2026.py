from time import time
t1 = time()
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 03 2026.txt"
# FILE_NAME = "Day 03 2026 test.txt"

file = open(FOLDER_PATH + FILE_NAME, "r")
data = [x.strip() for x in file.readlines()]
file.close()

HEIGHT = len(data)

total = 0

for row1, line in enumerate(data):
    for col1, cell1 in enumerate(line):
        if cell1 != "#": continue
        for distance, cell2 in enumerate(line[col1+1:]):
            if cell2 != "#": continue
            distance += 1
            col2 = distance + col1
            # print(col1, col2, distance)
            row2 = row1 + distance
            if row2 >= HEIGHT: break
            if data[row2][col1] == data[row2][col2] == "#": total += 1

print(total)

print(f"Time Taken: {time()-t1:.3f}s")