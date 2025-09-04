# Program to find the factorial of a number

def find_factorial(n):
    result = 1
    for i in range (1, n+1):
        result *= n
    return result

print(find_factorial(5))
