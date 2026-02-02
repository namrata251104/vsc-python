price = float(input("Enter price of item: "))
quantity = int(input("Enter quantity: "))
discount_percent = float(input("Enter discount percentage: "))
tax_percent = float(input("Enter tax percentage: "))


subtotal = price * quantity
discount = subtotal * discount_percent / 100
tax = (subtotal - discount) * tax_percent / 100


total_amount = subtotal - discount + tax
print("Total bill amount =", total_amount)
