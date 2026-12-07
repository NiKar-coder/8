from itertools import *
abc = "АЛГОРИТМ"
a = list(product(sorted(abc), repeat= 4))
print(*a)
arr = list()
for x in a:
    if x[-2] == 'А' and x[-1] == 'Л':
        arr.append(a.index(x))
print(arr[-1] + 1)
# Ответ: 4036
