# Input marks of 4 subjects
m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))

# Calculate total and aggregate
total = m1 + m2 + m3 + m4
aggregate = (total / 400) * 100   # Assuming each subject is out of 100

# Display results
print("Total Marks:", total)
print("Aggregate Percentage:", aggregate, "%")

# Determine grade
if aggregate > 75:
    print("Grade: Distinction")
elif aggregate > 60 and aggregate <= 75:
    print("Grade: First Division")
elif aggregate > 50 and aggregate <= 60:
    print("Grade: Second Division")
elif aggregate > 40 and aggregate <= 50:
    print("Grade: Third Division")
else:
    print("Grade: Fail")
