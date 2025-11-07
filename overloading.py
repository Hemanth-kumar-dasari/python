'''
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    def __str__(self):
        return f"({self.x}, {self.y})"
p1=Point(1,2)
p2=Point(3,4)
p3=Point(0,0)
p3=p1+p2
print(p3)



class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def __eq__(self,other):
        return self.roll==other.roll and self.name==other.name
s1=Student('qwer',101)
s2=Student('qwer',101)
print(s1==s2)



class Demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello")
obj=Demo()
obj.greet()
obj.greet('hemanth')


class Calculator:
    def add(self,*args):
        return sum(args)
c=Calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(1,2,3))



class Student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"(NAME:{name}, AGE:{age})")
        elif name:
            print(f"(NAME:{name})")
        else:
            print(f"(NO DETAILS)")
s1=Student()
s2=Student("RAVI")
s3=Student("RAVI",101)


try:
    x=int(input("enter anything: "))
    y=10/x
    print(y)
except ZeroDivisionError:
    print("go to hell!")
except ValueError:
    print("-----------")'''




