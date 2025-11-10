L=[10,20,30,["manja","manjula"],40,50]
import copy
print(L)
L1=copy.deepcopy(L)
print(L1)
del L [3][1]
print(L)
print(L1)
