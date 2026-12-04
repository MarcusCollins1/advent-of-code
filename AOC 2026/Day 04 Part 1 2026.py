from time import time
t1 = time()
FOLDER_PATH = "C:/Users/mjdj2/OneDrive/Documents/AOC/AOC 2026/"
FILE_NAME = "Day 04 2026.txt"
# FILE_NAME = "Day 04 2026 test.txt"

class Barcode:
    def __init__(self, originalCode: list[str]) -> None:
        self.originalCode = originalCode

    def chunk(self, length: int) -> list[list[str]]:
        if not(1 <= length <= len(self.originalCode)): raise ValueError("Length must be valid")

        count = 0
        index = 0
        chunks = []
        currChunk = []
        while index < len(self.originalCode):
            currChunk.append(self.originalCode[index])
            index += 1
            count += 1
            if count >= length:
                count = 0
                chunks.append(currChunk)
                currChunk = []
        if currChunk:
            while len(currChunk) < length: currChunk.append("?")
            chunks.append(currChunk)
        return chunks

    def checkChunks(self, chunks: list[list[str]]) -> bool:
        for i in range(len(chunks[0])):
            colours = set(chunk[i] for chunk in chunks)
            if "?" in colours: colours.remove("?")
            if len(colours) > 1: return False

        return True

    def shortestPatternLength(self) -> int:
        for length in range(1, len(self.originalCode)+1):
            chunks = self.chunk(length)
            if self.checkChunks(chunks): return length

        raise ValueError("No solution found")

file = open(FOLDER_PATH + FILE_NAME, "r")
barcodes = [Barcode(list(x.strip())) for x in file.readlines()]
file.close()

print(sum(bc.shortestPatternLength() for bc in barcodes))



print(f"Time Taken: {time()-t1:.3f}s")