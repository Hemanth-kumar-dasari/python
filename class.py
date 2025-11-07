'''class student:
   
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks


    def talk(self):
        print("hello i am",self.name)
        print("My age is ",self.age)
        print("My marks are ",self.marks)


name=input("Enter your name")
age=input("Enter your age")
marks=input("Enter your marks")
s=student(name,age,marks)
s.talk()'''

'''class Test:
    def __init__(self):
        print("constructor execution")
    def m1(self):
        print("method execution")
t1=Test()
t2=Test()
t3=Test()
t1.m1()'''


'''class student:
   
    def __init__(self,x,y,z):
        self.name=x
        self.rollno=y
        self.marks=z


    def dispaly(self):
       print("student name:{}\nRollno:{}\nmarks:{}".format(self.name,self.rollno,self.marks))


s1=student("durga",101,80)
s1.dispaly()'''


'''class student:

    def __init__(self,name,roll_no):
        self.name=name
        self.roll_no=roll_no
        print("Inside constructor:")
        print("Name:",self.name)
        print("Roll number:",self.roll_no)
    def update_marks(self,marks):
        self.marks=marks
        print("\nInside instance method:")
        print(f"{self.name}'s Marks Updated to:",self.marks)
s1=student("Anil",101)
s1.update_marks(110)'''
'''
class employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
        self.salary=50000
        print("consrtuctor intailized")
        print(self.__dict__)
    def remove_salary(self):
        del self.salary
        print("\n after deleting 'salary within class")
        print(self.__dict__)
e1=employee("Anil Kumar",101)

del e1.emp_id
print("/n after deleting'emp_id from outside of claas:")
print(e1.__dict__)
e1.remove_salary()'''

class test:
    x=10
    def __init__(self):
        self.y=20
t1=test()
t2=test()
print("t1:",t1.x,t1.y)
print("t2:",t2.x,t2.y)
t1.x=888
t1.y=999
print("t1:",t1.x,t1.y)
print("t2:",t2.x,t2.y)
    
