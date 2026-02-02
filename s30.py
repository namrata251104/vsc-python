# Input value of n
n = int(input("Enter the value of n: "))

# Initialize first two terms
a, b = 0, 1

# Initialize sum
total = 0

print("Fibonacci series up to", n, ":")

# Generate Fibonacci series
while a <= n:
    print(a, end=" ")
    total += a
    a, b = b, a + b

# Display sum
print("\nSum of Fibonacci series:", total)
