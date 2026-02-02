# Input a character
ch = input("Enter a character: ")

# Convert to lowercase for uniform comparison
ch = ch.lower()

# Check if it is a vowel
if ch in ['a', 'e', 'i', 'o', 'u']:
    print("The entered character is a Vowel.")
else:
    print("The entered character is NOT a Vowel.")
