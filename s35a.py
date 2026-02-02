n = int(input("Enter value of n: "))
sum1 = 0

for i in range(1, n + 1):
    sum1 = sum1 + (1 / i)

print("Sum of series 1 + 1/2 + 1/3 + ... + 1/n =", sum1)
