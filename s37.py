n = int(input("Enter value of n: "))
sum = 0

for i in range(1, n + 1):
    sum = sum + (i ** 3)

print("Sum of cubes from 1 to", n, "=", sum)
