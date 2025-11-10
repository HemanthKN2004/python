emp_id=[101,102,103]
emp_name=["haris","shilpa","raj"]
emp_info=dict(zip(emp_id,emp_name))
print(emp_info)

emp_id=[1,2,3]
emp_name=["a","b","c"]
emp_age=[10,20,30]
emp_info=list(zip(emp_name,emp_age))
print(emp_info)
s1=dict(zip(emp_id,emp_info))
print(s1)

from itertools import zip_longest
emp_id=[101,102,103]
emp_name=["a","b",]
s1=dict(zip_longest(emp_id,emp_name))
print(s1)
s2=dict(zip_longest(emp_id,emp_name,fillvalue="c"))
print(s2)

emp_id=[101,102,102,102]
emp_name=["a","b","c"]
s1=dict(zip(emp_id,emp_name))
print(s1)
s2=dict(zip(emp_name,emp_id))
print(s2)

import copy
s={"name":"munni",
   "age":16,
   "phone":{"airtel":420,"jio":143},
   "add":"bengaluru"}
print(s)
s1=s
print(s1)
s["age"]=18
print(s)
s2=s.copy()
print(s2)
s["phone"]["airtel"]=425
print(s2)
print(s)
s3=copy.deepcopy(s)
s["phone"]["airtel"]=424
print(s3)
print(s)
