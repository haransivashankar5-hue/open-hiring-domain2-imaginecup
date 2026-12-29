"""Five conditional and loop exercises."""

def grade(mark):
    """1. if / elif / else: turn a mark into a grade."""
    if mark >= 90:
        return "O"
    elif mark >= 80:
        return "A+"
    elif mark >= 70:
        return "A"
    elif mark >= 50:
        return "Pass"
    return "Reappear"

def is_leap(year):
    """2. combined conditions."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def fizzbuzz(n):
    """3. for loop with several conditions."""
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out

def is_prime(n):
    """4. loop with an early exit. Checking up to the square root is enough."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def reverse_number(n):
    """5. while loop: reverse the digits of a positive whole number."""
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return result

if __name__ == "__main__":
    print("1. grade(84)           :", grade(84))
    print("2. is_leap(2028)       :", is_leap(2028))
    print("3. fizzbuzz(15)        :", " ".join(fizzbuzz(15)))
    print("4. primes below 30     :", [n for n in range(30) if is_prime(n)])
    print("5. reverse_number(1204):", reverse_number(1204))
