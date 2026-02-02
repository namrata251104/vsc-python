# Initialize counters
uppercase = 0
lowercase = 0
numbers = 0
spaces = 0
alphabets = 0

print("Enter characters one by one. Enter '*' to stop:")

while True:
    ch = input("Enter a character: ")
    
    if ch == '*':
        break
    
    if ch.isupper():
        uppercase += 1
        alphabets += 1
    elif ch.islower():
        lowercase += 1
        alphabets += 1
    elif ch.isdigit():
        numbers += 1
    elif ch.isspace():
        spaces += 1

# Display results
print("\nNumber of Uppercase letters:", uppercase)
print("Number of Lowercase letters:", lowercase)
print("Number of Alphabets:", alphabets)
print("Number of Digits:", numbers)
print("Number of Spaces:", spaces)
