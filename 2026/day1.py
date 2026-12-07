# Source: https://usaco.guide/general/io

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

print(countsList)
top3 = []
min3 = []
# max = max(countsList)
# print(countsList.index(max))
#print(individualNums)

#part a)
def multiplyMin3():
    for i in range(3):
        mi = min(countsList)
        index = countsList.index(mi)
        min3.append(individualNums[index])
        countsList[index] = countsList[countsList.index(max(countsList))]+1
    print(min3[0]*min3[1]*min3[2])

#part b)
def multiplyMax3():
    for i in range(3):
        # print(countsList)
        m = max(countsList)
        index = countsList.index(m)
        # print(index)
        top3.append(individualNums[index])
        countsList[index] = 0
    print(top3[0]*top3[1]*top3[2])
