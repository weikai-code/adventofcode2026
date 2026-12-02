#identify the three most common IDs in the list
#What do you get if you multiply together the three IDs which appear most often?
from collections import Counter

crates = ""
with open("day01/day1.txt", "r") as file:
    crates = file.read()

crates = crates.splitlines()

numbers = Counter(crates)
most_common = numbers.most_common(3)
least_common = numbers.most_common()[:-4:-1]

most = int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])
least = int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0])
print(most)
print(least)