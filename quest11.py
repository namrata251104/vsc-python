marks1 = float(input("Enter marks of subject 1: "))
marks2 = float(input("Enter marks of subject 2: "))
marks3 = float(input("Enter marks of subject 3: "))


percentage = (marks1 + marks2 + marks3) / 3


print("Percentage =", percentage)


if percentage >= 40:
print("Result: PASS")
else:
print("Result: FAIL")
