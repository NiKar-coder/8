from itertools import *
a = list(permutations(sorted('ВОРОТА')))
arr = set()
for x in a:
    b = True
    for i in range(len(x) - 1):
        if x[i] in "ОА" and x[i + 1] in "ОА":
            b = False
            break
    if b:
        arr.add(x)
print(len(arr))
# Ответ 72
