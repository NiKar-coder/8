from itertools import *
abc = "ЛЕТО"
a = list(product(sorted(abc), repeat= 4))
print(*a)
arr = [x for x in a if x.count('Е') > 0]
print(*arr)
print(len(arr))
# Ответ: 175
