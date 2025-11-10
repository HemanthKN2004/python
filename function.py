'''no para no return'''
# def add():
#     a=10
#     b=20
#     c=a+b
#     print(c)
# add()

'''no para with return'''
# def add():
#     a=10
#     b=20
#     c=a+b
#     return(c)
# res=add()
# print(res)

'''with para no return'''
# def add(a,b):
#     c=a+b
#     print(c)
# x=10
# y=20
# add(x,y)

'''with para with return'''
#  def add(a,b):
#      c = a + b
#      return c
#  x=10
#  y=20
# res=add(x,y)
# print(res)

'''invoking a functon through variable'''
# def fun1():
#     print('inside fun1')
# def fun2():
#     print('inside fun2')
# print(fun1)
# print(fun2)
# ptr1=fun1
# ptr2=fun2
# ptr1()
# ptr2()

'''global variable'''
# a=10
# def fun1():
#     a=100
#     b=200
#     print(a)
#     print(b)
# def fun2():
#     c=500
#     print(a)
#     print(c)
# print(a)
# fun1()
# fun()g

'''with global variable name'''

# a=100
# def fun1():
#     global a
#     a=10
#     b=20
#     print(a)
#     print(b)
# def fun2():
#     global a
#     a=150
#     b=250
#     print(a)
#     print(b)
# print(a)
# fun1()
# print(a)
# fun2()
# print(a)

'''nested function'''
# def outer():
#     print("Inside outer")
#     def inner():
#         print("inside inner")
#
#     inner()
# outer()

'''local and non-local variable'''
def outer():
    a=10
    b=20
    print(a)
    print(b)
    def inner():
        c=150
        d=200
        print(c)
        print(d)
    inner()
outer()
