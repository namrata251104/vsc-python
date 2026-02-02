# Input income
income = float(input("Enter your annual income: "))

# Calculate tax
if income < 100000:
    tax = 0
elif income >= 100000 and income <= 300000:
    tax = income * 0.10
elif income > 300000 and income <= 500000:
    tax = income * 0.20
else:
    tax = income * 0.30

# Display result
print("Tax to be paid: Rs.", tax)
