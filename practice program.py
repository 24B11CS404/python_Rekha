#1. write a function to check the given number is even or odd
def check_even_odd(number):
    if number % 2 == 0:
        print(f"{number} is Even")
    else:
        print(f"{number} is Odd")

# Example usage
check_even_odd(7)
check_even_odd(12)

