# Input value of n
n = int(input("Enter the value of n: "))

# Initialize sum
total = 0

# Calculate sum using for loop
for i in range(1, n + 1):
    total += i

# Calculate average
average = total / n

# Display results
print("Sum of first", n, "natural numbers is:", total)
print("Average of first", n, "natural numbers is:", average)
