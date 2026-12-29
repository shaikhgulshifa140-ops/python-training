a=[1,2,2,1]# ----->O(1)
b=[2,2]# ----->O(1)
c=[]# ----->O(1)
for i in b:#i=1 # ----->O(n)
    if i in a and i not in c:# ----->O(1)
        c.append(i)# ----->O(1)
print(c)# ----->O(1)

#total time complexity O(1)+O(n)=O(n)


#move zero to the end
a=[0,1,0,3,12]
for i in a:
    if i ==0:
        a.remove(i)
        a.append(i)
print(a)



a=[1,2,3]
b=[2,3,4]
c=[3,4,5]
for i in a:
    if i in b and i in c:
        print(i)
        

#maximum consecutive ones
a=[1,1,0,1,1,1,0,1,1,1,1]
count=0
maximum=0
for i in a:
    if i ==1:
        count+=1
        maximum=max(maximum,count)
    else :
        count=0
print(maximum)




#product of array except self:
a=[1,2,3,4]
b=[]






#Array rotation
a=[1,2,3,4,5]
k=2
b=a[-k:]+a[:-k]
print(b)


a=[1,2,3,4,5,6,7,8,9]
a[::2]=10,20,30,40,50,60
print(a)
#no size for 60



a=[1,2,3,4,5]
print(a[3:0:-1])
# 3 is index number and -1 means reverse till 0 means 1 




