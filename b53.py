student={"name":"dhanush","gender":"male","address":"123 Main Street"}
print(student["address"])
for i in student:
    print(i)
    print(student[i])
for i,v in student.items():
    print(i,':',v)
for i in student.values():
     print(i)