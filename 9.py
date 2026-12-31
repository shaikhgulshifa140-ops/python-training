#multiple range inside zip functio 
for i,j in zip(range(1,6),range(5,0,-1)):
    if i==3 and j==3:
     continue
    print(i," ",j)

    

# from abc import ABC,abstractmethod
# class Help4code(ABC):
#     @abstractmethod
#     def training(self):
#         pass
#     @abstractmethod
#     def placement(self):
#         pass

# class Ashish(Help4code):
#     def training(self):
#         print('C,C++,Java')
#     def placement(self):
#         print("Java placement")

# class Ankush(Help4code):
#     def training(self):
#         print("Python|Django")
#     def placement(self):
#         print("Python placement students")

# class Prashant(Help4code):
#     def training(self):
#         print("Machine learning")
#     def placement(self):
#         print("Data science placement")

# class Swanand(Help4code):
#     def training(self):
#         print("Artificial learning")
#     def placement(self):
#         print("Artificial intelligence placement")

# obj1=Ashish()
# obj1.training()
# obj1.placement()

# obj2=Ankush()
# obj2.training()
# obj2.placement()

# obj3=Prashant()
# obj3.training()
# obj3.placement()

# obj4=Swanand()
# obj4.training()
# obj4.placement()



# from abc import ABC,abstractmethod
# class Irctc(ABC):
#     @abstractmethod
#     def bookTicket(self):
#         pass
# class MakeMyTrip(Irctc):
#     def bookTicket(self):
#         print("===========================")
#         print("      Welcome to makemytrip.com     ")
#         self.source


#wap to acccess each character of string in forward and backward direction by using while loop
# s="Learning python is very easy !!!"
# n=len(s)
# print(n)
# i=0
# print("Forward direction")
# while i<n:
#     print(s[i],end=' ')
#     i+=1
# print("Backward direction")
# i=-1
# while i>=-n:
#     print(s[i],end=' ')
#     i=i-1
    


#wap to acccept student name and marks from the keyboard and creates a dictionary  also display student marks by taking student name as input

# n=int(input("Enter the number of students:"))
# d={}
# for i in range(n):
#     name=input("Enter student name:")
#     marks=input("enter student marks:")
#     d[name]=marks
# while True:
#     name=input("Enter student name to get marks:")
#     marks=d.get(name,-1)
#     if marks==-1:
#         print("student not found")
#     else:
#         print("The marks of",name,"are" ,marks)
#     option=input("Do you want to find another student marks[yes|no]")
#     if option=="no":
#         break
# print("Thanks for using our application")



# s=input("Enter some string:")
# i=0
# print("Character at even position:")
# while i<len(s):
#     print(s[i],end=',')
#     i=i+2
# print()
# print("Characters at odd positions:")
# i=1
# while i<len(s):
#     print(s[i],end=',')
#     i=i+2



mylist=[[100,198,333,323],
        [122,232,221,111],
        [223,565,245,764]]
newlist=[]
for i in range(3):
    j=0
    max=mylist[i][j]
    for j in range(4):
        c_max=mylist[i][j]
        if max<c_max:
            max=c_max
    newlist.append(max)
print(newlist,end="")

 
