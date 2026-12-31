#maximum and minimum number
arr=[5,3,9,2,1]
max=min=arr[0]  #max=5,min=5
for i in range(0,len(arr)): #i=0,i=1
    if arr[i]>max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
print(max)
print(min)



#second largest element
arr=[7,3,9,2,8]
arr.sort()
print(arr)
print(arr[-2])



#remove duplicates from unsorted array
arr=[3,2,3,1,2,4]
newarray=[]
for i in arr:
    if i not in newarray:
        newarray.append(i)
print(newarray)



#count negative and positive number in a list
a=[3,-2,7,-1,0,5,-4]
countp=0
countn=0
for i in a:
    if i>=0:
        countp+=1
    else:
        countn+=1
print(countp)
print(countn)




for i in range(1,4):
    for j in range(1,4):
        print(i,end=" ")
    print()
#i=2,j=3



n=int(input("Enter the number of rows:"))
for i in range(1,n+1): #i=1,n=6
    for j in range(1,n+1): 
        print(i,end=" ")
    print()



n=int(input("Enter the number of rows:"))
for i in range(1,n+1): #i=1
    for j in range(1,n+1):#j=2        
        print(chr(96+i),end=" ")#ASCII
    print()

#64 for A and 96 for a



n=int(input("Enter the number of rows:")) #n=5
for i in range(1,n+1): #(1,6)
    for j in range(1,n+1):  #(1,6)
        print(n+1-i,end=" ") #(6-1,6-2,---)
    print()


n=int(input("Enter the number of rows:"))#n=4
for i in range(1,n+1):    #(1,5)
    for j in range(1,1+i): #(1,1+1)--->(1,2),(1,3)
        print("*",end=" ")
    print()



n=int(input("Enter the number of rows:"))#n=4
for i in range(1,n+1):    #(1,5)
    for j in range(1,1+i): #(1,1+1)--->(1,2),(1,3)
        print(chr(64+i),end=" ")
    print()



n=int(input("Enter the number of rows:"))#n=4
for i in range(1,n+1):    #(1,5)
    for j in range(1,n+2-i):
        print(chr(65+n-i),end=" ")
    print()


n=int(input("Enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-1),end=" ")
    for j in range(1,i+1):
        print(i,end=" ")
    print()


#single level
class College: #parent class
    def college_name(self): #member function of college
        print("modern college")

class Student(College): #child class
    def student_info(self): #member function
        print("name:  Gulshifa shaikh")
        print("Branch: IT")

obj=Student() #object create child class
obj.college_name()
obj.student_info()





#find all duplicate in a list
arr=[4,3,2,7,8,2,1,5,5]
newarray=[]
for i in arr:
    if i not in newarray:
        newarray.append(i)
b=arr[i]-newarray[i]
print(b)