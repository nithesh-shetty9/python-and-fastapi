#WHEN You dont know how manu arguments i mat hvae
#Variable positional arguments to tuple....
def name(*args,name):
    print(args)
    print(name)
#name(10,30,5,550,name="nithesh")


#Variable keyword arguments to dictionary


def student(**kwargs):
    print(kwargs)

student(name="Rahul", age=21, branch="CSE")





