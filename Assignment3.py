#task1
def factorial(n):
    if n < 0:
        return
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num= 5
output = factorial(num)

print(f"The factorial of {num} is: {output}")

#task2

import math

num = float(input("Enter a number: "))

print("Square root:", math.sqrt(num))
print("Natural logarithm:", math.log(num))
print("Sine (radians):", math.sin(num))