x=int(input("Enter first no."))
y=int(input("Enter second no."))
z=int(input("Enter third no."))

if (x>y and x>z):
    print("greatest number is" ,x)
elif (y>x and y>z):
    print("greatest number is ",y)
else:
    print("greatest number is ",z)        