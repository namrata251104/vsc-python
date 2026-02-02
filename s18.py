# Input starting and ending numbers
m = int(input("Enter the starting number (m): "))
n = int(input("Enter the ending number (n): "))

# Initialize sum
total = 0

# Loop to calculate sum from m to n
for i in range(m, n + 1):
    total += i

# Display result
print(f"Sum of numbers from {m} to {n} is:", total)
