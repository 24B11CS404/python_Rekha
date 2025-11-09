#1.largest element among 3 numbers.
a=float(input("Enter first number:"))
b=float(input("enter second number:"))
c=float(input("enter third number:"))
if a>=b and a>=c:
    largest=a
elif b>=a and b>=c:
    largest=b
else:
    largest=c
print("the largest number is", largest)
