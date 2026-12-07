from itertools import *
abc = "АОУ"
a = list(product(sorted(abc), repeat= 5))
print(*a)
print(a.index(('У','А','У','А','У')))
print(a.index(('О','У','О','У','А')))
print(a.index(('У','А','У','А','У')) - a.index(('О','У','О','У','А')) + 1)
# Ответ: 33
