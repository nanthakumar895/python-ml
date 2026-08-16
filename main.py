# Welcome to Python Execution IDE!
# Run Python code fully client-side directly in your browser.
#
# Click the "Run Code" button in the top right to execute!

import sys

print(f"Python Version: {sys.version}")
print("Hello, world from Pyodide client-side container! 🚀")

# Try running math loops or calculating fibonacci numbers:
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("\nCalculating fibonacci sequence up to index 10:")
fib_seq = [fibonacci(i) for i in range(11)]
print(f"Result: {fib_seq}")
