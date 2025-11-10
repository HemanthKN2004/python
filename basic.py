class fan:
    def __init__(self):
        self.brand="usha"
        self.wings=3
        self.color="white"
        self.cost=2000
    def on(self):
        print("fan is on")
    def rotation(self):
        print("fan is rotating")
    def off(self):
        print("fan is off")
f1=fan()
print(f1.brand)
print(f1.wings)
print(f1.color)
print(f1.cost)
f1.on()
f1.rotation()
f1.off()