#file handling
#write the data
#name=input("enter a namme :")
#ptr=open("hemanth","w")
#ptr.write(name)
#ptr.close()

#read the data
#ptr1=open("hemanth","r")
#res=ptr1.read()
#ptr1.close()
#append the data

for i in range(5 ):
    name = input("enter a namme :")
    ptr2=open("hemanth","a")
    ptr2.write(name + "\n")
    ptr2.close()
print("names are stored in hemanth")
