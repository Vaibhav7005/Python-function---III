# Q1. Recursive factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Q2. Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Q3. *args for total marks
def total_marks(*args):
    return sum(args)

# Q4. **kwargs for employee details
def employee(**kwargs):
    for key, value in kwargs.items():
        print("  ", key, ":", value)

# Q5. lambda to square numbers
square = lambda x: x * x

# Q6. map(): Celsius to Fahrenheit
def to_fahrenheit(temps):
    return list(map(lambda c: c * 9 / 5 + 32, temps))

# Q7. filter(): divisible by 5
def divisible_by_5(nums):
    return list(filter(lambda n: n % 5 == 0, nums))

print("1. Factorial:", factorial(5))
print("2. Fibonacci:", [fibonacci(i) for i in range(8)])
print("3. Total:", total_marks(80, 75, 90))
print("4. Employee:")
employee(name="Neha", department="IT", role="Tester")
print("5. Squares:", [square(n) for n in [1, 2, 3, 4]])
print("6. Fahrenheit:", to_fahrenheit([0, 25, 37, 100]))
print("7. Divisible by 5:", divisible_by_5([10, 12, 25, 33, 40]))