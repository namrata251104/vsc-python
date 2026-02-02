# Input age from user
age = int(input("Enter your age: "))

# Check eligibility
if age >= 18:
    print("You are eligible to vote.")
else:
    years_left = 18 - age
    print("You are not eligible to vote.")
    print("You will be eligible after", years_left, "years.")
