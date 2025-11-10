# t=(10,20,30,40,50,60,70)
# print(t)
# t1=t[ :2]+(25,)+t[2: ]
# print(t1)
# t2=t1[ :4]+t1[5:]
# print(t2)
#  list with in tuple
# t=("sheela",[10,20,30])
# name,marks=t
# print(name)
# print(marks)
# t[1].append(40)
# print(t[1])
# print(t)
# t[1].remove(20)
# print(t[1])
# print(t)
from itertools import zip_longest

#zip() function
# name=["rohith","virat","dhoni","rahul"]
# runs=[10000,12000,7000,8000]
# states=["MH","DI","JH","KA"]
# ipl_team=["MI","rcb","csk","dc"]
# a_info=list(zip(name,runs,states,ipl_team))
# print(a_info)
#fill value
# name=["rohith","virat","dhoni","rahul"]
# runs=[10000,12000,7000,8000]
# states=["MH","DI","JH","KA"]
# ipl_team=["MI","rcb"]
# c_info=list(zip_longest(name,runs,states,ipl_team,fillvalue=''))
# print(c_info)