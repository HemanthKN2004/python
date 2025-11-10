print("well come to the canara bank ATM")
print("plz insert your ATM card")
enter=int(input("enter:"))
if enter==1:
    print("you will continue")
else:
    print("not continue")
pin=int(input("enter your ATM card pin:"))
if pin==1234:
    print("pin is correct")
else:
    print("pin is incorrect")
a="kannada"
b="english"
c="hindi"
language=input("select your language:")
if language in a:
    print("kannada")
elif language in b:
    print("english")
else:
    print("hindi")
a="BE"
b="withdrawn"
sele=input("choose the option:")
if sele in a:
    print("you will continue")
else:
    print("not continue")


