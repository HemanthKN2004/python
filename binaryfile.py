'''reading and writing binary file'''
import pickle

# ptr=open("car3.jpeg","rb")
# res=ptr.read(40000)
# print(res)
# ptr.close()
# ptr=open("newCar.jpeg","wb")
# ptr.write(res)
# ptr.close()

'''pickling'''
class employee:
    def __init__(self,name,age):
        self.ename=name
        self.eage=age
    def display(self):
        print(self.ename)
        print(self.eage)
e1=employee("shashank",20)
f=open("employee.txt","wb")
pickle.dump(e1,f)
f.close()