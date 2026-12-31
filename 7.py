#multilevel
class College:  #first class
    def college_name(self):
        print("Modern college")

class Student(College):   #second class
    def student_info(self):
        print("Name: Gulshifa")
        print("Branch: IT")

class Exam(Student):   #child class
    def subject(self):
       print("Subject1: CC")
       print("Subject2: CD")
       print("Subject3: AI")

obj=Exam()
obj.college_name()
obj.student_info()
obj.subject()



#multiple inheritance
class SubjMarks:  #class1 
    math=int(input("Enter marks of math:"))
    DE=int(input("Enter marks of design engineering:"))
    c=int(input("Enter marks of c:"))
    english=int(input("Enter marks of english:"))
#parent class-1

class PractMarks: #class-2
    cpract=int(input("Enter practical marks of c language:"))
#parent class-2

class Result(SubjMarks,PractMarks):  #child class
    print("if student pass in both =subject and practical paper then pass")
    def total(self):
        if self.math>=40 and self.DE>=40 and self.c>=40 and self.english>=40 and self.cpract>=20:
            print("pass")
        else:
            print("fail")
obj=Result()
obj.total()



#class A:
    #def add(self):
       # print("Addition")
#class B:
    #def add(self):
        #print("addition")
#class C(A,B):
   # def addsub(self):
        #print("a")
#obj=C()
#obj.add()
#obj.sub()



n=int(input("Enter the value of N:"))
arr=[]
for i in range(n):
    var=int(input())
    arr.append(var)
print(arr)
sum=0
for i in range(len(arr)-1):
    if arr[i+1] in arr:
        sum+=abs(arr[i]-arr[i+1])
print(sum)



import datetime
date=datetime.datetime.now()
print("It's now:{:%d/%m/%Y %H:%M:%S}".format(date))



val=[1,2,3,5,5,5,1,2,4,4,6,6,6]
print(val.index(1))
print(val.index(2))
print(val.index(3))
print(val.index(4))
print(val.index(5))
print(val.index(6))



s=[i*i for i in range(1,11)]
print(s)


val=[2**i for i in range(1,6)]
print(val)


val2=[i for i in s if i%2==0]
print(val2)


squares={x:x*x for x in range(1,6)}
print(squares)

doubles={x:2*x for x in range (1,6)}
print(doubles)


#read multiple values from the keyboard in a single line
a,b=[int(x) for x in input("enter 2 numbers:").split()]
print("product is:",a*b)


a,b,c=[float(x) for x in input("enter 3 float numbers:").split(',')]
print("The sum is :",a+b+c)