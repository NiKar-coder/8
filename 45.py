from itertools import *
abc = "КЛОУН"
a = list(product(sorted(abc), repeat= 5))
print(*a)
arr = [x for x in a if x.count('У') > 0]
print(*arr)
print(len(arr))
# Ответ: 2101
