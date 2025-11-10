class car:
    def __init__(self):
        self.brand = "Toyota"
        self.color=("black")
    def drift(self):
        print("car is drifting")
    @staticmethod
    def chase():
        print("villan chasing the car")
    @classmethod
    def race(cls):
        print("hero is racing the car")
c1= car()
print(c1.brand)
print(c1.color)
c1.drift()
car.chase()
car.race()