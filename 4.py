class New:
    x=10
    def display(self):
        print('hello python')
obj=New()
obj.display()
print(obj.x)


class NewClass:
    def __init__(self): #constructor declaration
        print("Constructor always execute first")
    def show(self):
        print('welcome to class level programming')
obj=NewClass()
obj.show()
obj1=NewClass()



class Hod:
    def __init__(self,name,mobile_no,email_id):  # parameterize constructor
        self.name=name
        self.email=email_id
        self.mobileno=mobile_no
    def show(self):
        print('name =',self.name)
        print('age =',self.email)
        print('rollno =',self.mobileno)
obj=Hod('Arjun',20202020,"abc@gmail.com")
obj.show()




#instance variable
class New:
    def __init__(self):
        self.a=10
obj1=New()
obj2=New()
obj3=New()
obj1.a=20
obj2.a=50
print(obj1.a)
print(obj2.a)
print(obj3.a)


#static variable
class New:
    a=10
    def __init__(self):
        self.name="gulshifa"
obj1=New()
obj2=New()
obj3=New()
New.a=50
print(obj1.a)
print(obj2.a)
print(obj3.a)
print(obj2.a)
print(obj3)



class College:
    collegename="Modern college"
    def __init__(self):
        self.studentname="Gulshifa"
principal=College()
teacher=College()
accountant=College()
print("principal=",principal.collegename,".....",principal.studentname)
print("teacher=",teacher.collegename,".......",teacher.studentname)
print("accountant=",accountant.collegename,".......",accountant.studentname)
College.collegename="HBD"
principal.studentname="Ashish"
print("principal=",principal.collegename,"|",principal.studentname)
print("teacher=",teacher.collegename,"|",teacher.studentname)
print("accountant=",accountant.collegename,"|",accountant.studentname)



##static method
class Student:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
        print("Your personal detail=",firstname,lastname)
    @staticmethod
    def contact_detail(mobile_no,rollno):
        print("Your contact detail=" ,mobile_no,rollno)
Student.get_personal_detail("Gulshifa","Shaikh")
Student.contact_detail(8668717991, 2)



#declaring instance variable outside a calss by using object
class Student:
    def __init__(self): #constructor
        self.s_name="Gulshifa"
        self.s_rollno=2    #declaring a instance var inside a class

    def getdata(self):
        self.s_mb=8668717991   #declaring a instance var inside a 
        
obj=Student()
obj.getdata()
del obj.s_mb
obj.s_branch="IT"    # adding instance variable by using object
print(obj.__dict__)





#wap to return multiple value at a time
def arithmatic(val1,val2):# callled function
    add=val_1+val_2
    sub=val_1-val_2
    mul=val_1*val_2
    div=val_1/val_2
    return add,sub,mul,div

val_1=int(input("enter value 1:"))
val_2=int(input("enter value 2:"))
#print(arithmatic(val_1,val_2)) #calling function 
result=arithmatic(val_1,val_2)
print("Arithmetic result=",result)



#positional argument
def information(firstname,lastname):
    print(firstname)
    print(lastname)
information('gulshifa','shaikh')


#keyword argument
def information(firstname,lastname):
    print(firstname)
    print(lastname)
firstname='gulshifa'
lastname='shaikh'
information(firstname,lastname)



#default argument
def cityName(city='Nagpur'): # nagpur is default
    print(city)
cityName('Mumbai')
cityName('Pune')
cityName()



#variable length argument/variable number of arguments
def cityNames(*name):
    print(name)

cityNames('pune','mumbai','nagpur','goa')


#wap to enter day name and check it is weekend or working day
day=input("Enter day name:")
if day=="saturday" or day=="sunday" or day=="SATURDAY" or day=="SUNDAY":
        print("weekend")
else:
        print("working day")



print(5/2)



