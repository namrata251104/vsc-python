# Input number from user
n = int(input("Enter a number: "))

# Print multiplication table
print("Multiplication Table of", n)

for i in range(1, 11):
    print(n, "x", i, "=", n * i)
