l=[1,0,3,0,4,0,0,8,0]
num=[]
zero=[]
for i in l:
    if i !=0:
        num.append(i)
    else:
        zero.append(i)
l2=num+zero
print(l2)

l=[1,2,3,4,5]
rev=[]
for i in l:
    rev.insert(0,i)
print(rev)
