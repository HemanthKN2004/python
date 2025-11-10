
class farmer:
    r=2.5
    def __init__(self,p,t):
        self.principle=p
        self.time=t
    def loan(self):
        si=(self.principle*self.time*farmer.r)/100
        print(si)
f1=farmer(500000,3)
f2=farmer(300000,4)
f3=farmer(400000,5)
f1.loan()
f2.loan()
f3.loan()