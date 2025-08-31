# Get the range from the user
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

# Generate the list of square values
squares = [x**2 for x in range(start, end + 1)]

# Separate odd and even square values
odd_squares = [x for x in squares if x % 2 != 0]
even_squares = [x for x in squares if x % 2 == 0]

# Display the results
print("List of square values:", squares)
print("Odd square values:", odd_squares)
print("Even square values:", even_squares)
