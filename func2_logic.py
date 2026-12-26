# Q1. Even or odd
def even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

# Q2. Prime number
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Q3. Palindrome number
def is_palindrome(n):
    return str(n) == str(n)[::-1]

# Q4. Armstrong number
def is_armstrong(n):
    power = len(str(n))
    return n == sum(int(d) ** power for d in str(n))

# Q5. Factorial
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Q6. Reverse a number
def reverse_number(n):
    rev = int(str(abs(n))[::-1])
    return -rev if n < 0 else rev

# Q7. Sum of digits
def sum_of_digits(n):
    return sum(int(d) for d in str(abs(n)))

# Q8. Fibonacci series
def fibonacci(terms):
    series, a, b = [], 0, 1
    for _ in range(terms):
        series.append(a)
        a, b = b, a + b
    return series

# Q9. Primes in a range
def primes_in_range(start, end):
    return [n for n in range(start, end + 1) if is_prime(n)]

# Q10. Leap year
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

print("1.", even_odd(7))
print("2. Prime:", is_prime(29))
print("3. Palindrome:", is_palindrome(121))
print("4. Armstrong:", is_armstrong(153))
print("5. Factorial:", factorial(5))
print("6. Reverse:", reverse_number(1234))
print("7. Digit sum:", sum_of_digits(456))
print("8. Fibonacci:", fibonacci(8))
print("9. Primes:", primes_in_range(10, 50))
print("10. Leap year:", is_leap(2024))