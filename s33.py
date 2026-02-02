print("Leap years from 1900 to 2100 are:")

for year in range(1900, 2101):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(year)
