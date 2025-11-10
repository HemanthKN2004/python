n=int(input("enter a number of terms:"))
a,b=0,1
count=0
print("fibonacci series:")
while count<n:
    print(a,end=" ")
    next_term=a+b
    a=b
    b=next_term
    count+=1