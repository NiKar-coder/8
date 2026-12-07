from itertools import *
abc = "ABCX"
a = list(product(sorted(abc), repeat= 5))
print(*a)
arr = [x for x in a if (x[-1] == 'X' and x.count('X') == 1) or x.count('X') == 0]
print(*arr)
print(len(arr))
# Ответ: 324
