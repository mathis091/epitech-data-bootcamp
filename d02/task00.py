def multiply(a, b):
    return a * b

def multiply2(x):
    return x * 2

def multiply10(x):
    return x * 10

def getSecondMax(numbers):
    sorted_numbers = sorted(set(numbers), reverse=True)
    if len(sorted_numbers) < 2:
        raise ValueError("The list must contain at least two numbers.")
    return sorted_numbers[1]