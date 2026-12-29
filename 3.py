name="gulshifa"
print(name[:])
print(name[1:])
print(name[:-1])
print(name[0:6:2])
print(name[:5])
print(name[-2])


name="Sipna"
for i in name:#i=0
    print(i,end=" ")


#WAP to remove duplicate characters
name="Gulshifashaikh"
newname=""
for i in name:#i=0:G
    if i not in newname:
        newname+=i
print(newname)


#string is palindrome or not
name="racecar"
if name==name[::-1]:
    print("palindrom")
else:
    print("not palindrom")


#reverse print
name="Gulshifa"
     #12345678
N=len(name) #8
for i in range (N-1,-1,-1):
    print(name[i],end="")


#count total vowels and consonants 
name="Gulshifa"
data=['a','e','i','o','u']
vowel=0
consonent=0
for i in name:
    if i in data:
        vowel +=1
    else:
        consonent +=1
print("count of vowels:",vowel)
print("count of consonents:",consonent)




v=['a','e','i','o','u']
w=input("Enter the word:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('found vowels =',found)
print('unique vowels =',len(found),'from the given word=',w)






message=input("enter secret messege :")
count=0
for i in message:
    if not i.isalnum():
        count+=1
print(count)