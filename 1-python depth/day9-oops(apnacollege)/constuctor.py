#constuctor is exectutedwhen the class being initaited

class Student:
    sem=5
    def __init__(self,name):
        self.name=name
        print(self.name,self.sem)

s1=Student("nithesh")
s1.sem=6
print(s1.sem)
#default is the only with self
#paramaterized with paramatet other than self
#execetues the constructor with matching same parameter