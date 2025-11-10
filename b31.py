a=[]
i=0
while(True):
    print("enter a value")
    data=int(input())
    a.insert(i,data)
    i=i+1
    print("doyou wish to continue?")
    print("press 1:yes")
    print("press 2:no")
    choise=int(input())
    if choise==1:
        continue
    else:
        break
print(a)
