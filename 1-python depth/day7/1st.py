a={
    "name":"nithesh",
    "std":"eng"
}
a["name"]="rahul"
# print(a)

a.update({
    "name":"rahul",
    "age":18
})
# print(a)
# a.pop("std")


b=a.values();
for i in a:
    print(i,a[i])
print(b)
print(a)

numbers = [1, 2, 2, 3, 1, 2, 4]

freq = {}

for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print(freq)