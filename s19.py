# Initialize list to store numbers
numbers = []

# Input numbers from user until -1 is entered
while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    numbers.append(num)

# Initialize counters
positive = 0
negative = 0
zero = 0

# Count positive, negative, and zero numbers
for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

# Display results
print("Numbers entered:", numbers)
print("Count of Positive numbers:", positive)
print("Count of Negative numbers:", negative)
print("Count of Zeros:", zero)
