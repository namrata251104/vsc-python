# Input two numbers from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Store original numbers for display
x, y = a, b

# Calculate GCD using Euclid's algorithm
while b != 0:
    a, b = b, a % b

# Display result
print(f"GCD of {x} and {y} is:", a)
