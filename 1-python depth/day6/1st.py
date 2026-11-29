#lists
a=[10,20,30,4]
for i in a:
    print(i)
a.append(50)
a.insert(2, 25)
a.extend([50, 60, 70])
a.pop()
a.remove(20)
print(a)

#tuples
b=(10,20,30,40)
for i in b:
    print(i)
#sets
c={10,20,30,40}
c.add(50)
c.remove(20)
c.discard(30)
c.update([60,70,80])
d={90,100,110}
print(c|d)
print(c&d)
print(c-d)
print(c^d)
print(c.issubset(d))