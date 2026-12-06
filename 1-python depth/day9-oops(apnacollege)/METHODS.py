#1)instance methods
class Student:
    college_name="ABC College"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")
s1=Student("Alice", 20)
s1.display()  # Output: Name: Alice, Age: 20

#2)static methods;
class Student:
    college_name="ABC College"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")
    @staticmethod
    def hello():
        print("hello world",Student.college_name);
s1=Student("Alice", 20)
s1.display() 
Student.hello()
