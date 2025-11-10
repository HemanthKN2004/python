
L=[10,20,30,40]
for i in L:
    print(i)

L1=[10,20,30,40]
for index,value in enumerate(L1):
    print(index,"  ",value)

#inbuilt function
#All()
L=[10,20,30,40]
print(L)
print(len(L))
print(max(L))
print(min(L))
print(all(L))
print(any(L))
#Any()
l1=[10,20,30,0]
print(all(l1))
print(any(l1))
#sorted
l2=[1,2,3,6,4,10,9,8]
print(sorted(l2))
l=[10,20]
l.insert(1,15)
print(l)
l.append(20)

print(l)
l.extend([20,70,60])
print(l)
l.remove(60)
print(l)
l.pop()
print(l)
l.pop(2)
print(l)
l.clear()
print(l)
#list function
a=list(range(10))
print(a)
b=list(range(10,20))
print(b)
c=list(range(10,20,3))
print(c)