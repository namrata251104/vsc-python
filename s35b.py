n = int(input("Enter value of n: "))
sum2 = 0

for i in range(1, n + 1):
    sum2 = sum2 + (i * i)

print("Sum of series 1² + 2² + 3² + ... + n² =", sum2)
