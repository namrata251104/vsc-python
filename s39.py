# Input initial investment and annual interest rate
principal = float(input("Enter initial investment amount: "))
rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter number of years: "))

# Calculate investment value over time
amount = principal

for i in range(1, years + 1):
    amount = amount + (amount * rate / 100)
    print("Value after year", i, "=", amount)

print("Final investment value =", amount)
