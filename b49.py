s1={10,"rama",2.5}
print(s1)

s2={10,20,10,30,40,30,50,60}
print(s2)
print(type(s2))

s={}
print(type(s))

s1=set()
print(type(s1))
#add only single value
s1.add(1)
print(s1)
#add the multiple value
s1.update([2,3,4,5])
print(s1)
#delete value
s1.remove(2)
print(s1)
#another mathod for delete
s1.discard(4)
print(s1)
#enumerate
s5={10,20,30,40,50}
for i ,v in enumerate(s5):
    print(i,"  ",v)
#traversing
s6={10,20,30,40,50}
for i in s6:
    print(s6)

s7={1,2,3,4,}
s8={3,4,5,6,}
s8=s7.union(s8)
print(s8)

s9=s7.intersection(s8)
print(s9)

s10=s7.difference(s8)
print(s10)

s11=s7.symmetric_difference(s8)
print(s11)

s1={1,2,3,4}
s2={3,4,5,6}
s3={5,6,7,8}
print(s1.isdisjoint(s2))
print(s2.isdisjoint(s3))
print(s3.isdisjoint(s1))

s1={1,2,3,4}
s2={1,2}
print(s1.issubset(s2))
print(s2.issubset(s1))
print(s1.issuperset(s2))
print(s2.issuperset(s1))
