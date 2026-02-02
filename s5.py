# Input two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Find the largest number
if a > b:
    print("Largest number is:", a)
elif b > a:
    print("Largest number is:", b)
else:
    print("Both numbers are equal.")

# Input a number to check even or odd
num = int(input("Enter a number to check even or odd: "))

# Check even or odd
if num % 2 == 0:
    print(num, "is Even.")
else:
    print(num, "is Odd.")
