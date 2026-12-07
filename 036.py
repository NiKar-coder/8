from itertools import *
abc = "МАРТ"
a = list(product(sorted(abc), repeat= 4))
print(a.index(('Р','А','М','Т')))
print(a.index(('М','А','Р','Т')))
print(a.index(('Р','А','М','Т')) - a.index(('М','А','Р','Т')) + 1)
# Ответ: 61
