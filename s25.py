# Input integer from user
num = int(input("Enter an integer: "))

# Initialize sum
sum_of_digits = 0
temp = abs(num)  # Handle negative numbers

# Calculate sum of digits
while temp > 0:
    digit = temp % 10
    sum_of_digits += digit
    temp //= 10

# Display result
print("Sum of digits of", num, "is:", sum_of_digits)
