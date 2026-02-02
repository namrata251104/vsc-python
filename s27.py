# Input number from user
num = int(input("Enter a number: "))

# Initialize reverse
reverse = 0
temp = abs(num)  # Handle negative numbers

# Reverse the number
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

# If original number was negative
if num < 0:
    reverse = -reverse

# Display result
print("Reverse of the number is:", reverse)
