# Initialize counters and sums
positive_sum = 0
positive_count = 0
negative_sum = 0
negative_count = 0

# Input numbers until -1 is entered
while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    if num > 0:
        positive_sum += num
        positive_count += 1
    elif num < 0:
        negative_sum += num
        negative_count += 1

# Calculate averages
if positive_count > 0:
    positive_avg = positive_sum / positive_count
else:
    positive_avg = 0

if negative_count > 0:
    negative_avg = negative_sum / negative_count
else:
    negative_avg = 0

# Display results
print("Average of Positive numbers:", positive_avg)
print("Average of Negative numbers:", negative_avg)
