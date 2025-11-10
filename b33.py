class calci:
    def operation(self,a,b):
        r1=a+b
        r2=a-b
        r3=a*b
        r4=a/b
        return r1,r2,r3,r4
c1=calci()
x=10
y=20
result=c1.operation(x,y)
print(result)
res1,res2,res3,res4=c1.operation(x,y)
print(res1)
print(res2)
print(res3)
print(res4)