
x=['A','B','C']
y=['A','B','C']
z=[1,2,3,4]
print(x==y)
print(x==z)
print(x!=z)
#compare values 






a=50
b=30
c=20
d=10
print((a+b)*c/d)
print((a-b)*(c/d))
print(a+(b*c)/d)



for i in range(1,11):
    print (i*2,' ',i*3,' ',i*4,' ',i*5)

print()

for i in range(1,11):
    print(i*11,' ',i*12,' ',i*13,' ',i*14)

for i in range(1,11,2):
    print(i)



a=int(input("enter first marks:"))
b=int(input("enter second marks:"))
c=int(input("enter third marks:"))
sum=a+b+c
percentage=sum/300*100
print(sum)
print(percentage)
gender=input("enter gender m/f:")
if percentage>=65 and gender=='m':
    print("Candidate eligible")
else:
    print("not eligible")