#https://ide.usaco.guide/P88c6cyYmIAV_CE8BMc


lines = []
while True:
    try:
        line = input()
        lines.append(line)
    except EOFError:
        break
lines = list(map(int, lines))
lines.sort()
print(lines)

currNum = lines[0]
counts = 0
index = 0
individualNums = []

countsList = []
for i in lines:
    if i not in individualNums:
        individualNums.append(i)
        counts = 0
        countsList.append(counts)

    if i in individualNums:
        countsList[-1] += 1

# print(countsList)
top3 = []
# max = max(countsList)
# print(countsList.index(max))
print(individualNums)


for i in range(3):
    # print(countsList)
    m = max(countsList)
    index = countsList.index(m)
    # print(index)
    top3.append(individualNums[index])
    countsList[index] = 0

print(top3[0]*top3[1]*top3[2])
