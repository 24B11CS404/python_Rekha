#Write a function to find factorial of given no.
num = int(input("Enter a number: "))
def find_factorial(n):
    if n < 0:
        return "Factorial does not exist for negative numbers."
    elif n == 0:
        return 1
    else:
        factorial = 1
        for i in range(1, n + 1):
            factorial *= i
        return factorial
result = find_factorial(num)

print(f"The factorial of {num} is {result}")
