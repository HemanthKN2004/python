L=[1,2,3,4,5]
L1=[]
for i in L:
    if i%2==0:
        L1.append(i*i)
print(L1)
#list comprehension
l=[1,2,3,4,5]
l2=[i*i for i in l if i%2==0]
print(l2)
#only even number
l=[1,2,3,4,5]
l2=[i for i in l if i%2==0]
print(l2)
