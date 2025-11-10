class car:
    def __init__(self,color,brand):
        self.color=color
        self.brand=brand
    def drive(self):
        print("car driving")
my_car=car("blue","bmw")
print(my_car.color)