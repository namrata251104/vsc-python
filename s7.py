# Input year from user
year = int(input("Enter a year: "))

# Check leap year condition
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year.")
else:
    print(year, "is NOT a Leap Year.")
