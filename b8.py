
class Heroine:
    def __init__(self):
        self.name="samantha"
        self.age=36
    def act(self):
        print("she is an actress")
h1=Heroine()
print(h1.name)
print(h1.age)
h1.act()
h1.movie="eega"
print(h1.movie)
h2=h1
del  h1.age
print(h2.age)
h2.age=40