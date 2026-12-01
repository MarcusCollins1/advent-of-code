import webbrowser
from os import getcwd, path
import requests
SESSION_COOKIE = "53616c7465645f5f56b25e26ac94161e0ffa9c5dbd9af0e5ecc38c506bba00e999d2af24e95aab96a564f06b5172fcccf2d3798ec4e7a04501c2b6ead8e993a0"
FOLDER_PATH = (getcwd()+"\\").replace("\\", "/")
YEAR = int(FOLDER_PATH.split("/")[-2].replace("AOC ", ""))
day = int(input("What day? "))
day = f"0{day}" if day < 10 else str(day)
PYTHON_FILE_PATH = f"Day {day} Part 1 {YEAR}.py"
if path.isfile(FOLDER_PATH+PYTHON_FILE_PATH):
    x = input("This day already exists are you sure you would like to replace it (y/n)? ").lower()
    if x != "y":
        quit()

with open(f"Day {day} {YEAR}.txt", "w") as file:
    url = f"https://adventofcode.com/{YEAR}/day/{int(day)}/input"
    cookies = {"session": SESSION_COOKIE}
    response = requests.get(url, cookies=cookies)
    response.raise_for_status()
    txt = response.text
    if txt[-1] == "\n": txt = txt[:-1]
    file.write(response.text)
with open(f"Day {day} {YEAR} test.txt", "w") as file:
    pass

file = open(FOLDER_PATH+PYTHON_FILE_PATH, "w")
file.write(f'from time import time\nt1 = time()\nFOLDER_PATH = "{FOLDER_PATH}"\nFILE_NAME = "Day {day} {YEAR}.txt"\nFILE_NAME = "Day {day} {YEAR} test.txt"\n\nfile = open(FOLDER_PATH + FILE_NAME, "r")\ndata = [x.strip() for x in file.readlines()]\nfile.close()\n\nprint(f"Time Taken: {{time()-t1:.3f}}s")')
file.close()
webbrowser.open(f"https://adventofcode.com/{YEAR}/day/{int(day)}")