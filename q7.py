ounces = int(input("Enter ounces of water you drank today: "))
cups_drunk = ounces / 8
daily_goal = 8
cups_left = int(daily_goal - cups_drunk)
print("Cups drank:", cups_drunk)
print("Cups left:", cups_left)
