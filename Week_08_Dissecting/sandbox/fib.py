# Created by Claude Code (model: Claude Opus 5.5)

def fibonacci(n):
    """Return a list with the first n Fibonacci numbers."""
    numbers = []
    a, b = 0, 1
    for _ in range(n):
        numbers.append(a)
        a, b = b, a + b
    return numbers


if __name__ == "__main__":
    for number in fibonacci(10):
        print(number)
