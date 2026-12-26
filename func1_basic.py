# Q1. Welcome message
def welcome():
    print("1. Welcome to Python!")

# Q2. Add two numbers
def add(a, b):
    return a + b

# Q3. Area of a circle
def circle_area(radius):
    return 3.14159 * radius ** 2

# Q4. Greatest of three numbers
def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

# Q5. Default arguments
def student_details(name, age=21, course="BCA"):
    print("5.", name, age, course)

# Q6. Return multiple values
def calculate(a, b):
    return a + b, a - b, a * b

welcome()
print("2. Sum:", add(10, 20))
print("3. Area:", round(circle_area(7), 2))
print("4. Greatest:", greatest(12, 45, 30))
student_details("Rahul")
student_details("Priya", 22, "MCA")
s, d, p = calculate(10, 5)
print("6.", s, d, p)