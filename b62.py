 #'''types of read method'''
#'''read'''
# ptr=open("hemanth","r")
# ptr1=ptr.read()
# print(ptr1)
# ptr.close()

#'''read(bytes)'''
# ptr=open("hemanth","r")
# ptr1=ptr.read(3)
# print(ptr1)
# ptr.close()


'''readline()'''
 # from operator import contains

 # ptr=open("hemanth","r")
# ptr1=ptr.readline()
# print(ptr1)
# ptr.close()

'''readlines()'''
# ptr=open("hemanth","r")
# ptr1=ptr.readlines()
# print(ptr1)
# ptr.close()

'''tel'''
# ptr=open("hemanth","r")
# pos1=ptr.tell()
# print(pos1)
# pos2=ptr.read(44)
# print(pos2)
# pos3=ptr.seek(5)
# print(pos3)

'''palindrome'''
# str=input("enter a string")
# rev=''
# for i in str:
#     rev=i+rev
# print(rev)
# if str==rev:
#     print("it is a palindrome")
# else:
#     print("it is NOT a palindrome")

'''string contain only alphabet number or other charecter'''
# str=input(" ")
# print(str)
# if str.isalpha():
#     print("sting contains only alphabet")
# elif str.isdigit():
#     print("sting contains only number")
# elif str.isalnum():
#     print("sting contains both")
# else:
#     print("it contain other characters")

'''find,indexing'''
# str="if you think you can or you can't, you are right"
# print(str)
# print(str.count("you"))
# print(str.index("you"))
# print(str.find("you"))
# print(str.rfind("you"))
# print(str.rindex("you"))
# print(str.find("python"))
# print(str.index("python"))
'''creating binary file'''
# ptr=open("car1.jfif","rb")
# res=ptr.read()
# print(res)
# ptr.close()

'''string in sub string'''
# str="karthik is sleeping"
# print(str)
# str1=str.replace("is","was")
# print(str1)
# print(str.startswith("karthik"))
# print(str.startswith("shashank"))
# print(str.endswith("sleeping"))
# print(str.endswith("drinking "))

'''string packing and unpacking'''
# str="hari"
# print(str)
# r1,r2,r3,r4=str
# print(r1)
# print(r2)
# print(r3)
# print(r4)

'''removing starting and ending spaces '''
# str=" rahul is allrounder "
# print(str)
# str2=str.lstrip()
# print(str2)
# str3=str.rstrip()
# print(str3)
# str4=str.strip()
# print(str4)

'''removing the middale space'''
# str=input("Enter a string")
# str1=""
# for i in str:
#     if i==" ":
#         pass
#     else:
#         str1=str1+i
# print(str1)

'''ASCII VALUES'''
# str=input("enter a alphabet")
# str1=ord(str)
# print(str1)

'''number to alphabet'''
# num=int(input("Enter a number: "))
# ascii=chr(num)
# print(ascii)
