import time
password=1234
balance=10000
print("well come to canara atm")
print("please insert youer card")
print("1.yes 2.no")
choice = int(input())
if choice == 1:
    print("enter youer 4 digits pin")
    pin = int(input())
    if pin==password:
        print("select the lanuage")
        print("1.English 2.kannada 3.telugu")
        choice2 = int(input())
        if choice2==1:
            print("1.balance enq 2.withsdrawl")
            choice1=int(input())
            if choice1==1:
                print("youer avl balance",balance)
            elif choice1==2:
                print("enter youer withdrawal amount")
                amt=int(input())
                if amt % 100 == 0 and amt <= balance:
                    if balance < 500:
                        print("youer transaction is processing")
                        time.sleep(5)
                        print("collect youer cash")
                        time.sleep(3)
                        print("do you cheak youer balance")
                        print("1.yes 2.no")
                        choice3=int(input())
                        if choice3 == 1:
                            print("youer avl balance", balance - amt)
                            print("thank you visit again")

                        else:
                            print("thank you visit again")
                    else:
                        print("minimum balance required for yor account is 500")
                        print("you can withdraw only with in :", balance - 500)
                else:
                    print("only 100 avl")
            else:
                print("select the correct option")
        else:
            print("please select only english")
    else:
        print("wrong pin")
else:
    print("please insert youer card properly")

