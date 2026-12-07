from itertools import *
abc = "АММИАКАТ"
a = list(permutations(sorted(abc)))
print(*a)
arr = set()
for x in a:
    b = False
    for i in range(len(x) - 1):
        if (x[i] in "АИ" and x[i+1] in "АИ") or (x[i] in "МКТ" and x[i + 1] in "МКТ"):
            b = True
            break
    if b:
        arr.add(x)
print(*arr)
print(len(arr))
# Ответ: 3264
