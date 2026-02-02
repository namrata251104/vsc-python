# Input number from user
num = int(input("Enter a number: "))

# Initialize sum
sum_of_digits = 0

# Store original number
temp = num

# Find number of digits
n = len(str(num))

# Calculate sum of nth power of digits
while temp > 0:
    digit = temp % 10
    sum_of_digits += digit ** n
    temp //= 10

# Check if number is Armstrong
if sum_of_digits == num:
    print(num, "is an Armstrong number.")
else:
    print(num, "is NOT an Armstrong number.")
