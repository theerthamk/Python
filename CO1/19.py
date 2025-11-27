a=int(input("Enter first numbers"))
b=int(input("Enter second number"))
while(b!=0):
    r=a%b
    a=b
    b=r
print("gcd of given numbers is:",a)    