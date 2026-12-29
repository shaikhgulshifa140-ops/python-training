#wap for change calculation with respect to total 
Amount=int(input("enter amount:"))
print("100 notes=",Amount//100)
print("50 notes=",(Amount%100)//50)
print("20 notes=",((Amount%100)%50)//20)
print("10 notes=",(((Amount%100)%50)%20)//10)
print("5 notes=",((((Amount%100)%50)%20)%10)//5)
print("2 coins=",(((((Amount%100)%50)%20)%10)%5)//2)
print("1 coins=",((((((Amount%100)%50)%20)%10)%5)%2)//1)



s="Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())



#wap to accept any one character  and check that entered character is upper case,lower case,digit,special symbol and according to that display proper message
c=input("Enter character:")
if c.isupper():
    print("uppercase")
elif c.islower():
    print("lowercase")
elif c.isdigit():
    print("Digit")
else:
    print("special symbol")