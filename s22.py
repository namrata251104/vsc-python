# Input decimal number
decimal = int(input("Enter a decimal number: "))

# Convert to binary using bin() function and remove '0b' prefix
binary = bin(decimal)[2:]

# Display result
print("Binary equivalent of", decimal, "is:", binary)
