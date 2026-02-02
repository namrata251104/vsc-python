start_hour = int(input("Enter starting hour: "))
start_min = int(input("Enter starting minute: "))
stop_hour = int(input("Enter stopping hour: "))
stop_min = int(input("Enter stopping minute: "))
hourly_rate = 1.5    

start_total = start_hour * 60 + start_min
stop_total = stop_hour * 60 + stop_min

minutes_worked = stop_total - start_total

hours_worked = minutes_worked / 60

payment = hours_worked * hourly_rate

print(f"Worked {start_hour}.{start_min:02d} to {stop_hour}.{stop_min:02d}")
print(f"Total hours: {hours_worked:.2f}")
print(f"Payment: ${payment:.2f}")
