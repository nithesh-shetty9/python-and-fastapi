f=open(r"C:\Users\Administrator\Desktop\python and fastapi\1-python depth\day10(in\o)\demo.txt","a+")
print(f.read())

print("na")
data1=f.readline()
data2=f.readline()
print(data1,end="")
print(data2,end="")

print(f"Number of characters in the file: {len(data)}")

f.close()


# writeing to a file

f.write("I want to learn fastapi tommoroow,123 \n not today man")
f.close()
t=open(r"C:\Users\Administrator\Desktop\python and fastapi\1-python depth\day10(in\o)\demo.txt","r")
print(t.read())



# with syntax/

with open("demo.txt","a")as f:
    data=f.read()
# with will close the file automatically 





