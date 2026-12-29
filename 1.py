a=[1,2,3,4,5]
print(a[3:0:-1])
# 3 is index number and -1 means reverse till  index 0 means i.e 1


def func(value,values):#[1,2,3]---> [44,2,3]
    var=1
    values[0]=44
t=3
v=[1,2,3]
func(t,v)
print(t,v[0])
# t=3 and v[0] is replace by 44 


arr=[[1,2,3,4],
    [4,5,6,7],
    [8,9,10,11],
    [12,13,14,15]]
for i in range(0,4):#i=4
    print(arr[i].pop())
#4,7,11,15 will remove



def f(i,values=[]):
    values.append(i)
    print(values)
f(1)
f(2)
f(3)
# first 1 is in value then when we pass 2 then it added into values where 1 is already inserted same for 3 when we pass 3 1,2 is already present



arr=[1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1]=arr[i]
for i in range(0,6):
    print(arr[i],end= " ")
# 2 3 4 5 6 6 at index 5 there is 6 as it is because range is (1,6)



a={(1,2):1,(2,3):2,(4,5):3}
print(a[4,5])



fruit={}#{'Apple':1,'Banana':1,'apple':1}
def addone(index):
    if index in fruit:
        fruit[index]+=1
    else :
        fruit[index]=1
addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))


arr={} #{1:1,'1':2} ------>{1:1+1=2,'1':2}
arr[1]=1
arr['1']=2
arr[1]+=1 # value is add
print(arr)
sum=0 #4
for k in arr:# k=0,k=1
    sum+=arr[k] # sum=0+2 =2 +2=4
print(sum)


my_dict={}
my_dict[1]=1
my_dict['1']=2
my_dict[1.0]=4
sum=0
for k in my_dict:
    sum+=my_dict[k]
print(sum)


my_dict={}
my_dict[1]=1
my_dict['1']=2
my_dict[1.1]=4
sum=0
for k in my_dict:
    sum+=my_dict[k]
print(sum)


my_dict={}
my_dict[(1,2,4)]=8
my_dict[(4,2,1)]=10
my_dict[(1,2)]=12
sum=0
for k in my_dict:
    sum+=my_dict[k]
print(sum)
print(my_dict)



dict={'c':97,'a':96,'b':98}
for _ in sorted(dict):
    print(dict[_])
#sort the dict by key wise



# id function is used to return address
var=23
pi=3.14
name='Gulshifa'
status=True
print(id(var))
print(id(pi))
print(id(name))
print(id(status))



math=50
chem=50
phy=50
eng=60
print(id(math))
print(id(chem))
print(id(phy))
print(id(eng))



print(int(3.14))
print(int(True))
print(int(False))
print(int("4"))

print(float(3))
print(float(True))
print(float(False))
print(float(4.22))
print(float("4"))

print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
print(complex(5,-3))
print(complex(True,False))

print(bool(0))
print(bool(15))
print(bool(3.14))
print(bool(0.0))
print(bool(1+2j))
print(bool(0+0j))
print(bool(-1))
print(bool(False))
print(bool(True))
print(bool(1+0j))


programming=input("enter your programming name :")
p_name=programming.strip()
if p_name=='Python':
    print(p_name)
elif p_name=='Java':
    print(p_name)
elif p_name=='Cpp':
    print(p_name)
else:
    print("Wrong programming name")



x=['A','B','C']
y['A','B','C']
Z=[1,2,3,4]
print(x==y)
print(x==z)
print(x!=z)






a={'a':1,'b':2,'c':3}
print(a['a','b'])
# cannot access 2 keys at a same time