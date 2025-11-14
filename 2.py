def factorial(n):
    if n < 0:
        raise ValueError("Error")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

n = int(input())
result = factorial(n)
print(result)
