 days = int(input("Enter number of days in the month: "))
start = int(input("Enter starting day (0-Sun, 1-Mon, ..., 6-Sat): "))

print("\nSun Mon Tue Wed Thu Fri Sat")

# Print initial spaces
for i in range(start):
    print("    ", end="")

# Print days of the month
for day in range(1, days + 1):
    print(f"{day:3} ", end="")
    if (day + start) % 7 == 0:
        print()
