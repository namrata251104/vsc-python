# Input a single character
ch = input("Enter a character: ")

# Check the character type
if ch.isalpha():
    print("The character is an Alphabet.")
elif ch.isdigit():
    print("The character is a Digit.")
elif ch.isspace():
    print("The character is a Space.")
else:
    print("The character is a Special Character.")
