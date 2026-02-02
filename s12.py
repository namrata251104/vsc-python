# Take input from user
data = input("Enter a number or a character: ")

# Check if input is a digit
if data.isdigit():
    print("You entered a Number.")
    
# Check if input is an alphabet character
elif data.isalpha():
    print("You entered a Character.")
    
    # Check case
    if data.isupper():
        print("The character is in Uppercase.")
    else:
        print("The character is in Lowercase.")
        
# For other inputs
else:
    print("Invalid input. Please enter a single character or a number.")
