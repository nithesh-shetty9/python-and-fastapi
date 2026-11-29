a=[10,20,30,3]
b=a
b[1]=5
c=a[0:]
c[2]=10
print(c)
print(a)



import copy

a = [[1, 2], [3, 4]]

b = a.copy()

b[0][0] = 100

print(a)
print(b)
b = copy.deepcopy(a)


#sort modifies array sorted ..creaes new array with sorted
d=[10,20,30]
e=sorted(d)
print(d)
print(e)

#tuples

student = ("Rahul", 21, "CSE")
name, age, department = student
print(name)
print(age)
print(department)