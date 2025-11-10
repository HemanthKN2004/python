class mobile:
    def __init__(self):
        self.brand="vivo"
        self.color="pink"
    def display(self):
        print("display broken")
        print(self.color)
        print(self)
m1=mobile()
print(m1.brand)
print(m1.color)
m1.display()
print(m1)
m2=m1
del m1.color
print(m2.brand)


