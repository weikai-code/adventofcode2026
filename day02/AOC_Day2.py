#roygbv
from collections import Counter

steps = 0
program = ""
fprogram = ""
location = "r"
order = ["r", "o", "y", "g", "b", "v"]

with open("day02/day2.txt", "r") as file:
    program = file.read()
                        
#start of part two
furthest = Counter(program)
length = len(furthest)
furthest = furthest.most_common(length)
print(furthest)

new_order = "rvbgyo"
ordered = []
for i in new_order:
    for item in furthest:
        if item[0] == i:
            ordered.append(item)
print(ordered)

for item in ordered:
    fprogram += item[0] * item[1]
#end of part two

for i in fprogram:
    if order.index(i) > order.index(location):
        goto = order.index(i)
        nlocation = order.index(location)
        steps += goto - nlocation
        location = i
    else:
        goto = order.index(i)
        nlocation = order.index(location)
        steps += len(order) - nlocation + goto
        location = i

print(steps)