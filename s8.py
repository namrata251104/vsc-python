# Input salary and gender
salary = float(input("Enter employee salary: "))
gender = input("Enter employee gender (M/F): ")

# Base bonus rate
if gender == 'M' or gender == 'm':
    bonus_rate = 0.05
elif gender == 'F' or gender == 'f':
    bonus_rate = 0.10
else:
    print("Invalid gender entered.")
    exit()

# Extra bonus if salary is less than 10000
if salary < 10000:
    bonus_rate += 0.02

# Calculate bonus and final salary
bonus = salary * bonus_rate
final_salary = salary + bonus

# Display results
print("Bonus Amount: Rs.", bonus)
print("Final Salary after Bonus: Rs.", final_salary)
