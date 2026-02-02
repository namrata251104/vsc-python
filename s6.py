# Input a character
ch = input("Enter a character: ")

# Check and convert case
if ch.islower():
    print("Converted to Uppercase:", ch.upper())
elif ch.isupper():
    print("Converted to Lowercase:", ch.lower())
else:
    print("Invalid input. Please enter an alphabet character.")
