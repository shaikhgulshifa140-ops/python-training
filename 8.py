a,b,c=[float(x) for x in input("enter 3 float numbers:").split(',')]
print("The sum is :",a+b+c)




#replacing a string with another string:
#s,replace(oldstring,newstring)
#inside s,every occurence of oldstring will be replaced with 
#newstring.
s=""
s1=s.replace("difficult","easy")
print(s1)
#all occurence will be replaced
s="ababababababab"
s1=s.replace("a","b")
print(s1)



# in pythod method overloading is not possible
# #if we are trying to declare multiple methods with the same and
# different number of arguments then python will always consider only 
# last method 
class Arithmatic:
    def add (self,a):
        print(a)
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)
obj=Arithmatic()
obj.add(10)
obj.add(10,20)
obj.add(1,2,3)


#constructor overloading
# constructor overloading is not possible in python
# if we defime multiple constructors then the last constructor will be execute
class Arithmatic:
    def __init__(self):
        print("there is no argument")
    def __init__(self,a):
        print("passing one argument")
    def __init__(self,a,b):
        print("passing two argument")
obj=Arithmatic()
obj=Arithmatic(10)
obj=Arithmatic(2,2)


# operator overloading
# # operator overloading internally implemented by using magic method
class Deposit:
    def __init__(self,cash):
        self.cash=cash
d1=Deposit(1000)   # d1 will create seprate memory
d2=Deposit(2000)   # d2 will create seprate memory
print(d1+d2)




# magic method available for every operator to overload any operator
# we have to override that method in our class.the __add__ method is 
# a magic  method which gets called when we add two numbers 
# using the + operator.
class Deposit:
    def __init__(self,cash):
        self.cash=cash
    def __add__(self,other):   # magic method
        return self.cash + other.cash  
d1=Deposit(1000)   
d2=Deposit(2000)   
print("Total cash deposit amount:",d1+d2)



print('Subject Marks:')
phy=50
chem=60
math=70
print("physics={} chemistry={} Math={} ".format(phy,chem,math))
print("physics={0} chemistry={1} Math={2} ".format(phy,chem,math))
print("physics={x} chemistry={y} Math={z} ".format(x=phy,y=chem,z=math))
total=phy+chem+math
print("Total marks",f"{total} ")
print("Roll no=","7".zfill(4) )



N=6
k=13
prices=[10,15,23,14,2,15]
count=0
for i in range(N):
    for j in range(i+1,N):
        if abs(prices[i]-prices[j])==k:
            count+=1
print(count)



#method overriding
class Rbi:
    def homeLoan_ROI(self):
        print("Home loan rate of interest=7.5%")
    def carLoan(self):
        print("Car loan rate of interest=8%")
class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("Home loan rate of interest=6.5%")
obj=Sbi()
obj.homeLoan_ROI()
obj.carLoan()



class Rbi:
    def homeLoan_ROI(self):
        print("Home loan rate of interest=7.5%")
    def carLoan(self):
        print("Car loan rate of interest=8%")
class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("Home loan rate of interest=6.5%")
        super().homeLoan_ROI()   # super method execute the parent method also
obj=Sbi()
obj.homeLoan_ROI()
obj.carLoan()




#constructor overriding
class Father:
    def __init__(self):
        print("Father:=I am already at breakfast table")
class Child(Father):
    def __init__(self):
        print("Child:= I will be late for breakfast")
obj=Child()



class Father:
    def __init__(self):
        print("Father:=I am already at breakfast table")
class Child(Father):
    def __init__(self):
        print("Child:= I will be late for breakfast")
        super().__init__()
obj=Child()


