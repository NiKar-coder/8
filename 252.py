from itertools import *

abc = "ЕГЭИНФ"

a = list(product(abc, repeat=6))

b = [''.join(x) for x in a]

c = [x for x in b if x[0] == 'Е' and (x[-1] == 'Э' or x[-1] == 'И') \
 \
     and x.count('ФИ') >= 2 and 'ЕГЭ' not in x]

print(len(c))

# Ответ: 14
